"""Serve the exported site the way GitHub Pages does, for a last look before pushing.

    .venv/bin/python scripts/export_github_pages.py
    .venv/bin/python scripts/preview_github_pages.py      # http://127.0.0.1:8018/Bio-page/

docs/ is served under the project base path, and unknown URLs get docs/404.html,
so links, assets and the "not found" page behave exactly as they will online.
"""
import os
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = BASE_DIR / "docs"
BASE_PATH = os.environ.get("GITHUB_PAGES_BASE_PATH", "/Bio-page").rstrip("/")


class PagesHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("", "/"):
            self.send_response(302)
            self.send_header("Location", f"{BASE_PATH}/")
            self.end_headers()
            return
        super().do_GET()

    def translate_path(self, path):
        if path == BASE_PATH or path.startswith((f"{BASE_PATH}/", f"{BASE_PATH}?")):
            return super().translate_path(path[len(BASE_PATH):] or "/")
        return super().translate_path("/__outside_the_base_path__")

    def send_error(self, code, message=None, explain=None):
        not_found = DOCS_DIR / "404.html"
        if code != 404 or not not_found.is_file():
            return super().send_error(code, message, explain)
        body = not_found.read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)


def main():
    if not (DOCS_DIR / "index.html").is_file():
        sys.exit("docs/ is empty: run scripts/export_github_pages.py first.")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8018
    handler = partial(PagesHandler, directory=str(DOCS_DIR))
    with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"Serving docs/ at http://127.0.0.1:{port}{BASE_PATH}/  (Ctrl+C to stop)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
