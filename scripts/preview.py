"""只在本机展示构建快照，不提供编辑、发布或目录浏览。"""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class PreviewHandler(SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(404)

    def send_error(self, code, message=None, explain=None):
        if code != 404:
            return super().send_error(code, message, explain)

        # 深层旧网址也应返回站点自己的 404 页面，而不是 200 或服务器默认页。
        body = (Path(self.directory) / "404.html").read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)


def serve(site: Path, port: int) -> None:
    handler = partial(PreviewHandler, directory=str(site))
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(
            f"预览：http://127.0.0.1:{server.server_port}/ "
            "（快照不会自动更新，按 Ctrl+C 退出）",
            flush=True,
        )
        server.serve_forever()
