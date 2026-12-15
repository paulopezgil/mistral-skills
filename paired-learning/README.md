# Paired Learning

A skill for learning together: a human and an AI agent work through the same material in parallel, so that at the end both know the same thing. The human follows a structured curriculum; the agent accumulates a reusable skill. Each study session teaches the human, quizzes them, and distills the same knowledge into the skill.

## A look at the deliverable

Start with the example: [examples/software-architecture-primer.html](examples/software-architecture-primer.html), a primer deck built from *Fundamentals of Software Architecture* (Richards & Ford). Open it in a browser: an index screen, then one chapter slide per concept, then an expandable example layer. That single file is what a whole book looks like after intake: the whole material, navigable in ten minutes, before any study session has happened.

## What problem it solves

AI assistants are biased toward action: asked to build something, they jump straight to implementation. The missing piece is a methodology, and methodologies live in books and courses the assistant has only shallowly absorbed. Meanwhile, humans facing the same material have the opposite problem: they can learn the methodology, but it does not stay available in their tools.

Paired Learning closes both gaps at once: the human learns the material properly (with teaching, active recall, and spaced repetition), and the agent turns it into a durable skill that activates in real work afterwards. The output is not just a certificate of reading; it is a working skill in your harness plus a study system for yourself.

## Why it is called paired learning

Two learners sit at the same table. Neither just consumes the material:

- The **human** learns through narrative explanation, worked examples, and quizzes that force retrieval rather than rereading.
- The **agent** learns through distilled reference files written for how it works: compressed, imperative, routed on demand.

They converge on one shared artifact, the concept map: nodes and trade-offs both can consult. Because both layers are tested against the same content, each session ends with a sync check. If you cannot reproduce the concept map's relationships, the human layer failed. If the agent cannot answer from its reference files, the agent layer failed. Two learners, one graph of knowledge.

## The philosophy

### The source's own structure is part of the knowledge

When a book has an index, a course has modules, or a deck has sections, that classification was designed by humans who already integrated the knowledge. The structure itself carries implicit value: it encodes a human way of grouping and sequencing the information. Paired Learning therefore preserves the source's own presentation in the outline stage instead of re-bucketing it. The author's map of the territory is a deliverable, not an inconvenience.

### The depth ladder: the Pareto rule for learning

A large source cannot be absorbed linearly by anyone, human or agent. But knowledge follows the Pareto rule: a small fraction of the source material yields most of the results. The primer deck is built to exploit that pattern, and it is always generated when a material is first presented or uploaded, because the overview itself is the first lesson.

The ladder, using the software architecture book as the example:

- **Level 0, the index screen (10% of the source → ~40% of the results).** The whole book in one screen: one line per chapter with its core contribution ("Architecture Characteristics: measurable success criteria, always trading off"). After one minute the user knows what exists, what each part contributes, and where to look later. This level alone transforms a 500-page book from an unknown territory into a mapped one.
- **Level 1, the chapter slide (→ ~50%).** One slide per concept group: a core-idea sentence, a short list of key concepts, and a list of when to apply each. If the user is informed about the concepts and knows when to apply each one as they are presented broadly, roughly half of the practical value of the book is already there.
- **Level 2, the example layer (→ ~80%).** Per slide, expanded on click: one worked example plus one sentence to interiorize ("every architecture decision is valid only relative to its context"). When the user sees examples, interiorizes the core idea under each concept, and grasps what the concept *is*, the return curve reaches roughly 80% of what studying the full book delivers.
- **Beyond Level 2, diminishing marginal returns.** Each further iteration (the session loop: teaching, quizzing, applying to real work) still adds value, but less and less. The skill's job is to make the cheap levels excellent and let the user decide where to stop.

The numbers are a heuristic, not a measurement. What matters is the shape: the deck puts the highest-return knowledge first and makes each deeper level opt-in.

### The agent already knows a lot; what it needs is guidance

Modern agents carry broad knowledge from training. Restating what they can infer wastes their scarcest resource, context. The agent layer therefore encodes only what the model cannot figure out alone: the source's specific concepts, taxonomies, trade-offs, and procedures. This is why human knowledge and agent knowledge are produced as separate layers rather than one shared document:

- The agent layer is compressed and imperative, built for routing and execution. It fails by loading too much.
- The human layer is narrative and motivating, built for first understanding and retention. It fails by rereading without retrieving.

A merged document would fail both audiences at once, and you could not tell whose learning was broken. The layers stay separate and converge only at the concept map.

### Progressive disclosure, twice

The skill follows the open Agent Skills standard: a minimal SKILL.md router plus concept-scoped reference files loaded only when needed. This mirrors how humans study too: an overview first, detail on demand. One knowledge graph, two progressive-disclosure interfaces. The primer deck is the human's router: Level 0 is its frontmatter, Level 1 its reference files, Level 2 its loaded-on-demand detail.

## The workflow

0. **Find material** (if none provided): the agent researches current, industry-standard sources for the goal and presents a ranked shortlist.
1. **Intake**: the material is outlined for the human (following its own structure), the **primer deck is generated** (index screen + chapter slides + example layer, the depth ladder above), a skill skeleton is proposed (grouped by concept, encoding only what the agent cannot infer), and a curriculum is proposed (units with testable learning outcomes, sequenced for humans). The user approves all of it.
2. **Session loop**, one unit per session: resume, teach, quiz, distill, sync. Every quiz miss becomes a flashcard; every session updates the concept map, the reference files, and the progress file.
3. **Storage**: the user decides where the skill and the knowledge base live (GitHub, Drive, local, harness-native); if unspecified, the agent uses the most obvious default for each. The skill installs through the harness's skill mechanism (a default, not an obligation); learning materials are canonical Markdown and CSV, with HTML as a generated study pack.

The skill grows as you learn: after the first units it already activates on real questions, and by the last unit you and your agent have genuinely covered the same ground.

## Repository layout

```
paired-learning/
├── SKILL.md                       # Router: fixed principles + workflow + reference index
├── README.md                      # This document
├── scripts/
│   └── build-primer.py            # Primer deck generator (Markdown source → self-contained HTML)
├── examples/
│   └── software-architecture-primer.html   # Example primer deck (Fundamentals of Software Architecture)
└── references/
    ├── human-outlining.md         # Presenting contents to humans
    ├── human-facing-materials.md  # The primer deck: depth ladder, layout rules, generation
    ├── skill-skeleton.md          # Converting a source outline into a skill structure
    ├── curriculum.md              # Building the learning curriculum
    ├── layers-and-formats.md      # Agent vs human vs shared layers; source formats
    └── storage-policy.md          # Where the skill and knowledge base live
```
