# Knowledge cards: the three depth levels

Human-facing knowledge is delivered as generated HTML cards at three depths, the Pareto ladder: each level puts the highest-return knowledge first and makes the next level opt-in, because marginal returns diminish as you go deeper.

- **Level 1, the overview card (the ~10% of the source that yields ~40% of the results).** One page listing all topics. Always generated when a material is first presented or uploaded.
- **Level 2, the chapter cards (→ ~50%).** One card per chapter, comprehensive yet brief.
- **Level 3, the interiorize-and-apply cards (→ ~80%, on demand).** One card per concept, generated only when requested.

All cards follow the convention of [human-outlining.md](human-outlining.md) and are generated views of Markdown sources via [scripts/build-cards.py](../scripts/build-cards.py) (see [index-and-scripts.md](index-and-scripts.md)).

## Level 1: the overview card

The first deliverable, always generated when a material is first presented or uploaded.

**What it is.** A single 1-page HTML card listing all topics of the material. No slides, no deck, no navigation: the whole material, comprehensively listed, on one page.

**Rules.**
- Comprehensive yet brief: every chapter, section, and unit of the source appears, exactly once, following the source's own structure and order. Compression comes from shorter descriptions, never from omission.
- Each entry: the topic name plus a one-line description of its core contribution.
- One page: the overview must fit a single screen scroll without pagination. For large sources, group chapters into concept rows following the source's own parts.
- Written per [human-outlining.md](human-outlining.md): plain language, no verbosity, no AI slop.

**Why.** The Pareto entry point. After one minute the user knows what exists in the material and where to look later. The index itself carries the authors' integrated knowledge; presenting it is the first lesson.

**Source:** `learning/<material>/level-1.md`.

## Level 2: the chapter cards

The second deliverable, generated per chapter (or concept group) after the overview card.

**What it is.** One HTML card per chapter: the comprehensive yet brief presentation of that chapter's contents, in the human-facing convention.

**Card structure.**
1. Short opening paragraph (2-3 sentences): what the chapter contributes and why it matters.
2. Subheadings mirroring the chapter's own structure: its sections, in the source's order.
3. Bulleted lists under each subheading: one bullet per unit, each with a one-line description.

**Rules.**
- Comprehensive: every section of the chapter appears; nothing is silently dropped.
- Brief: one line per description; compression never becomes omission.
- One card per chapter; cards are standalone pages, opened on demand from the overview, not a linear deck.

**Why.** Reading the chapter cards, the user is informed about the concepts and knows when each is broadly applied: roughly 50% of the practical value of the source.

**Source:** `learning/<material>/chapters/<slug>.md`.

## Level 3: the interiorize-and-apply cards

The third deliverable, generated **on demand** for individual concepts. Opt-in: diminishing marginal returns apply, and the user chooses where to stop.

**What it is.** One HTML card per concept, designed to move the user from informed to interiorized: from recognizing the concept to being able to apply it.

**Card structure.**
1. The concept: name and the one-sentence core idea to interiorize, in an emphasized line.
2. Worked example: one example from the source, faithful to it, chosen to show the concept's trade-off in action.
3. Apply it: a short prompt connecting the concept to the user's own current project or problem. This bridges to real work and to the session loop.

**Rules.**
- One card per concept, not per chapter; a chapter's Level 2 card links to its Level 3 cards.
- Max one example per card; exactly one interiorize sentence; exactly one apply-it prompt.
- The apply-it prompt is generated from the user's actual context; if none is known, ask.

**Why.** With examples interiorized and a grasp of what each concept is, the user reaches ~80% of the source's practical value. Beyond this level, further depth comes from the session loop, not from more summary material.

**Source:** `learning/<material>/concepts/<slug>.md`.
