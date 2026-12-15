#!/usr/bin/env python3
"""Render a single paired-learning card: Markdown (canonical) -> standalone HTML (view).

Conventions (see references/human-deliverables.md):
  - YAML front matter: title, type, backlink, source (single-line strings)
  - Markdown subset: "## " and "### " headings, "- " bullets, paragraphs
  - **bold**         -> key terms, keywords only (skimmable skeleton)
  - <u>underline</u> -> phrases or short passages worth picking out
  - *italic*
  - [[path|label]] or [[path]] -> link to "path.html" (Obsidian-style, no .md)

Judgment lives in the Markdown source; this script only renders.

Usage: render-card.py <card.md> [out.html]
Output defaults next to the source. Cards live in chapters/ or concepts/, so
backlinks point at ../index.html.
"""
import html
import os
import re
import sys

INLINE = re.compile(r"(\[\[[^\]]+\]\])|(<u>.*?</u>)|(\*\*[^*]+\*\*)|(\*[^*]+\*)")

CARD_CSS = """
:root { font-family: Inter, system-ui, -apple-system, sans-serif; color: #16202c; background: #f6f7f9; }
body { margin: 0; }
.wrap { max-width: 760px; margin: 0 auto; padding: 36px 24px 64px; }
.backlink { font-size: 13px; color: #64748b; margin-bottom: 18px; }
.backlink a { color: #1d4ed8; text-decoration: none; }
.backlink a:hover { text-decoration: underline; }
h1 { font-size: 26px; line-height: 1.25; margin: 0 0 10px; }
.source { display: inline-block; background: #e2e8f0; color: #334155; font-size: 12px; padding: 3px 10px; border-radius: 999px; margin: 0 0 22px; }
h2 { font-size: 19px; margin: 28px 0 8px; color: #334155; }
h3 { font-size: 15px; margin: 20px 0 6px; color: #475569; }
p { font-size: 15px; line-height: 1.7; }
ul { padding-left: 22px; }
li { font-size: 15px; line-height: 1.6; margin: 4px 0; }
strong { font-weight: 600; }
u { text-decoration-thickness: 2px; text-decoration-color: #d4a72c; }
a { color: #1d4ed8; }
"""

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
<div class="wrap">
<p class="backlink">&larr; <a href="../index.html">{backlink}</a></p>
<h1>{title}</h1>
{source_html}
{body}
</div>
</body>
</html>
"""


def _inline_repl(m, prefix=""):
    s = m.group(0)
    if s.startswith("[["):
        path, _, label = s[2:-2].partition("|")
        label = label or path.rsplit("/", 1)[-1]
        return '<a href="%s%s.html">%s</a>' % (prefix, path, html.escape(label))
    if s.startswith("<u>"):
        return "<u>%s</u>" % html.escape(s[3:-4])
    if s.startswith("**"):
        return "<strong>%s</strong>" % html.escape(s[2:-2])
    return "<em>%s</em>" % html.escape(s[1:-1])


def inline(text, prefix=""):
    """Render inline markup (links, bold, underline, italic) with escaping.

    Wiki-links are written relative to the wiki root; prefix adjusts the
    href for the output document's depth ("../" for cards, "" for the index).
    """
    out, pos = [], 0
    for m in INLINE.finditer(text):
        out.append(html.escape(text[pos:m.start()]))
        out.append(_inline_repl(m, prefix))
        pos = m.end()
    out.append(html.escape(text[pos:]))
    return "".join(out)


def parse_front_matter(text):
    """Parse a flat YAML front-matter block (single-line string values)."""
    meta = {}
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().splitlines():
                if ":" in line:
                    k, _, v = line.partition(":")
                    meta[k.strip()] = v.strip()
            text = text[end + 4:]
    return meta, text.lstrip("\n")


def render_body(md, prefix=""):
    """Render the Markdown subset to an HTML body fragment."""
    out, para, in_ul = [], [], False

    def flush_para():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para), prefix))
            para.clear()

    def flush():
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False
        flush_para()

    for line in md.splitlines():
        t = line.strip()
        if not t:
            flush_para()  # blank lines join paragraphs but do not break lists
        elif t.startswith("### "):
            flush()
            out.append("<h3>%s</h3>" % inline(t[4:], prefix))
        elif t.startswith("## "):
            flush()
            out.append("<h2>%s</h2>" % inline(t[3:], prefix))
        elif t.startswith("- "):
            flush_para()
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append("<li>%s</li>" % inline(t[2:], prefix))
        else:
            flush()
            para.append(t)
    flush()
    return "\n".join(out)


def card_html(meta, body_html):
    source_html = ""
    if meta.get("source"):
        source_html = '<span class="source">%s</span>' % html.escape(meta["source"])
    return TEMPLATE.format(
        title=html.escape(meta.get("title", "Untitled")),
        css=CARD_CSS,
        source_html=source_html,
        backlink=html.escape(meta.get("backlink", "Index")),
        body=body_html,
    )


def render_card(src_path, dest_path):
    with open(src_path, encoding="utf-8") as f:
        meta, body_md = parse_front_matter(f.read())
    doc = card_html(meta, render_body(body_md, "../"))
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(doc)


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: render-card.py <card.md> [out.html]")
    src = sys.argv[1]
    dest = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + ".html"
    render_card(src, dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
