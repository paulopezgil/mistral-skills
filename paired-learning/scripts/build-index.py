#!/usr/bin/env python3
"""Build the full HTML view of one material wiki: all cards + the material index.

Usage: build-index.py <wiki_dir> [out_dir]

<wiki_dir> layout (see references/human-deliverables.md):
  index.md          material index (title, byline, overview, parts, topics)
  chapters/*.md     chapter cards
  concepts/*.md     concept cards

Renders every card into out_dir (mirroring subpaths), then renders index.html
LAST so the index links reflect every card that exists at run time. In a
session sync, run this once after new cards are written: new titles light up
as links automatically.

index.md topic-line convention (one line per topic, description indented):
  - **10. Layered Architecture Style** [[chapters/ch10-layered]]
    The most common style: code organized into **horizontal layers** ...
The [[wiki-link]] is present only when the card file exists; the script links
the topic title when it does, and leaves it plain otherwise. Never write a
separate "read" button.
"""
import html
import importlib.util
import os
import re
import sys

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "render_card", os.path.join(_here, "render-card.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
render_card = _mod.render_card
inline = _mod.inline

TOPIC = re.compile(r"^- \*\*(\d+)\.\s*(.+?)\*\*(?:\s*\[\[([^\]]+)\]\])?\s*$")

INDEX_CSS = """
:root { font-family: Inter, system-ui, -apple-system, sans-serif; color: #16202c; background: #f6f7f9; }
body { margin: 0; }
.wrap { max-width: 760px; margin: 0 auto; padding: 40px 24px 64px; }
h1 { font-size: 30px; line-height: 1.2; margin: 0 0 6px; }
.byline { color: #64748b; font-size: 14px; margin-bottom: 20px; }
.overview { background: #eef2f7; border-radius: 12px; padding: 18px 20px; font-size: 15px; line-height: 1.65; margin-bottom: 12px; }
.meta { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 28px; }
.meta span { background: #e2e8f0; color: #334155; font-size: 12px; padding: 3px 10px; border-radius: 999px; }
h2.part { font-size: 18px; margin: 34px 0 12px; color: #334155; }
.topic { border: 1px solid #dbe2ea; border-radius: 10px; margin-bottom: 8px; background: #fff; overflow: hidden; }
.topic.open { border-color: #94a3b8; }
.topic-head { display: flex; align-items: baseline; gap: 10px; padding: 12px 16px; cursor: pointer; user-select: none; }
.topic-head:hover { background: #f1f5f9; }
.num { color: #94a3b8; font-size: 13px; font-variant-numeric: tabular-nums; min-width: 26px; }
.title { font-size: 15px; font-weight: 600; }
a.title { color: #1d4ed8; text-decoration: none; }
a.title:hover { text-decoration: underline; }
.caret { margin-left: auto; color: #94a3b8; font-size: 12px; }
.body { display: none; padding: 2px 16px 14px 52px; font-size: 14px; line-height: 1.7; color: #3b4754; }
.topic.open .body { display: block; }
.hint { font-size: 13px; color: #64748b; background: #eef2f7; border-radius: 10px; padding: 10px 14px; margin-top: 40px; }
strong { font-weight: 600; }
u { text-decoration-thickness: 2px; text-decoration-color: #d4a72c; }
"""

INDEX_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
<div class="wrap">
<header>
<h1>{title}</h1>
<div class="byline">{byline}</div>
</header>
<div class="overview">
{overview}
</div>
{chips}
{parts}
<div class="hint">
{hint}
</div>
</div>
<script>
document.querySelectorAll('.topic-head').forEach(function (h) {{
  h.addEventListener('click', function () {{
    h.parentElement.classList.toggle('open');
    var c = h.querySelector('.caret');
    c.textContent = h.parentElement.classList.contains('open') ? '\u25BE' : '\u25B8';
  }});
}});
</script>
</body>
</html>
"""


def parse_index(text):
    """Parse index.md into title, byline, overview paragraphs and parts."""
    title, byline = "", ""
    overview, paras, parts = [], [], []
    section = None

    def flush_para():
        if paras:
            overview.append(" ".join(paras))
            paras.clear()

    for line in text.splitlines():
        t = line.rstrip()
        if t.startswith("# ") and not title:
            title = t[2:].strip()
            continue
        if t.startswith("> ") and not byline:
            byline = t[2:].strip()
            continue
        if t.startswith("## "):
            flush_para()
            name = t[3:].strip()
            section = "overview" if name.lower() == "overview" else "part"
            if section == "part":
                parts.append({"name": name, "topics": []})
            continue
        if section == "overview":
            if t.strip():
                paras.append(t.strip())
            else:
                flush_para()
        elif section == "part" and parts:
            m = TOPIC.match(t)
            if m:
                parts[-1]["topics"].append({
                    "num": m.group(1),
                    "title": m.group(2),
                    "card": m.group(3),
                    "desc": "",
                    "exists": False,
                })
            elif t.startswith("  ") and parts[-1]["topics"]:
                topic = parts[-1]["topics"][-1]
                topic["desc"] = (topic["desc"] + " " + t.strip()).strip()
    flush_para()
    return title, byline, overview, parts


def topic_row(topic):
    t = inline(topic["title"])
    if topic["card"] and topic["exists"]:
        title_html = '<a class="title" href="%s.html">%s</a>' % (topic["card"], t)
    else:
        title_html = '<span class="title">%s</span>' % t
    return (
        '<div class="topic">\n'
        '<div class="topic-head"><span class="num">%s</span>%s'
        '<span class="caret">\u25B8</span></div>\n'
        '<div class="body">%s</div>\n'
        '</div>'
    ) % (html.escape(topic["num"]), title_html, inline(topic["desc"]) or "&nbsp;")


def build(wiki_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)

    # 1. Render all cards first.
    for sub in ("chapters", "concepts"):
        src_d = os.path.join(wiki_dir, sub)
        if not os.path.isdir(src_d):
            continue
        out_d = os.path.join(out_dir, sub)
        os.makedirs(out_d, exist_ok=True)
        for f in sorted(os.listdir(src_d)):
            if f.endswith(".md"):
                render_card(os.path.join(src_d, f), os.path.join(out_d, f[:-3] + ".html"))

    # 2. Parse index.md and resolve which cards exist.
    with open(os.path.join(wiki_dir, "index.md"), encoding="utf-8") as fh:
        text = fh.read()
    title, byline, overview, parts = parse_index(text)
    linked = 0
    for part in parts:
        for topic in part["topics"]:
            if topic["card"] and os.path.exists(os.path.join(wiki_dir, topic["card"] + ".md")):
                topic["exists"] = True
                linked += 1

    chips = '<div class="meta">%s</div>' % "".join(
        "<span>%s</span>" % html.escape(p["name"]) for p in parts
    )
    overview_html = "\n".join("<p>%s</p>" % inline(p) for p in overview)
    parts_html = "\n".join(
        '<h2 class="part">%s</h2>\n%s' % (
            html.escape(p["name"]),
            "\n".join(topic_row(t) for t in p["topics"]),
        )
        for p in parts if p["topics"]
    )
    hint = (
        "%s with a blue title have a dedicated study card generated and linked. "
        "Click any row to expand its summary." % ("Chapters" if linked else "Topics")
    )
    doc = INDEX_TEMPLATE.format(
        title=html.escape(title),
        css=INDEX_CSS,
        byline=html.escape(byline),
        overview=overview_html,
        chips=chips,
        parts=parts_html,
        hint=hint,
    )
    with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote %s (%d topics, %d linked)" % (
        os.path.join(out_dir, "index.html"),
        sum(len(p["topics"]) for p in parts),
        linked,
    ))


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: build-index.py <wiki_dir> [out_dir]")
    wiki_dir = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else wiki_dir
    build(wiki_dir, out_dir)


if __name__ == "__main__":
    main()
