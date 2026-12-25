"""在隔离目录里构建和检查博客，避免清理或覆盖仓库中的 site/。"""

import argparse
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from scripts.check_site import check_site
from scripts.preview import serve


ROOT = Path(__file__).resolve().parent


def stage_sources(source: Path, work: Path) -> None:
    """只复制构建输入，不带入 Git、编辑历史、虚拟环境和旧产物。"""

    def check_path(path):
        if path.is_symlink() or path.is_junction():
            raise ValueError(f"预览输入不能是链接或目录联接：{path.relative_to(source)}")

    def ignore_private(directory, names):
        hidden = {name for name in names if name.startswith(".")}
        for name in set(names) - hidden:
            check_path(Path(directory) / name)
        return hidden

    config = source / "zensical.toml"
    check_path(config)
    project = tomllib.loads(config.read_text("utf-8"))["project"]
    # 不能让配置里另一个 site_dir 把 --clean 指回用户目录。
    if (
        project.get("docs_dir", "docs") != "docs"
        or project.get("site_dir", "site") != "site"
        or project["theme"]["custom_dir"] != "overrides"
    ):
        raise ValueError("构建目录已更改，请先核对 main.py 中的隔离目录约定")

    shutil.copyfile(config, work / config.name)
    for folder in ("docs", "overrides"):
        check_path(source / folder)
        shutil.copytree(source / folder, work / folder, ignore=ignore_private)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="检查通过后预览这次构建的快照")
    parser.add_argument("--port", type=int, default=8000, help="预览端口；0 表示自动分配")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("端口必须在 0 到 65535 之间")

    try:
        with tempfile.TemporaryDirectory(prefix="mcode-") as tmp:
            work = Path(tmp)
            stage_sources(ROOT, work)
            # 与调用脚本共用 uv 锁定的解释器；在临时目录构建，不调用部署流程。
            subprocess.run(
                [sys.executable, "-m", "zensical", "build", "--clean", "--strict"],
                cwd=work,
                check=True,
            )
            check_site(work)
            if args.preview:
                serve(work / "site", args.port)
    except subprocess.CalledProcessError as error:
        raise SystemExit(f"构建失败（退出码 {error.returncode}），请查看上面的输出。") from None
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f"无法完成隔离检查：{error}") from None
    except KeyboardInterrupt:
        print("已停止。")


if __name__ == "__main__":
    main()
