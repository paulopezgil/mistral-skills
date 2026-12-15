# The knowledge base index and the generation pipeline

The knowledge base is navigable by humans through generated HTML: one index, one Level 1 card per material, chapter and concept cards beneath it. All HTML is a generated view of canonical Markdown; edit the Markdown, re-run the scripts, never hand-edit the HTML.

## The pipeline: judgment in Markdown, rendering in scripts

What varies between sources (book, course, slides, codebase) is **extraction**: deciding what the core contribution of a chapter is, what a concept means. That is judgment work and belongs to the agent, writing standardized Markdown per the [human-outlining.md](human-outlining.md) convention. What does not vary is the **shape** of each card: a Level 1 card is always an opening paragraph plus a grouped topic list, whatever the source was. So rendering is script work:

1. Agent writes Markdown sources in the material folder (`learning/<material>/level-1.md`, `chapters/<slug>.md`, `concepts/<slug>.md`).
2. `python scripts/build-cards.py learning/<material> -o learning/<material>` renders the Level 1, 2, and 3 cards.
3. `python scripts/build-index.py learning -o learning/index.html` rebuilds the general index from the storage layout.

Source conventions are documented in each script's docstring. Multiple materials are just multiple folders under `learning/`; a course and a book are identical downstream of step 1.

## The general index

`learning/index.html` is the front door of the knowledge base: every material, its Level 1 overview, its chapter cards, its concept cards, and its progress files, all linked with relative paths (works identically from GitHub, Drive, or a local folder). It is generated from the **storage layout, not from content**: the script scans folders and emits links, needs no understanding of the material, and is re-run after every session.

Navigation is the zoom ladder one level up: **index → Level 1 → Level 2 → Level 3**, with backlinks on every card. The index is human-facing navigation; the agent's navigation is the SKILL.md router. Same graph, two doors.

## When to run what

- **Intake**: after writing the outline, generate the Level 1 card (always) and the Level 2 chapter cards, then rebuild the index.
- **Per session**: after adding or changing any Markdown source, re-run both scripts before storing artifacts.
- **Revisit**: months later, the user opens `index.html` and everything is where it was.
