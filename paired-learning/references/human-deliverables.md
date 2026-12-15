# Human deliverables

The human layer of Paired Learning is delivered as generated HTML: three levels of cards plus a general index. This file defines each deliverable, its structure and rules, and how they are all generated from canonical Markdown.

All cards follow the convention of [human-outlining.md](human-outlining.md). All HTML is a generated view: edit the Markdown, re-run the scripts, never hand-edit the HTML.

## The depth ladder (why these deliverables)

Knowledge follows the Pareto rule: a small fraction of the source yields most of the results, and marginal returns diminish with depth. Each level puts the highest-return knowledge first and makes the next level opt-in:

- **Level 1, the overview card (the ~10% of the source that yields ~40% of the results).** One page listing all topics. Always generated when a material is first presented or uploaded.
- **Level 2, the chapter cards (→ ~50%).** One card per chapter, comprehensive yet brief.
- **Level 3, the interiorize-and-apply cards (→ ~80%, on demand).** One card per concept, generated only when requested.
- **Beyond Level 3**, depth comes from the session loop (teaching, quizzing, applying), not from more summary material.

## Level 1: the overview card

A single 1-page HTML card listing **all topics of the material**. No slides, no deck: the whole material, comprehensively listed, on one page.

**Rules.**
- Comprehensive yet brief: every chapter, section, and unit appears, exactly once, following the source's own structure and order. Compression comes from shorter descriptions, never from omission.
- Each entry: the topic name plus a one-line description of its core contribution.
- One page: fit a single screen scroll without pagination. For large sources, group chapters into concept rows following the source's own parts.

**Why.** The Pareto entry point: after one minute the user knows what exists and where to look later. The source's index carries the authors' integrated knowledge; presenting it is the first lesson.

**Source:** `learning/<material>/level-1.md`.

## Level 2: the chapter cards

One HTML card per chapter: the comprehensive yet brief presentation of that chapter's contents.

**Card structure.**
1. Short opening paragraph (2-3 sentences): what the chapter contributes and why it matters.
2. Subheadings mirroring the chapter's own structure: its sections, in the source's order.
3. Bulleted lists under each subheading: one bullet per unit, each with a one-line description.

**Rules.**
- Comprehensive: every section appears; nothing is silently dropped. Brief: one line per description; compression never becomes omission.
- One card per chapter; cards are standalone pages opened on demand from the overview, not a linear deck.

**Why.** Reading them, the user is informed about the concepts and knows when each is broadly applied: roughly 50% of the practical value of the source.

**Source:** `learning/<material>/chapters/<slug>.md`.

## Level 3: the interiorize-and-apply cards

One HTML card per concept, generated **on demand** (during teaching or on request). Opt-in: the user chooses where to stop.

**Card structure.**
1. The concept: name and the one-sentence core idea to interiorize, in an emphasized line.
2. Worked example: one example from the source, faithful to it, chosen to show the concept's trade-off in action.
3. Apply it: a prompt connecting the concept to the user's own current project or problem. This bridges to real work and to the session loop.

**Rules.**
- One card per concept, not per chapter; a chapter's Level 2 card links to its Level 3 cards.
- Max one example; exactly one interiorize sentence; exactly one apply-it prompt, generated from the user's actual context (ask if none is known).

**Source:** `learning/<material>/concepts/<slug>.md`.

## The general index

`learning/index.html` is the front door of the knowledge base: every material, its Level 1 overview, its chapter cards, its concept cards, and its progress files, linked with relative paths (works identically from GitHub, Drive, or a local folder). It is generated from the **storage layout, not from content**: the script scans folders and emits links, needs no understanding of the material, and is re-run after every session.

Navigation is the zoom ladder one level up: **index → Level 1 → Level 2 → Level 3**, with backlinks on every card.

## Sources and generation: the pipeline

What varies between sources (book, course, slides, codebase) is **extraction**: deciding what the core contribution of a chapter is. That is judgment work and belongs to the agent, writing standardized Markdown per the [human-outlining.md](human-outlining.md) convention. What does not vary is the **shape** of each card, so rendering is script work:

1. Agent writes Markdown sources in the material folder (`level-1.md`, `chapters/<slug>.md`, `concepts/<slug>.md`; conventions documented in each script's docstring).
2. `python scripts/build-cards.py learning/<material> -o learning/<material>` renders the Level 1, 2, and 3 cards.
3. `python scripts/build-index.py learning -o learning/index.html` rebuilds the general index.

Multiple materials are just multiple folders under `learning/`; a course and a book are identical downstream of step 1.

**When to run what.**
- **Intake**: after writing the outline, generate the Level 1 card (always) and the Level 2 chapter cards, then rebuild the index.
- **Per session**: after adding or changing any Markdown source, re-run both scripts before storing artifacts.
- **Revisit**: months later, the user opens `index.html` and everything is where it was.
