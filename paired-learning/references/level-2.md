# Level 2: chapter cards

The second deliverable, generated per chapter (or concept group) after the overview card.

## What it is

One HTML card per chapter: the comprehensive yet brief presentation of that chapter's contents, in the human-facing convention of [human-outlining.md](human-outlining.md).

## Card structure

Per the human-facing convention, applied at chapter scale:

1. **Short opening paragraph** (2-3 sentences): what the chapter contributes and why it matters.
2. **Subheadings mirroring the chapter's own structure**: its sections, in the source's order.
3. **Bulleted lists under each subheading**: one bullet per unit, each with a short one-line description.

## Rules

- Comprehensive: every section of the chapter appears; nothing is silently dropped.
- Brief: descriptions are one line each; compression never becomes omission.
- One card per chapter; cards are standalone pages, opened on demand from the overview, not a linear deck.
- Formatting per [human-outlining.md](human-outlining.md).

## Why this level

Reading the chapter cards, the user is informed about the concepts and knows when each is broadly applied: roughly 50% of the practical value of the source, from a fraction of the reading.

## Source and generation

- Source: `learning/chapters/<chapter>.md` (Markdown, one file per chapter, derived from the outline).
- The HTML card is a generated view: self-contained, inline CSS. Edit the Markdown, regenerate, never hand-edit.
