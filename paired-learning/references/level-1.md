# Level 1: the overview card

The first deliverable, always generated when a material is first presented or uploaded.

## What it is

A single 1-page HTML card listing **all topics of the material**, presented in the human-facing convention of [human-outlining.md](human-outlining.md). No slides, no deck, no navigation: the whole material, comprehensively listed, on one page.

## Rules

- **Comprehensive yet brief**: every chapter, section, and unit of the source appears, exactly once, following the source's own structure and order (its index, its module list). Compression comes from shorter descriptions, never from omission.
- Each entry: the topic name plus a one-line description of its core contribution.
- **One page**: the overview must fit a single screen scroll without pagination. For large sources, group chapters into concept rows; the grouping follows the source's own parts.
- Written per the formatting rules of [human-outlining.md](human-outlining.md): plain language, no verbosity, no AI slop.

## Why this level

This is the Pareto entry point: the ~10% of the source that yields ~40% of the results. After one minute the user knows what exists in the material and where to look later. The index itself carries the authors' integrated knowledge; presenting it is the first lesson.

## Source and generation

- Source: `learning/outline.md` (Markdown, the intake outline).
- The HTML card is a generated view of that source: self-contained, inline CSS, no external assets. Edit the Markdown, regenerate the card, never hand-edit the HTML.
