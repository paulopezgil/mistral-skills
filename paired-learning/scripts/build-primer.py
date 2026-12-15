#!/usr/bin/env python3
"""Build a Paired Learning primer deck: one self-contained HTML file.

The primer deck is the overview deliverable, always generated when a material
is first presented or uploaded. It is a generated view: edit the Markdown
source, regenerate, never hand-edit the HTML.

Source format (learning/primer.md):

    # Deck title

    ## index
    - Chapter name | one-line core idea | slide number

    ## slide 1
    Core: the slide's core-idea sentence.
    ### Key concepts
    - **Concept**: short description
    ### When to apply
    - point
    Example: the worked example (one paragraph).
    Interiorize: the sentence to interiorize.

Layout rules enforced by convention (validate your source against them):
- The index always fits one screen: group chapters into concept rows for large books.
- One slide per concept group, max 5 bullets per list, exactly one interiorize sentence.

Usage:
    python build-primer.py learning/primer.md -o primer.html
"""
import argparse
import html
import re
import sys


def inline(text):
    t = html.escape(text.strip())
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t


def parse(path):
    title, sections, cur = None, [], None
    with open(path, encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if s.startswith("# ") and title is None:
                title = s[2:].strip()
                continue
            if s.startswith("## "):
                cur = {"name": s[3:].strip(), "rows": [], "core": "",
                       "lists": {}, "example": "", "interiorize": "", "block": None}
                sections.append(cur)
                continue
            if cur is None:
                continue
            if s.startswith("### "):
                cur["block"] = s[4:].strip()
                continue
            if s.startswith("- "):
                item = s[2:].strip()
                if cur["name"] == "index":
                    cur["rows"].append([p.strip() for p in item.split("|")])
                elif cur["block"]:
                    cur["lists"].setdefault(cur["block"], []).append(item)
                continue
            low = s.lower()
            for key in ("core:", "example:", "interiorize:"):
                if low.startswith(key):
                    cur[key[:-1]] = s[len(key):].strip()
                    break
    if title is None:
        sys.exit("error: no '# title' line found")
    return title, sections


def build(title, sections):
    index_rows, slide_htmls = [], []
    n = 0
    for sec in sections:
        if sec["name"] == "index":
            for i, row in enumerate(sec["rows"]):
                name, core, target = (row + ["1"] * 3)[:3]
                index_rows.append(
                    '<div class="idx-row" onclick="go(%s)"><span class="idx-num">%d</span>'
                    '<span>%s</span><span class="idx-core">%s</span></div>'
                    % (inline(target), i + 1, inline(name), inline(core)))
        else:
            n += 1
            lists = ""
            for block, items in sec["lists"].items():
                lists += "<h3>%s</h3><ul>%s</ul>" % (
                    inline(block),
                    "".join("<li>%s</li>" % inline(i) for i in items))
            l2 = ""
            if sec["example"] or sec["interiorize"]:
                ex = "<b>Example.</b> %s" % inline(sec["example"]) if sec["example"] else ""
                inner = '<div class="interiorize">Interiorize: %s</div>' % inline(sec["interiorize"]) if sec["interiorize"] else ""
                l2 = ('<button class="l2-toggle" onclick="this.nextElementSibling.classList.toggle('open')">Show example (Level 2)</button>'
                      '<div class="l2">%s%s</div>' % (ex, inner))
            slide_htmls.append(
                '<section class="slide" data-slide="%d">'
                '<span class="lvl-tag">Level 1 · chapter slide</span>'
                '<div class="core">%s</div>%s%s</section>'
                % (n, inline(sec["core"]), lists, l2))
    return TEMPLATE % {
        "title": inline(title),
        "index": "".join(index_rows),
        "slides": "".join(slide_htmls),
        "total": n,
    }


TEMPLATE = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>%(title)s · Primer</title>
    <style>
      :root { font-family: Inter, system-ui, sans-serif; color: #111827; background: #f8fafc; }
      body { margin: 0; }
      main { max-width: 820px; margin: 0 auto; padding: 24px 16px 64px; }
      .progress-top { position: fixed; top: 0; left: 0; right: 0; height: 4px; background: #e5e7eb; z-index: 10; }
      .progress-top span { display: block; height: 100%%; background: #2563eb; width: 0; transition: width .3s; }
      h1 { font-size: 1.4rem; margin: 8px 0 2px; }
      .sub { color: #6b7280; font-size: .85rem; margin: 0 0 20px; }
      .lvl-tag { display: inline-block; font-size: .7rem; letter-spacing: .04em; text-transform: uppercase; color: #6b7280; border: 1px solid #e5e7eb; border-radius: 999px; padding: 2px 10px; margin-bottom: 12px; }
      .card { background: #fff; border: 1px solid #e5e7eb; border-radius: 14px; padding: 20px; }
      .idx-row { display: flex; gap: 12px; align-items: baseline; padding: 10px 4px; border-bottom: 1px solid #f1f5f9; cursor: pointer; }
      .idx-row:hover { background: #f8fafc; border-radius: 8px; }
      .idx-row:last-child { border-bottom: none; }
      .idx-num { color: #94a3b8; font-size: .8rem; min-width: 28px; }
      .idx-core { color: #6b7280; font-size: .85rem; margin-left: auto; text-align: right; }
      .slide { display: none; }
      .slide.active { display: block; }
      .core { font-size: 1.05rem; font-weight: 600; background: #eff6ff; border-left: 3px solid #2563eb; padding: 10px 14px; border-radius: 0 8px 8px 0; margin: 0 0 18px; }
      h3 { font-size: .78rem; text-transform: uppercase; letter-spacing: .05em; color: #6b7280; margin: 18px 0 8px; }
      ul { margin: 0; padding-left: 20px; }
      li { margin: 6px 0; line-height: 1.45; font-size: .95rem; }
      .l2-toggle { font: inherit; font-size: .85rem; margin-top: 18px; padding: 8px 14px; border-radius: 8px; border: 1px dashed #cbd5e1; background: #fff; color: #2563eb; cursor: pointer; }
      .l2 { display: none; margin-top: 14px; background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 10px; padding: 14px 16px; font-size: .9rem; line-height: 1.5; }
      .l2.open { display: block; }
      .l2 .interiorize { margin-top: 10px; padding-top: 10px; border-top: 1px dashed #bbf7d0; font-style: italic; color: #166534; }
      .nav { display: flex; gap: 10px; margin-top: 22px; }
      .nav button { flex: 1; font: inherit; padding: 10px; border-radius: 10px; border: 1px solid #d1d5db; background: #fff; cursor: pointer; }
      .nav button:hover { border-color: #2563eb; color: #2563eb; }
      .nav .home { flex: 0 0 100px; }
      .counter { color: #9ca3af; font-size: .8rem; text-align: center; margin-top: 10px; }
    </style>
  </head>
  <body>
    <div class="progress-top"><span id="pbar"></span></div>
    <main>
      <section class="slide active" data-slide="0">
        <span class="lvl-tag">Level 0 · whole book</span>
        <h1>%(title)s</h1>
        <p class="sub">The 10%% that gives you 40%%: what each part contributes. Click a row for the chapter slide.</p>
        <div class="card" id="index">%(index)s</div>
      </section>
      %(slides)s
      <div class="nav">
        <button class="home" onclick="go(0)">Index</button>
        <button onclick="prev()">← Prev</button>
        <button onclick="next()">Next →</button>
      </div>
      <p class="counter" id="counter"></p>
    </main>
    <script>
      const slides = document.querySelectorAll(".slide");
      let cur = 0;
      function go(n) {
        slides[cur].classList.remove("active");
        cur = Math.max(0, Math.min(slides.length - 1, n));
        slides[cur].classList.add("active");
        document.getElementById("pbar").style.width = (100 * cur / (slides.length - 1)) + "%%";
        document.getElementById("counter").textContent = cur === 0 ? "Level 0 · index" : "Slide " + cur + " of " + (slides.length - 1);
        window.scrollTo(0, 0);
      }
      function next() { go(cur + 1); }
      function prev() { go(cur - 1); }
      document.addEventListener("keydown", (e) => {
        if (e.key === "ArrowRight") next();
        if (e.key === "ArrowLeft") prev();
      });
      go(0);
    </script>
  </body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description="Build a Paired Learning primer deck.")
    ap.add_argument("source", help="primer Markdown source (learning/primer.md)")
    ap.add_argument("-o", "--output", default="primer.html", help="output HTML file")
    args = ap.parse_args()
    title, sections = parse(args.source)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(build(title, sections))
    print("wrote %s (%d slides)" % (args.output, sum(1 for s in sections if s["name"] != "index")))


if __name__ == "__main__":
    main()
