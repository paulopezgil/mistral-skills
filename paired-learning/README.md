# Paired Learning

A skill for learning together: a human and an AI agent work through the same material in parallel, so that at the end both know the same thing. The human follows a structured curriculum; the agent accumulates a reusable skill. Each study session teaches the human, quizzes them, and distills the same knowledge into the skill.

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

### The agent already knows a lot; what it needs is guidance

Modern agents carry broad knowledge from training. Restating what they can infer wastes their scarcest resource, context. The agent layer therefore encodes only what the model cannot figure out alone: the source's specific concepts, taxonomies, trade-offs, and procedures. This is why human knowledge and agent knowledge are produced as separate layers rather than one shared document:

- The agent layer is compressed and imperative, built for routing and execution. It fails by loading too much.
- The human layer is narrative and motivating, built for first understanding and retention. It fails by rereading without retrieving.

A merged document would fail both audiences at once, and you could not tell whose learning was broken. The layers stay separate and converge only at the concept map.

### Progressive disclosure, twice

The skill follows the open Agent Skills standard: a minimal SKILL.md router plus concept-scoped reference files loaded only when needed. This mirrors how humans study too: an overview first, detail on demand. One knowledge graph, two progressive-disclosure interfaces.

## The workflow

0. **Find material** (if none provided): the agent researches current, industry-standard sources for the goal and presents a ranked shortlist.
1. **Intake**: the material is outlined for the human (following its own structure), a skill skeleton is proposed (grouped by concept, encoding only what the agent cannot infer), and a curriculum is proposed (units with testable learning outcomes, sequenced for humans). The user approves all three.
2. **Session loop**, one unit per session: resume, teach, quiz, distill, sync. Every quiz miss becomes a flashcard; every session updates the concept map, the reference files, and the progress file.
3. **Storage**: the user decides where the skill and the knowledge base live (GitHub, Drive, local, harness-native); if unspecified, the agent uses the most obvious default for each. The skill installs through the harness's skill mechanism (a default, not an obligation); learning materials are canonical Markdown and CSV, with HTML as a generated study pack.

The skill grows as you learn: after the first units it already activates on real questions, and by the last unit you and your agent have genuinely covered the same ground.

## Repository layout

```
paired-learning/
├── SKILL.md                      # Router: fixed principles + workflow + reference index
├── README.md                     # This document
└── references/
    ├── human-outlining.md        # Presenting contents to humans
    ├── skill-skeleton.md         # Converting a source outline into a skill structure
    ├── curriculum.md              # Building the learning curriculum
    ├── layers-and-formats.md     # Agent vs human vs shared layers; source formats
    └── storage-policy.md         # Where the skill and knowledge base live
```
