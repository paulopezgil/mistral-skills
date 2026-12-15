# Human-facing materials

Human-facing deliverables are generated HTML views of Markdown sources. Never hand-edit the HTML; edit the source and regenerate.

## The primer deck (overview deliverable)

Always generated when a material is first presented or uploaded, before any session. It is the overview of the whole material in one self-contained HTML file: an index screen plus one chapter slide per concept group, with an optional example layer.

### The depth ladder (Pareto)

The deck encodes the Pareto rule for learning a large source: a small fraction of the material yields most of the results, and each depth level has diminishing marginal returns.

- **Level 0, the index screen**: the whole book in one screen, one line per chapter with its core contribution. This is the 10% of the source that yields ~40% of the results. The index alone lets the user know what exists and where to look later.
- **Level 1, the chapter slide**: one slide per concept group: a core-idea sentence, a key-concepts list, and a when-to-apply list. Reading the slides, the user is informed about the concepts and knows when to apply each one: roughly 50% of the results.
- **Level 2, the example layer**: a worked example plus exactly one interiorize sentence, expanded on click. With examples interiorized and a grasp of the core idea under each concept, the user reaches ~80% of the results.
- **Beyond Level 2** the marginal benefit drops sharply: further depth comes from the session loop (teaching, quizzing, real application), not from reading more summary.

### Layout rules

- The index always fits one screen, regardless of book size: group chapters into concept rows for large sources.
- One slide per concept group (the intake skeleton's grouping, reused).
- Max 5 bullets per list; exactly two lists (key concepts, when to apply); max one example per slide; exactly one interiorize sentence per slide.
- The caps force distillation: without them the deck degenerates into the book again.

### Source and generation

- Source: `learning/primer.md` (format documented in [scripts/build-primer.py](../scripts/build-primer.py)).
- Generate: `python scripts/build-primer.py learning/primer.md -o <material>-primer.html`.
- In GUI harnesses (Vibe), surface the generated file as an HTML Canvas or mini app for interactive preview; elsewhere, open the file in a browser.

## Style

All human-facing writing follows the formatting rules in [human-outlining.md](human-outlining.md): brief, comprehensive, no AI slop, human-centric language.
