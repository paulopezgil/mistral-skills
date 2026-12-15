---
name: paired-learning
description: |
  Learn material together with a human and an AI agent building the same knowledge in parallel. Use when the user wants to study a book, course, paper, or codebase with the agent, build a skill from learning material, turn a book into a skill, or mentions paired learning, learning outcomes, flashcards, or co-learning with AI.
---

# Paired Learning

Guide a human and an AI agent through the same material so both end up knowing the same thing: the human through structured learning, the agent through a growing skill. The harness teaches; the human learns; the skill accumulates.

## Fixed principles

1. **Two learners, one graph.** Every session produces three artifacts: an agent-layer reference file, human learning material, and one shared, dual-use concept map.
2. **Layers stay separate, converge at the core.** Never merge agent and human material into one document; they fail in different ways (agent: loads too much; human: rereads without retrieving).
3. **Canonical learning data is Markdown + CSV; HTML is a generated view**, never the source.
4. **Storage location is the user's choice; if unspecified, use the most obvious default for each artifact** (see [references/artifacts.md](references/artifacts.md)).
5. **All human-facing material follows the convention of [references/human-outlining.md](references/human-outlining.md)**: comprehensive yet brief, source's own structure, no AI slop.

## Workflow

### Step 0: Find material (only if none provided)

If the user has no material yet, research and recommend learning sources suited to their goal and level: search for current, industry-standard books, courses, or papers on the topic, present a short ranked shortlist with why each fits, and let the user pick. Do not start intake until a material is chosen.

### Step 1: Intake (once per material)

1. **Outline the material**: comprehensive yet brief, following the source's own structure. See [references/human-outlining.md](references/human-outlining.md).
2. **Generate the Level 1 overview card**: a 1-page HTML listing all topics, the first deliverable, always created when the material is first presented or uploaded. See [references/human-deliverables.md](references/human-deliverables.md).
3. **Generate the Level 2 chapter cards**: one HTML card per chapter, comprehensive yet brief. See [references/human-deliverables.md](references/human-deliverables.md).
4. **Propose the skill skeleton**: convert the outline into an agent-focused structure, mapped to the Agent Skills standard. See [references/skill-creation.md](references/skill-creation.md).
5. **Propose the curriculum**: the ordered plan of the human journey. One entry per unit (typically a chapter or concept group), each with:
   - **Learning outcomes**: explicit and testable, phrased as "after this unit, you can ...". Outcomes, not topics, define the unit.
   - **Source units covered** and the agent-layer reference file(s) the unit feeds (or curriculum-only, for soft skills and career content).
   - **Sequencing for humans**, not for the source or the skill: difficulty gradient (prerequisites before advanced), motivation before detail (why the concept matters before its mechanics), explicit prerequisite units. Merge or split source units where it helps pacing; a unit that cannot be taught and quizzed in one session is too big. Mark optional units.
   - **Validation**: every source unit appears in exactly one unit or is explicitly optional/skipped with a reason; every outcome is testable by a quiz question; the order respects prerequisites.
   - Record as `learning/curriculum.md`: a table of units in order (name, outcomes, source units, layer mapping, deliverables) plus a status column (todo / in progress / done).
6. **Render and index**: generate all HTML cards and rebuild the knowledge base index with the pipeline in [references/human-deliverables.md](references/human-deliverables.md).
7. The user approves or edits the outline, cards, skeleton, and curriculum before any session starts. Restructuring is cheap now, expensive at unit 15.

### Step 2: Session loop (one unit per session)

1. **Resume**: pull current state from storage; read the progress file; load the concept map.
2. **Teach** (human layer): learning outcomes for the unit, narrative explanation with motivation, worked examples faithful to the source material.
3. **Quiz**: active-recall questions on the outcomes. Every miss becomes a flashcard. Ask the user to reproduce concept-map relationships from memory.
4. **Distill** (agent layer): write or update the reference file(s) for the unit per the approved skeleton: compressed, imperative, principles only, what the model could not infer alone.
5. **Sync**: learning outcomes and the reference file must cover the same ground before closing. Update the concept map and glossary. Update the progress file, re-run the card and index scripts, and store all artifacts.

**Sync test**: if the human cannot reproduce the concept map's relationships, the human layer failed; if the agent misroutes or cannot answer from the reference file, the agent layer failed. With one merged document these are indistinguishable; this is why the layers stay separate.

**Level 3 on demand**: during teaching or on request, generate interiorize-and-apply cards for individual concepts. See [references/human-deliverables.md](references/human-deliverables.md).

Pacing: one session = one unit (chapter or concept group). Partial skills activate progressively: after early units the target skill already triggers on real questions, and grows as the human does.

### Step 3: Write artifacts

Per the layer rules, formats, and storage policy: see [references/artifacts.md](references/artifacts.md).

### Step 4: Store artifacts

Per the storage policy in [references/artifacts.md](references/artifacts.md).

## Reference index

| File | Contents | Read when |
|---|---|---|
| [references/human-outlining.md](references/human-outlining.md) | The human-facing convention: structure, completeness, formatting rules. The core reference for all human-facing material | Writing any human-facing summary, outline, or card |
| [references/human-deliverables.md](references/human-deliverables.md) | The human deliverables: three card levels, the general index, and the Markdown-to-HTML generation pipeline | Material first presented or uploaded; generating any card; after changing any Markdown source |
| [references/skill-creation.md](references/skill-creation.md) | Source outline to skill skeleton, with the mapping to the Agent Skills standard | Intake, before proposing the skeleton; any skill edit |
| [references/artifacts.md](references/artifacts.md) | Artifacts: the three layers, canonical formats, and the storage policy | Writing any session artifact; any artifact write |
