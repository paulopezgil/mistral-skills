#!/usr/bin/env python3
"""Scan a Paired Learning knowledge base and emit its general index.html.

The index is generated from the storage layout, not from content: it lists
every material in the learning folder and links to each material's Level 1
overview, chapter cards, concept cards, and progress files if present.
Re-run after every session; never hand-edit the output.

Expects each material folder (learning/<material>/) to optionally contain:
    level-1.html        Level 1 overview card
    chapters/*.html     Level 2 chapter cards
    concepts/*.html     Level 3 interiorize-and-apply cards
    curriculum.md, progress.md, concept-map.md, glossary.md

Usage:
    python build-index.py learning -o learning/index.html
"""
import argparse
import html
import os

CSS = """
:root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
body { margin: 0; }
main { max-width: 760px; margin: 0 auto; padding: 28px 18px 60px; }
h1 { font-size: 1.35rem; margin: 0 0 6px; }
.sub { color: #6b7280; font-size: .88rem; margin: 0 0 24px; }
.card { background: #fff; border: 1px solid #e5e7eb; border-radius: 14px; padding: 18px 20px; margin-bottom: 16px; }
.mat-title { font-size: 1.05rem; font-weight: 600; margin: 0 0 4px; }
.mat-title a { color: #111827; text-decoration: none; }
.mat-title a:hover { color: #2563eb; }
.meta { color: #9ca3af; font-size: .78rem; margin: 0 0 10px; }
.row-label { font-size: .7rem; text-transform: uppercase; letter-spacing: .05em; color: #9ca3af; margin: 10px 0 4px; }
.links a { display: inline-block; font-size: .85rem; color: #2563eb; text-decoration: none; border: 1px solid #e5e7eb; border-radius: 999px; padding: 4px 12px; margin: 2px 6px 2px 0; }
.links a:hover { border-color: #2563eb; }
.empty { color: #9ca3af; font-size: .85rem; font-style: italic; }
"""


def rel_link(base, root, *parts):
    target = os.path.relpath(os.path.join(root, *parts), base).replace(os.sep, "/")
    return '<a href="%s">%s</a>' % (html.escape(target), html.escape(parts[-1]))


def pills(base, root, sub, title_fn=None):
    d = os.path.join(root, sub)
    if not os.path.isdir(d):
        return ""
    out = []
    for f in sorted(os.listdir(d)):
        stem, ext = os.path.splitext(f)
        if ext != ".html":
            continue
        text = (title_fn or (lambda s: s))(stem.replace("-", " "))
        target = os.path.relpath(os.path.join(d, stem + ".html"), base).replace(os.sep, "/")
        out.append('<a href="%s">%s</a>' % (html.escape(target), html.escape(text)))
    return "".join(out)


def material_card(name, root, base):
    title = name.replace("-", " ").title()
    l1 = os.path.join(root, "level-1.html")
    title_html = ('<p class="mat-title"><a href="%s">%s</a></p>'
                  % (html.escape(os.path.relpath(l1, base).replace(os.sep, "/")), html.escape(title))
                  ) if os.path.exists(l1) else '<p class="mat-title">%s</p>' % html.escape(title)

    ch = pills(base, root, "chapters")
    co = pills(base, root, "concepts")
    files = "".join(
        rel_link(base, root, f, f.replace(".md", ""))
        for f in ("curriculum.md", "progress.md", "concept-map.md", "glossary.md")
        if os.path.exists(os.path.join(root, f)))

    parts = ['<div class="card">', title_html]
    if os.path.exists(l1):
        parts.append('<p class="meta">Level 1 overview available</p>')
    if ch:
        parts.append('<p class="row-label">Chapter cards</p><div class="links">%s</div>' % ch)
    if co:
        parts.append('<p class="row-label">Concept cards</p><div class="links">%s</div>' % co)
    if files:
        parts.append('<p class="row-label">Knowledge base files</p><div class="links">%s</div>' % files)
    if not (os.path.exists(l1) or ch or co or files):
        parts.append('<p class="empty">no rendered cards yet</p>')
    parts.append("</div>")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser(description="Build the knowledge base index.")
    ap.add_argument("learning_root", help="learning folder containing one folder per material")
    ap.add_argument("-o", "--output", required=True, help="output index.html path")
    args = ap.parse_args()
    root = args.learning_root
    base = os.path.dirname(os.path.abspath(args.output)) or "."
    cards = [material_card(name, os.path.join(root, name), base)
             for name in sorted(os.listdir(root))
             if not name.startswith(".") and os.path.isdir(os.path.join(root, name))]
    body = ('<h1>Knowledge base</h1>'
            '<p class="sub">Every material being learned with Paired Learning: '
            'overview, chapters, concepts, and progress. One address to revisit.</p>'
            + "".join(cards))
    html_doc = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Knowledge base index</title>
    <style>%s</style>
  </head>
  <body>
    <main>%s</main>
  </body>
</html>
""" % (CSS, body)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html_doc)
    print("wrote %s (%d materials)" % (args.output, len(cards)))


if __name__ == "__main__":
    main()
