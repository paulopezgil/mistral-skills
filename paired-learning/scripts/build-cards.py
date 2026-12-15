#!/usr/bin/env python3
"""Render Paired Learning HTML cards from standardized Markdown sources.

Cards are generated views: edit the Markdown, re-run this script, never
hand-edit the HTML. Source type (book, course, slides) is absorbed by the
Markdown layer; this script only consumes the fixed conventions below.

Internal depth levels are never rendered into the HTML: level vocabulary is
for the agent only. The user sees the material index, chapter cards, and
interiorize-and-apply cards, unlabelled.

Source conventions (per material folder, e.g. learning/<material>/):

  level-1.md                      the material index (comprehensive overview)
    # Material title
    meta: one line of source info
    intro: the short opening paragraph (single line)
    ## Group name                 (e.g. a book's part)
    - **Topic** | one-line contribution | slug
    (slug optional: when present and the artifact exists at
     chapters/<slug>.html, the topic title links to it)

  chapters/<slug>.md              one chapter card per file
    # Chapter N · Title
    intro: the short opening paragraph (single line)
    ## Section name
    - **Unit** | one-line description

  concepts/<slug>.md              one interiorize-and-apply card per file
    # Concept name
    interiorize: the one-sentence core idea
    example: the worked example (single line)
    apply: the apply-it prompt (single line; following "- " lines become an ordered list)

**bold** is allowed and rendered as <b>. Everything is HTML-escaped otherwise.

Usage:
    python build-cards.py learning/<material> -o learning/<material>
"""
import argparse
import html
import os
import re
import sys

INDEX_CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 760px; margin: 0 auto; padding: 28px 18px 60px; }
h1 { font-size: 1.35rem; margin: 0 0 6px; }
.sub { color: #4b5563; font-size: .95rem; line-height: 1.55; margin: 0 0 8px; }
.meta { color: #9ca3af; font-size: .78rem; margin: 0 0 20px; }
h2 { font-size: .8rem; text-transform: uppercase; letter-spacing: .06em; color: #2563eb; margin: 26px 0 8px; }
ul { margin: 0; padding-left: 0; list-style: none; }
li.topic { border-bottom: 1px solid #f1f5f9; padding: 10px 0; }
li.topic:last-child { border-bottom: none; }
.chev { font: inherit; font-size: .8rem; color: #94a3b8; background: none; border: none; cursor: pointer; padding: 0 8px 0 0; width: 1.4em; text-align: left; }
.t-title { font-weight: 600; font-size: .95rem; color: #111827; text-decoration: none; }
a.t-title:hover { color: #2563eb; }
span.t-title { color: #111827; }
.mini { display: none; background: #fff; border: 1px solid #e5e7eb; border-radius: 10px; padding: 12px 14px; margin: 8px 0 2px 1.6em; font-size: .9rem; line-height: 1.5; color: #4b5563; }
li.topic.open .mini { display: block; }
.mini a { display: inline-block; margin-top: 8px; color: #2563eb; text-decoration: none; font-size: .82rem; border: 1px solid #e5e7eb; border-radius: 999px; padding: 3px 10px; }
.mini a:hover { border-color: #2563eb; }
"""

CHAPTER_CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 760px; margin: 0 auto; padding: 28px 18px 60px; }
h1 { font-size: 1.25rem; margin: 0 0 6px; }
.sub { color: #4b5563; font-size: .95rem; line-height: 1.55; margin: 0 0 20px; }
h2 { font-size: .95rem; margin: 22px 0 8px; }
ul { margin: 0; padding-left: 20px; }
li { margin: 7px 0; font-size: .92rem; line-height: 1.5; }
li b { font-weight: 600; }
li span { color: #6b7280; }
.backlink { display: block; color: #2563eb; font-size: .8rem; text-decoration: none; margin-bottom: 18px; }
"""

CONCEPT_CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 720px; margin: 0 auto; padding: 28px 18px 60px; }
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
    """Parse a card source: '# Title', key: value lines, '## Section' groups, '- a | b | c' bullets."""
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
                parts = [p.strip() for p in s[2:].split("|")]
                group["items"].append(parts)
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


def page(title, css, body):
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
      {body}
    </main>
  </body>
</html>
"""


def render_index(doc, out_dir):
    """The material index: comprehensive overview with expandable topic mini-cards.

    Each topic row toggles a mini-card with its one-line contribution; when the
    topic's artifact exists (chapters/<slug>.html), the title links to it and the
    mini-card carries a link too. This page carries the top-of-the-ladder
    knowledge: every topic of the source, briefly explained.
    """
    meta = f'<p class="meta">{inline(doc["kv"].get("meta", ""))}</p>' if doc["kv"].get("meta") else ""
    intro = f'<p class="sub">{inline(doc["kv"].get("intro", ""))}</p>' if doc["kv"].get("intro") else ""
    groups = ""
    for g in doc["groups"]:
        items = ""
        for row in g["items"]:
            name = row[0]
            desc = row[1] if len(row) > 1 else ""
            slug = row[2] if len(row) > 2 else ""
            artifact = None
            if slug:
                for sub in ("chapters", "concepts"):
                    cand = os.path.join(out_dir, sub, slug + ".html")
                    if os.path.exists(cand):
                        artifact = os.path.join(sub, slug + ".html").replace(os.sep, "/")
                        break
            if artifact:
                title_html = f'<a class="t-title" href="{artifact}">{inline(name)}</a>'
                link = f'<a href="{artifact}">Read the material →</a>'
            else:
                title_html = f'<span class="t-title">{inline(name)}</span>'
                link = ""
            mini = f'<div class="mini">{inline(desc)}{link}</div>' if desc else ""
            items += (f'<li class="topic"><button class="chev" '
                      f'onclick="this.parentNode.classList.toggle(\'open\')">▸</button>'
                      f'{title_html}{mini}</li>')
        groups += f'<h2>{inline(g["name"])}</h2><ul>{items}</ul>'
    body = f'<h1>{inline(doc["title"])}</h1>{intro}{meta}{groups}'
    return page(doc["title"], INDEX_CSS, body)


def render_chapter(doc, material_title):
    intro = f'<p class="sub">{inline(doc["kv"].get("intro", ""))}</p>' if doc["kv"].get("intro") else ""
    groups = ""
    for g in doc["groups"]:
        items = "".join(
            f"<li>{inline(r[0])} <span>{inline(r[1]) if len(r) > 1 else ''}</span></li>"
            for r in g["items"])
        groups += f'<h2>{inline(g["name"])}</h2><ul>{items}</ul>'
    body = (f'<a class="backlink" href="../level-1.html">← {inline(material_title)}</a>'
            f'<h1>{inline(doc["title"])}</h1>{intro}{groups}')
    return page(doc["title"], CHAPTER_CSS, body)


def render_concept(doc, material_title):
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
    body = (f'<a class="backlink" href="../level-1.html">← {inline(material_title)}</a>'
            f'<h1>{inline(doc["title"])}</h1>{core_html}{example_html}{apply_html}')
    return page(doc["title"], CONCEPT_CSS, body)


def main():
    ap = argparse.ArgumentParser(description="Render Paired Learning cards.")
    ap.add_argument("material_dir", help="learning/<material> folder")
    ap.add_argument("-o", "--out", required=True, help="output folder for HTML files")
    args = ap.parse_args()
    src, out = args.material_dir, args.out
    os.makedirs(out, exist_ok=True)
    count = 0

    # Material title for backlinks
    material_title = os.path.basename(os.path.normpath(src)).replace("-", " ").title()
    l1 = os.path.join(src, "level-1.md")
    if os.path.exists(l1):
        doc = parse_kv_blocks(l1)
        if doc["title"]:
            material_title = doc["title"]

    if os.path.exists(l1):
        count += 1

    ch_out = os.path.join(out, "chapters")
    os.makedirs(ch_out, exist_ok=True)
    for name in sorted(os.listdir(os.path.join(src, "chapters")) if os.path.isdir(os.path.join(src, "chapters")) else []):
        if not name.endswith(".md"):
            continue
        doc = parse_kv_blocks(os.path.join(src, "chapters", name))
        with open(os.path.join(ch_out, name[:-3] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_chapter(doc, material_title))
        count += 1

    co_out = os.path.join(out, "concepts")
    os.makedirs(co_out, exist_ok=True)
    for name in sorted(os.listdir(os.path.join(src, "concepts")) if os.path.isdir(os.path.join(src, "concepts")) else []):
        if not name.endswith(".md"):
            continue
        doc = parse_kv_blocks(os.path.join(src, "concepts", name))
        with open(os.path.join(co_out, name[:-3] + ".html"), "w", encoding="utf-8") as f:
            f.write(render_concept(doc, material_title))
        count += 1

    # The material index renders last: its topic links depend on which
    # chapter and concept artifacts already exist.
    if os.path.exists(l1):
        with open(os.path.join(out, "level-1.html"), "w", encoding="utf-8") as f:
            f.write(render_index(parse_kv_blocks(l1), out))

    print("rendered %d cards to %s" % (count, out))


if __name__ == "__main__":
    main()
