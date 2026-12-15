# Human deliverables

The human layer of Paired Learning is delivered as generated HTML: the material index, chapter cards, and interiorize-and-apply cards. The depth levels are internal vocabulary for the agent and are **never rendered into the HTML**: the user sees named artifacts, not level labels.

## The depth ladder (internal)

Knowledge follows the Pareto rule: a small fraction of the source yields most of the results, and marginal returns diminish with depth. Each level puts the highest-return knowledge first and makes the next level opt-in:

- **The material index** (the ~10% of the source that yields ~40% of the results): the comprehensive overview, always generated when a material is first presented or uploaded.
- **Chapter cards** (→ ~50%): one card per chapter, comprehensive yet brief.
- **Interiorize-and-apply cards** (→ ~80%, on demand): one card per concept, generated only when requested.

## The material index

The front door of the material and the first deliverable of knowledge. It is not a bare navigation list.

**Title.** The material's own name (the book title, the course name), never a generic label.

**Content.** The comprehensive overview: a short opening paragraph, one meta line, and every topic of the source grouped by the source's own structure, in its own order.

**Expandable topics.** Each topic row expands into a mini-card with its one-line contribution. The page itself therefore delivers the top-of-the-ladder knowledge: the user expands a topic and immediately knows its core contribution.

**Links to artifacts.** When a topic's artifact exists (chapter card or concept card), the topic title links to it and the mini-card carries a "Read the material" link. Links appear automatically: the script renders the index last, after all artifacts, so each re-run reflects what has been generated so far.

**Source:** `learning/<material>/level-1.md`, bullets `- **Topic** | one-line contribution | slug` (slug optional; links are emitted only when the artifact exists).

## Chapter cards

One HTML card per chapter: the comprehensive yet brief presentation of that chapter's contents.

1. Short opening paragraph (2-3 sentences): what the chapter contributes and why it matters.
2. Subheadings mirroring the chapter's own structure: its sections, in the source's order.
3. Bulleted lists under each subheading: one bullet per unit, each with a one-line description.

Rules: every section appears; compression never becomes omission; one card per chapter, opened on demand from the index. The backlink carries the material's name. **Source:** `chapters/<slug>.md`.

## Interiorize-and-apply cards

One HTML card per concept, generated **on demand** (during teaching or on request).

1. The concept: name and the one-sentence core idea to interiorize, in an emphasized line.
2. Worked example: one example from the source, faithful to it, chosen to show the concept's trade-off in action.
3. Apply it: a prompt connecting the concept to the user's own current project or problem.

Rules: max one example; exactly one interiorize sentence; exactly one apply-it prompt generated from the user's actual context (ask if none is known). **Source:** `concepts/<slug>.md`.

## Sources and generation: the pipeline

What varies between sources (book, course, slides) is **extraction**: deciding what the core contribution of a chapter is. That is judgment work and belongs to the agent, writing standardized Markdown per the [human-outlining.md](human-outlining.md) convention. What does not vary is the shape of each card, so rendering is script work:

1. Agent writes Markdown sources in the material folder (`level-1.md`, `chapters/<slug>.md`, `concepts/<slug>.md`; conventions documented in the script's docstring).
2. `python scripts/build-cards.py learning/<material> -o learning/<material>` renders the chapter cards, the concept cards, and finally the material index (last, so topic links reflect the artifacts that exist).

**Per-session order** (the workflow's sync step): generate the topic's artifacts → update the agent reference files with anything the source covered that the first skill-creation step missed → re-run the script: the index now links the topic to its material.

Multiple materials are just multiple folders under `learning/`, each with its own index; a course and a book are identical downstream of the Markdown sources.
