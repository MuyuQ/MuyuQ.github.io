"""检查 Zensical 产物及站内链接。只读本地文件，不访问外部站点。"""

import argparse
import gzip
import json
import tomllib
import zlib
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.canonical = []
        self.errors = []
        self.headings = 0
        self.feed(path.read_text("utf-8"))
        self.close()
        if self.headings != 1:
            self.errors.append(f"应有一个一级标题，实际有 {self.headings} 个")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                self.errors.append(f"重复的页面 ID：{attrs['id']}")
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href") or "")
        if tag == "img" and "alt" not in attrs:
            self.errors.append("图片缺少 alt 属性")
        for name in ("href", "src"):
            value = attrs.get(name)
            if value is not None:
                self.links.append(value)
                if (name == "src" or tag == "link") and urlsplit(value).scheme == "http":
                    self.errors.append(f"页面不应自动加载 HTTP 资源：{value}")


def expected_pages(docs: Path, errors: list[str]) -> set[str]:
    # foo.md 与 foo/index.md 都落到 foo/index.html，用集合直接去重会漏报覆盖。
    sources = {}
    for path in sorted(docs.rglob("*.md")):
        source = path.relative_to(docs)
        if any(part.startswith(".") for part in source.parts) or not path.is_file():
            continue
        folder = source.parent if source.name == "index.md" else source.with_suffix("")
        output = (folder / "index.html").as_posix()
        if output in sources:
            errors.append(f"页面路径冲突：{sources[output]} 和 {source} 都生成 {output}")
        sources[output] = source
    if "index.html" not in sources:
        errors.append("缺少首页源文件：docs/index.md")
    return set(sources)


def check_sitemaps(site: Path, urls: list[str], errors: list[str]) -> None:
    # 当前版本只生成 XML。若目录里也有 gz，两者都必须对应本次完整文章清单。
    for name in ("sitemap.xml", "sitemap.xml.gz"):
        path = site / name
        if name.endswith(".gz") and not path.exists():
            continue
        try:
            opener = gzip.open if name.endswith(".gz") else open
            with opener(path, "rb") as stream:
                tree = ElementTree.parse(stream)
        except (OSError, EOFError, LookupError, zlib.error, ElementTree.ParseError) as exc:
            errors.append(f"{name} 无法读取：{exc}")
            continue
        locations = [unquote(node.text or "") for node in tree.findall("./{*}url/{*}loc")]
        if Counter(locations) != Counter(urls):
            errors.append(f"{name} 与文章清单不一致，请检查缺失、重复或多余的网址")


def check_search(site: Path, base: str, expected: set[str], pages: dict, errors: list[str]) -> int:
    try:
        data = json.loads((site / "search.json").read_text("utf-8"))
    except (OSError, ValueError) as exc:
        errors.append(f"search.json 无法读取：{exc}")
        return 0
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        errors.append("search.json：items 必须是列表")
        return 0

    indexed = set()
    seen = set()
    for number, item in enumerate(data["items"], 1):
        label = f"search.json 第 {number} 项"
        if not isinstance(item, dict) or not isinstance(item.get("location"), str):
            errors.append(f"{label}：缺少有效的 location")
            continue
        if not isinstance(item.get("title"), str) or not item["title"].strip():
            errors.append(f"{label}：缺少有效的 title")
        # 首页的 location 是空字符串；子标题命中不能弥补正文入口缺失。
        location = item["location"]
        target = local_target(base, "", location)
        if target is None:
            errors.append(f"{label}：搜索结果指向站外：{location}")
            continue
        path, fragment = target
        if path not in expected or path not in pages:
            errors.append(f"{label}：目标不是已发布的文章：{location}")
        elif fragment and fragment not in pages[path].ids:
            errors.append(f"{label}：锚点不存在 {location}")
        elif not fragment:
            indexed.add(path)
        if target in seen:
            errors.append(f"{label}：重复的搜索地址 {location!r}")
        seen.add(target)
    for path in sorted(expected - indexed):
        errors.append(f"搜索索引缺少：{path}")
    return len(data["items"])


def local_target(base: str, origin: str, link: str) -> tuple[str, str] | None:
    """浏览器先解析相对路径，再解码中文、空格和锚点；只核对同站目标。"""
    target = urlsplit(urljoin(base + origin, link))
    if target.netloc != urlsplit(base).netloc:
        return None
    path = unquote(target.path).lstrip("/")
    if not path or path.endswith("/"):
        path += "index.html"
    return path, unquote(target.fragment)


def validate(root: Path) -> str:
    base = tomllib.loads((root / "zensical.toml").read_text("utf-8"))["project"]["site_url"]
    site = root / "site"
    files = {p.relative_to(site).as_posix() for p in site.rglob("*") if p.is_file()}
    pages = {p: Page(site / p) for p in sorted(files) if p.endswith(".html")}
    errors = []
    expected = expected_pages(root / "docs", errors)
    required = expected | {"404.html"}
    for path in sorted(required - pages.keys()):
        errors.append(f"缺少页面：{path}")
    for path in sorted(pages.keys() - required):
        errors.append(f"多余页面：{path}，请检查旧构建产物或意外发布的文件")
    if any(any(part.startswith(".") for part in Path(p).parts) for p in files):
        errors.append("发布目录中发现隐藏文件，请检查构建产物")

    for path, page in pages.items():
        errors.extend(f"{path}：{message}" for message in page.errors)
        for link in page.links:
            target = local_target(base, path, link)
            if target is None:
                continue
            file, fragment = target
            if file not in files:
                errors.append(f"{path}：找不到 {link}")
            elif fragment and file in pages and fragment not in pages[file].ids:
                errors.append(f"{path}：锚点不存在 {link}")

    # 从源码而不是现有 HTML 推导网址，防止缺页同时漏出 sitemap 仍被判为一致。
    urls = []
    for path in sorted(expected):
        url = base + path.removesuffix("index.html")
        urls.append(url)
        if path in pages and [unquote(href) for href in pages[path].canonical] != [url]:
            errors.append(f"{path}：规范网址应为 {url}")
    check_sitemaps(site, urls, errors)
    items = check_search(site, base, expected, pages, errors)
    if errors:
        raise ValueError("\n".join(errors))
    return f"检查通过：{len(pages)} 个页面，{len(urls)} 个规范网址，{items} 条搜索结果。"


def check_site(root: Path) -> None:
    try:
        print(validate(root))
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit(f"站点检查失败：{exc}") from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="包含 docs/ 和 site/ 的仓库或快照根目录")
    check_site(parser.parse_args().root)


if __name__ == "__main__":
    main()
