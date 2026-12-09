"""Build the ELLA portfolio site.

Reads content.json, fills in templates/index.html with Jinja2, and writes the
finished website to the dist/ folder. Edit content.json to change any text.

Usage:
    python build.py            # build the site into dist/
    python build.py --serve    # build, then preview at http://localhost:8000
"""

import json
import shutil
import sys
from datetime import date
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
STATIC = ROOT / "static"

# Folders that already live in this repository and should stay online,
# such as an existing blog. They are copied into the site as they are.
KEEP_FOLDERS = ["blog"]

# Simple line icons for the service cards, keyed by the "icon" value in content.json.
ICONS = {
    "spark": '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.4L12 15l-1.8-4.6L5.5 9l4.7-1.4z"/><path d="M19 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "code": '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 21h8M9 9l-2 2 2 2M15 9l2 2-2 2"/>',
    "clipboard": '<rect x="4" y="4" width="16" height="17" rx="2"/><path d="M9 3h6v3H9zM8.5 12l2 2 4-4M8.5 17h7"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/><path d="M8.5 11h7M8.5 14h4"/>',
}


def icon_svg(paths: str) -> str:
    return (
        '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        f"{paths}</svg>"
    )


def build() -> None:
    content = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))

    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    html = env.get_template("index.html").render(
        **content,
        icons={name: icon_svg(paths) for name, paths in ICONS.items()},
        year=date.today().year,
    )

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    (DIST / "index.html").write_text(html, encoding="utf-8")

    for item in STATIC.iterdir():
        if item.is_file():
            shutil.copy2(item, DIST / item.name)

    for folder in KEEP_FOLDERS:
        source = ROOT / folder
        if source.is_dir():
            shutil.copytree(source, DIST / folder)
            print(f"Kept existing folder: {folder}/")

    print(f"Built {DIST / 'index.html'}")


def serve(port: int = 8000) -> None:
    handler = partial(SimpleHTTPRequestHandler, directory=str(DIST))
    print(f"Preview at http://localhost:{port}  (press Ctrl+C to stop)")
    ThreadingHTTPServer(("localhost", port), handler).serve_forever()


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        serve()
