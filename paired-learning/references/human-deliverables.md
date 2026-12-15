# Human Deliverables: The Markdown Wiki

Human-facing deliverables form an Obsidian-compatible Markdown wiki. Markdown is canonical (all judgment lives here); HTML is a generated view produced by the scripts, never hand-edited.

## Layout

```
learning/<material>/
  index.md          material index (generated -> index.html)
  chapters/*.md     chapter cards      (-> chapters/*.html)
  concepts/*.md     concept cards      (-> concepts/*.html)
```

The wiki mirrors the source's own structure: its parts, its chapters, its order. Concept cards are the only addition, one per cross-chapter idea, cross-linked from the chapters that use it.

## Inline markup (subset)

- `**bold**` for keywords (one to three words), `<u>underline</u>` for phrases or short passages; see [human-outlining.md](human-outlining.md).
- `[[path|label]]` or `[[path]]` for wiki-links, Obsidian-style, **without** the `.md` extension: `[[concepts/trade-off-analysis|trade-off analysis]]`. Both Obsidian and the renderer resolve them.
- `## ` and `### ` headings, `- ` bullets, paragraphs. That is the whole supported subset.

## Card format (chapters/*.md, concepts/*.md)

```markdown
---
title: Layered Architecture Style
type: chapter-card
backlink: Fundamentals of Software Architecture
source: Chapter 10
---

## The style in one paragraph
...
```

Front matter keys: `title`, `type` (`chapter-card` or `concept-card`), `backlink` (the material's name, rendered as the return link), `source` (e.g. `Chapter 10`, `Chapters 2, 4, 18`). The body follows the outlining convention. Links to concepts and sibling chapters use wiki-links.

## Material index format (index.md)

```markdown
---
title: Fundamentals of Software Architecture
type: material-index
---
# Fundamentals of Software Architecture
> Mark Richards & Neal Ford · O'Reilly, 2020 · 24 chapters in 3 parts

## Overview
One or two comprehensive paragraphs, with markup.

## Part I · Foundations (ch 1-8)
- **1. Introduction** [[chapters/ch01-introduction]]
  2-4 sentence mini-summary, with markup, continuing on
  indented lines if needed.
- **2. Architectural Thinking**
  Topics without a card yet carry no wiki-link.
```

Rules:

- The `#` title is the material's own name, never a generic label.
- The `>` line is the byline (author, date, extent).
- `## Overview` holds the comprehensive overview: every topic of the material, briefly.
- Each `##` part heading mirrors the source's parts; chips in the HTML derive from them.
- One topic line per chapter: `- **<num>. <title>**` plus the `[[wiki-link]]` **only when the card file exists**. The description lives on indented lines below it.

## Rendering pipeline

- `python3 scripts/build-index.py <wiki_dir> [out_dir]`: renders every card, then `index.html` **last**, so the index links reflect every card that exists. This is the one command to run per session sync.
- `python3 scripts/render-card.py <card.md> [out.html]`: renders a single card to show one artifact without rebuilding everything.

## Index behavior in HTML

- The topic title itself is the link when its card exists; otherwise plain text. No separate read buttons, ever.
- Topic rows are expandable mini-cards showing the mini-summary; the overview and every summary render the wiki's bold and underline markup.
- Internal depth levels never appear in HTML.

## Per-session order

1. Write or update Markdown sources (judgment happens here).
2. Update the agent-side reference with what the skill's first creation step missed.
3. Run `build-index.py`; new titles light up as links automatically.
4. Never edit HTML; if it is wrong, fix the Markdown and re-render.
