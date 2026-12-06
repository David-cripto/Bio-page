"""Export the site as static files for GitHub Pages (served from /docs on main).

Renders every page with Django, then copies only the static files those pages
actually reference, so stale or oversized source assets never get deployed.

    .venv/bin/python scripts/export_github_pages.py
"""
import os
import re
import shutil
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = BASE_DIR / "docs"
STATIC_SOURCE = BASE_DIR / "homepage" / "static"
STATIC_TARGET = DOCS_DIR / "static"
BASE_PATH = os.environ.get("GITHUB_PAGES_BASE_PATH", "/Bio-page").rstrip("/")
STATIC_URL = f"{BASE_PATH}/static/"

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "david_home.settings")
os.environ.setdefault("DJANGO_STATIC_URL", STATIC_URL)
os.environ.setdefault("DJANGO_DEBUG", "True")
os.environ.setdefault("DJANGO_ALLOWED_HOSTS", "testserver,localhost,127.0.0.1")
sys.path.insert(0, str(BASE_DIR))

import django
from django.test import Client, RequestFactory
from django.urls import set_script_prefix


# Site route -> file inside docs/
PAGES = {
    "/": "index.html",
    "/publications/": "publications/index.html",
    "/blog/": "blog/index.html",
    "/blog/idlm/": "blog/idlm/index.html",
}


def tidy(html):
    return "\n".join(line.rstrip() for line in html.splitlines()) + "\n"


def render_page(client, route):
    response = client.get(route)
    if response.status_code != 200:
        raise RuntimeError(f"{route} returned HTTP {response.status_code}")
    return tidy(response.content.decode("utf-8"))


def render_not_found():
    from homepage.views import not_found

    response = not_found(RequestFactory().get("/404.html"))
    return tidy(response.content.decode("utf-8"))


def referenced_static_files(documents):
    """Static files used by the rendered pages, plus url(...) targets inside their CSS."""
    pattern = re.compile(re.escape(STATIC_URL) + r"([^\"'?#\s)>]+)")
    found = set()
    for document in documents:
        found.update(pattern.findall(document))
    for name in [item for item in found if item.endswith(".css")]:
        stylesheet = STATIC_SOURCE / name
        for target in re.findall(r"url\(\s*['\"]?([^'\")?#]+)", stylesheet.read_text(encoding="utf-8")):
            if target.startswith(("data:", "http:", "https:", "//", "#")):
                continue
            resolved = (stylesheet.parent / target).resolve()
            if resolved.is_file() and STATIC_SOURCE.resolve() in resolved.parents:
                found.add(str(resolved.relative_to(STATIC_SOURCE.resolve())))
    return sorted(found)


def main():
    django.setup()
    # Links are generated with the GitHub Pages base path (e.g. /Bio-page/publications/).
    set_script_prefix(f"{BASE_PATH}/")

    # Render everything first: if a page fails, the previous export stays untouched.
    client = Client()
    documents = {target: render_page(client, route) for route, target in PAGES.items()}
    documents["404.html"] = render_not_found()
    assets = referenced_static_files(documents.values())
    missing = [name for name in assets if not (STATIC_SOURCE / name).is_file()]
    if missing:
        raise RuntimeError(f"Pages reference static files that do not exist: {missing}")

    if DOCS_DIR.exists():
        shutil.rmtree(DOCS_DIR)
    DOCS_DIR.mkdir(parents=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    for target, html in documents.items():
        output_path = DOCS_DIR / target
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(html, encoding="utf-8")

    for name in assets:
        destination = STATIC_TARGET / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(STATIC_SOURCE / name, destination)

    size_kb = sum(path.stat().st_size for path in DOCS_DIR.rglob("*") if path.is_file()) / 1024
    print(f"Exported {len(documents)} pages and {len(assets)} static files to {DOCS_DIR} ({size_kb:.0f} KB)")


if __name__ == "__main__":
    main()
