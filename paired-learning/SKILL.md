---
name: paired-learning
description: Learn a book or course jointly, human and agent: the human studies via skimmable HTML cards generated from a Markdown wiki, while the agent builds a reusable skill from the same material. Use when the user wants to work through learning material together and build durable knowledge from it.
---

# Paired Learning

Two learners, one graph. The human studies the material through generated, skimmable artifacts; the agent encodes durable, material-specific knowledge into a new skill. Both layers converge on the same concept map but are never merged. Human-facing deliverables are an Obsidian-compatible **Markdown wiki** (canonical); all HTML is a **generated view** of that wiki, produced by the scripts in `scripts/`.

## Principles (fixed)

1. **Two learners, one graph.** A separate human layer (study artifacts) and agent layer (skill encoding), converging at a shared concept map. Never merge the layers.
2. **Encode only what the agent cannot infer.** The agent already knows general knowledge from training; the agent layer records only material-specific facts, decisions, and structure that cannot be reconstructed.
3. **Preserve the source's own structure.** The material's index (book TOC, course syllabus) carries its authors' integrated knowledge. Human deliverables mirror it: same parts, same chapters, same order. Never re-bucket topics.
4. **The depth ladder is internal vocabulary.** material index -> chapter cards -> interiorize-and-apply cards -> diminishing returns. Level names never appear in user-facing artifacts.
5. **Markdown is canonical, HTML is a generated view.** All judgment lives in the Markdown wiki. Scripts only render. Never hand-edit generated HTML.
6. **Compressed, skimmable, never vague.** Brief means compression, never omission. Bold the keywords, underline the load-bearing phrases, so a skim of the markup gives the skeleton. Assume the reader may not know the material's terminology; define it inline.

## Workflow

### Step 0. Find the material
Locate the source: an upload, a URL, a library, or the user's description. Confirm scope and the depth the user wants.

### Step 1. Intake
1. Read the source's own structure (TOC, parts, chapters, syllabus units).
2. Create the Markdown wiki: `learning/<material>/` with `index.md`, `chapters/`, `concepts/`. Formats and exact line conventions: [references/human-deliverables.md](references/human-deliverables.md).
3. Write the material index in `index.md`: the material's name as title, a comprehensive overview, one topic row per chapter with a 2-4 sentence mini-summary (see [references/human-outlining.md](references/human-outlining.md) for the writing convention).
4. Write chapter cards for this session's chapters and concept cards for cross-chapter ideas.
5. Render: `python3 scripts/build-index.py <wiki_dir> <out_dir>`. Cards render first, the index last, so links reflect everything that exists.
6. Draft the learning path ([references/learning-path.md](references/learning-path.md)) and the skill skeleton ([references/skill-creation.md](references/skill-creation.md)).

### Step 2. Session loop
For each study session: study today's unit together, answer questions from the cards, then **sync**:
1. Update the agent-side reference with what the first skill-creation step missed.
2. Write any new chapter or concept cards.
3. Re-run `build-index.py` so new titles light up as links in the index.

### Step 3. Deepening (on demand)
Generate interiorize-and-apply cards for the units the user wants to push to working depth, following the same wiki and rendering pipeline. Stop when returns diminish.

### Step 4. Finish
Verify the wiki is complete and skimmable, the learning path outcomes are testable, and the skill skeleton encodes only non-inferable knowledge. Deliver per [references/artifacts.md](references/artifacts.md); storage locations follow the user's preference, with defaults in that reference.

## Reference index
- [references/human-outlining.md](references/human-outlining.md) - writing convention for all human-facing text
- [references/human-deliverables.md](references/human-deliverables.md) - the Markdown wiki: formats, index and card conventions, rendering pipeline
- [references/learning-path.md](references/learning-path.md) - units, testable outcomes, sequencing, validation
- [references/skill-creation.md](references/skill-creation.md) - outline -> skeleton, mapped to the Agent Skills standard
- [references/artifacts.md](references/artifacts.md) - the three layers, formats, and storage policy
- `scripts/render-card.py` - render one card (Markdown -> HTML) to show a single artifact
- `scripts/build-index.py` - render the full view: all cards + the material index (index last)
- `examples/software-architecture/` - a rendered example (Fundamentals of Software Architecture)
