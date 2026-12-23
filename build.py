#!/usr/bin/env python3
"""Build the static site: convert Markdown pages in content/ to HTML in docs/,
injecting the menu from menu.yaml into every page using template.html.

index.md becomes docs/index.html (served at the site root).
Every other page <name>.md becomes docs/<name>/index.html (served at /site/<name>/).

All links and the stylesheet are RELATIVE, so the generated docs/ directory
works identically when opened directly from disk (file://), served by
'python3 -m http.server -d docs', or deployed on GitHub Pages.

Usage: python3 build.py
Optional: pip install markdown  (richer Markdown support; a minimal
built-in fallback converter is used otherwise).
"""
import re
import shutil
import pathlib
import html as html_mod

ROOT = pathlib.Path(__file__).parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"


def read_text(path):
    """Read a text file: prefer UTF-8, fall back to Latin-1 for files
    saved with a legacy encoding (e.g. an editor that wrote ANSI)."""
    data = path.read_bytes()
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        print(f"warning: {path} is not valid UTF-8, reading as Latin-1")
        return data.decode("latin-1")


def load_menu():
    menu = []
    for line in read_text(ROOT / "menu.yaml").splitlines():
        line = line.strip()
        if line.startswith("#") or not line:
            continue
        m = re.match(r"-\s*(\w+)\s*:\s*(.+)$", line)
        if m:
            menu.append((m.group(1), m.group(2).strip()))
    return menu


def md_to_html(text):
    try:
        import markdown  # optional, richer support if installed
        return markdown.markdown(text)
    except ImportError:
        pass
    out, in_list = [], False
    for line in text.splitlines():
        s = line.strip()
        if not s:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        # raw HTML lines pass through unchanged (e.g. <img>, <script>)
        if s.startswith("<") and s.endswith(">"):
            out.append(s)
            continue
        s = html_mod.escape(s)
        # Markdown image syntax ![alt](src) -> <img>
        s = re.sub(r"!\[(.*?)\]\((.+?)\)", r'<img src="\2" alt="\1">', s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)
        hm = re.match(r"^(#{1,6})\s+(.*)", s)
        if hm:
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{hm.group(2)}</h{lvl}>")
        elif s.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{s[2:]}</li>")
        else:
            out.append(f"<p>{s}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def main():
    menu = load_menu()
    template = read_text(ROOT / "template.html")
    OUT.mkdir(exist_ok=True)

    def menu_html(prefix, home):
        # prefix: "./" for the root page, "../" for subpages
        items = []
        for slug, label in menu:
            href = home if slug == "index" else f"{prefix}{slug}/"
            items.append(f'      <li><a href="{href}">{label}</a></li>')
        return "\n".join(items)

    for f in CONTENT.glob("*.md"):
        title = f.stem.replace("-", " ").replace("_", " ").title()
        body = md_to_html(read_text(f))
        if f.stem == "index":
            # root page: links relative to docs/
            prefix = ""
            menu_html_str, css, home = menu_html("./", "./"), "style.css", "./"
        else:
            # subpage: links go one level up
            prefix = "../"
            menu_html_str, css, home = menu_html("../", "../"), "../style.css", "../"
        page = (template.replace("{{MENU}}", menu_html_str)
                         .replace("{{TITLE}}", html_mod.escape(title))
                         .replace("{{CSS}}", css)
                         .replace("{{HOME}}", home)
                         .replace("{{PREFIX}}", prefix)
                         .replace("{{CONTENT}}", body))
        if f.stem == "index":
            (OUT / "index.html").write_text(page)
        else:
            target = OUT / f.stem
            target.mkdir(exist_ok=True)
            (target / "index.html").write_text(page)
        print(f"built {f.stem}")

    # copy shared assets so the published site can load them
    # (CNAME tells GitHub Pages which custom domain this site is served on)
    for asset in ("style.css", "quotes.js", "CNAME"):
        src = ROOT / asset
        if src.exists():
            shutil.copy(src, OUT / asset)
    img_src = ROOT / "images"
    if img_src.is_dir():
        shutil.copytree(img_src, OUT / "images", dirs_exist_ok=True)
    (OUT / ".nojekyll").write_text("")


if __name__ == "__main__":
    main()
