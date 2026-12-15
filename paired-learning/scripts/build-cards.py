#!/usr/bin/env python3
"""Render Paired Learning HTML cards from standardized Markdown sources.

Cards are generated views: edit the Markdown, re-run this script, never
hand-edit the HTML. Source type (book, course, slides) is absorbed by the
Markdown layer; this script only consumes the fixed conventions below.

Source conventions (per material folder, e.g. learning/<material>/):

  level-1.md                      the Level 1 overview card
    # Title
    meta: one line of source info
    intro: the short opening paragraph (single line)
    ## Group name                 (e.g. a book's part)
    - **Topic** | one-line contribution

  chapters/<slug>.md              one Level 2 chapter card per file
    # Chapter N · Title
    intro: the short opening paragraph (single line)
    ## Section name
    - **Unit** | one-line description

  concepts/<slug>.md              one Level 3 interiorize-and-apply card per file
    # Concept name
    interiorize: the one-sentence core idea
    example: the worked example (single line)
    apply: the apply-it prompt (single line; following "- " lines become an ordered list)

**bold** is allowed and rendered as <b>. Everything is HTML-escaped otherwise.

Usage:
    python build-cards.py learning/<material> -o out/<material>
"""
import argparse
import html
import os
import re
import sys

BASE_CSS = """/*__PALETTE__*/"""

L1_CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 760px; margin: 0 auto; padding: 28px 18px 60px; }
h1 { font-size: 1.35rem; margin: 0 0 6px; }
.sub { color: #4b5563; font-size: .95rem; line-height: 1.55; margin: 0 0 8px; }
.meta { color: #9ca3af; font-size: .78rem; margin: 0 0 20px; }
h2 { font-size: .8rem; text-transform: uppercase; letter-spacing: .06em; color: #2563eb; margin: 26px 0 8px; }
ul { margin: 0; padding-left: 4px; list-style: none; }
li { padding: 7px 0; border-bottom: 1px solid #f1f5f9; font-size: .92rem; line-height: 1.45; }
li:last-child { border-bottom: none; }
li b { font-weight: 600; }
li span { color: #6b7280; }
.backlink { display: block; color: #2563eb; font-size: .8rem; text-decoration: none; margin-bottom: 18px; }
"""

L2_CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 760px; margin: 0 auto; padding: 28px 18px 60px; }
h1 { font-size: 1.25rem; margin: 0 0 6px; }
.tag { display: inline-block; font-size: .7rem; letter-spacing: .04em; text-transform: uppercase; color: #6b7280; border: 1px solid #e5e7eb; border-radius: 999px; padding: 2px 10px; margin-bottom: 14px; }
.sub { color: #4b5563; font-size: .95rem; line-height: 1.55; margin: 0 0 20px; }
h2 { font-size: .95rem; margin: 22px 0 8px; }
ul { margin: 0; padding-left: 20px; }
li { margin: 7px 0; font-size: .92rem; line-height: 1.5; }
li b { font-weight: 600; }
li span { color: #6b7280; }
.backlink { display: block; color: #2563eb; font-size: .8rem; text-decoration: none; margin-bottom: 18px; }
"""

L3_CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 720px; margin: 0 auto; padding: 28px 18px 60px; }
.tag { display: inline-block; font-size: .7rem; letter-spacing: .04em; text-transform: uppercase; color: #6b7280; border: 1px solid #e5e7eb; border-radius: 999px; padding: 2px 10px; margin-bottom: 14px; }
h1 { font-size: 1.2rem; margin: 0 0 14px; }
.core { font-size: 1.02rem; font-weight: 600; background: #eff6ff; border-left: 3px solid #2563eb; padding: 12px 16px; border-radius: 0 10px 10px 0; line-height: 1.5; }
h2 { font-size: .85rem; text-transform: uppercase; letter-spacing: .05em; color: #6b7280; margin: 26px 0 10px; }
.example { background: #fff; border: 1px solid #e5e7eb; border-radius: 12px; padding: 16px 18px; font-size: .93rem; line-height: 1.55; }
.apply { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 12px; padding: 16px 18px; font-size: .93rem; line-height: 1.55; }
.apply ol { margin: 8px 0 0; padding-left: 20px; }
.apply li { margin: 6px 0; }
.backlink { display: block; color: #2563eb; font-size: .8rem; text-decoration: none; margin-bottom: 18px; }
"""


def inline(text):
    t = html.escape(text.strip())
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t


def parse_kv_blocks(path):
    """Parse a card source: '# Title', key: value lines, '## Section' groups, '- a | b' bullets."""
    doc = {"title": "", "kv": {}, "groups": []}
    group = None
    in_apply_list = False
    with open(path, encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if not s:
                continue
            if s.startswith("# "):
                doc["title"] = s[2:].strip()
                continue
            if s.startswith("## "):
                group = {"name": s[3:].strip(), "items": []}
                doc["groups"].append(group)
                in_apply_list = False
                continue
            if s.startswith("- ") and group is not None:
                left, _, right = s[2:].partition("|")
                group["items"].append((left.strip(), right.strip()))
                continue
            m = re.match(r"([a-zA-Z-]+):\s*(.*)", s)
            if m:
                doc["kv"][m.group(1).lower()] = m.group(2).strip()
                in_apply_list = m.group(1).lower() == "apply"
            elif in_apply_list and re.match(r"\d+\.\s", s):
                doc["kv"].setdefault("apply-items", [])
                doc["kv"]["apply-items"].append(re.sub(r"^\d+\.\s*", "", s))
            elif in_apply_list and s.startswith("- "):
                doc["kv"].setdefault("apply-items", [])
                doc["kv"]["apply-items"].append(s[2:])
    return doc


def page(title, css, body, backlink=None):
    back = f'<a class="backlink" href="{backlink[0]}">← {backlink[1]}</a>' if backlink else ""
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{html.escape(title)}</title>
    <style>{css}</style>
  </head>
  <body>
    <main>
      {back}{body}
    </main>
  </body>
</html>
"""


def render_l1(doc, material_name):
    meta = f'<p class="meta">{inline(doc["kv"].get("meta", ""))}</p>' if doc["kv"].get("meta") else ""
    intro = f'<p class="sub">{inline(doc["kv"].get("intro", ""))}</p>' if doc["kv"].get("intro") else ""
    groups = ""
    for g in doc["groups"]:
        items = "".join(
            f"<li>{inline(a)} <span>{inline(b)}</span></li>" if b else f"<li>{inline(a)}</li>"
            for a, b in g["items"])
        groups += f'<h2>{inline(g["name"])}</h2><ul>{items}</ul>'
    body = f'<h1>{inline(doc["title"])}</h1>{intro}{meta}{groups}'
    return page(doc["title"], L1_CSS, body,
                backlink=("../index.html", "knowledge base index"))


def render_l2(doc, material_name):
    intro = f'<p class="sub">{inline(doc["kv"].get("intro", ""))}</p>' if doc["kv"].get("intro") else ""
    groups = ""
    for g in doc["groups"]:
        items = "".join(
            f"<li>{inline(a)} <span>{inline(b)}</span></li>" if b else f"<li>{inline(a)}</li>"
            for a, b in g["items"])
        groups += f'<h2>{inline(g["name"])}</h2><ul>{items}</ul>'
    body = (f'<span class="tag">Level 2 · chapter card</span>'
            f'<h1>{inline(doc["title"])}</h1>{intro}{groups}')
    return page(doc["title"], L2_CSS, body,
                backlink=(f"../level-1.html", "Level 1 · overview"))


def render_l3(doc, material_name):
    apply_items = doc["kv"].get("apply-items", [])
    items_html = ""
    if apply_items:
        items_html = "<ol>%s</ol>" % "".join(f"<li>{inline(i)}</li>" for i in apply_items)
    apply_html = ""
    if doc["kv"].get("apply"):
        apply_html = (f'<h2>Apply it to your project</h2>'
                      f'<div class="apply">{inline(doc["kv"]["apply"])}{items_html}</div>')
    example_html = ""
    if doc["kv"].get("example"):
        example_html = f'<h2>Worked example</h2><div class="example">{inline(doc["kv"]["example"])}</div>'
    core_html = ""
    if doc["kv"].get("interiorize"):
        core_html = f'<div class="core">Interiorize: {inline(doc["kv"]["interiorize"])}</div>'
    body = (f'<span class="tag">Level 3 · interiorize and apply</span>'
            f'<h1>{inline(doc["title"])}</h1>{core_html}{example_html}{apply_html}')
    return page(doc["title"], L3_CSS, body,
                backlink=(f"../level-1.html", "Level 1 · overview"))


def main():
    ap = argparse.ArgumentParser(description="Render Paired Learning cards.")
    ap.add_argument("material_dir", help="learning/<material> folder")
    ap.add_argument("-o", "--out", required=True, help="output folder for HTML files")
    args = ap.parse_args()
    src, out = args.material_dir, args.out
    os.makedirs(out, exist_ok=True)
    material_name = os.path.basename(os.path.normpath(src))
    count = 0

    l1 = os.path.join(src, "level-1.md")
    if os.path.exists(l1):
        with open(os.path.join(out, "level-1.html"), "w", encoding="utf-8") as f:
            f.write(render_l1(parse_kv_blocks(l1), material_name))
        count += 1

    ch_out = os.path.join(out, "chapters")
    os.makedirs(ch_out, exist_ok=True)
    for name in sorted(os.listdir(os.path.join(src, "chapters")) if os.path.isdir(os.path.join(src, "chapters")) else []):
        if not name.endswith(".md"):
            continue
        doc = parse_kv_blocks(os.path.join(src, "chapters", name))
        with open(os.path.join(ch_out, name[:-3] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_l2(doc, material_name))
        count += 1

    co_out = os.path.join(out, "concepts")
    os.makedirs(co_out, exist_ok=True)
    for name in sorted(os.listdir(os.path.join(src, "concepts")) if os.path.isdir(os.path.join(src, "concepts")) else []):
        if not name.endswith(".md"):
            continue
        doc = parse_kv_blocks(os.path.join(src, "concepts", name))
        with open(os.path.join(co_out, name[:-3] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_l3(doc, material_name))
        count += 1

    print("rendered %d cards to %s" % (count, out))


if __name__ == "__main__":
    main()
