# Artifacts: layers, formats, and storage

Every session produces artifacts in three layers, in canonical formats, stored somewhere chosen by the user. This file defines all three: what the artifacts are, their formats, and where they live.

## The three artifacts per unit

1. **Agent layer** (target skill's `references/*.md`): compressed, imperative, assumes common knowledge. Written to the Agent Skills standard; encode only what the model cannot infer alone. Fails by loading too much.
2. **Human layer** (learning materials: cards, curriculum, progress, flashcards): narrative, motivating, examples-first. Written for first understanding and retention; never compressed to agent style. Fails by rereading without retrieving. Human-facing pieces follow [human-outlining.md](human-outlining.md); deliverables are defined in [human-deliverables.md](human-deliverables.md).
3. **Shared core**: a concept map (nodes = concepts, edges = relationships, each trade-off annotated) and a glossary. Deliberately dual-use: the piece the human revisits later and the piece that most improves the agent's routing.

Never merge layers 1 and 2; converge only at the shared core. If the human cannot reproduce the concept map's relationships, the human layer failed; if the agent misroutes or cannot answer from the reference file, the agent layer failed.

## Canonical formats

- Curriculum, notes, progress, concept map, glossary: **Markdown**.
- Flashcards: **CSV** with columns `front,back,unit`. Diffable, agent-editable, importable into Anki or any spaced-repetition tool.
- All human-facing HTML (cards, index) is a **generated view** of the Markdown sources: regenerate after edits, never hand-edit (see [human-deliverables.md](human-deliverables.md)).

## Storage policy

**Decision order.**
1. **User preference wins.** Ask where artifacts should live and respect any explicit choice, including:
   - Different locations specified separately for the **skill** and the **knowledge base** (e.g. skill in GitHub, learning materials in Google Drive or a local folder).
   - Users who prefer **only creating the skill as files** without ever installing it into their harness; if so, create and store the skill folder only.
2. **Default (no user guidance)**: save each artifact in the most obvious place for the situation:
   - The **skill** goes through the harness's default skill mechanism (Vibe: workspace skill via Context > Skills; Claude Code: local skills folder; claude.ai: uploaded skill). Installing is a default, not an obligation.
   - The **knowledge base** goes to project files or local storage: an existing project repo/folder the user already works in, or a dedicated local folder.

**Options.**

| Option | Best for |
|---|---|
| Git repository | Canonical, versioned, portable storage; sharing |
| Google Drive | User-managed learning materials |
| Local filesystem | CLI/desktop harnesses; fastest loop |
| Harness-native | Activation and drafts (workspace skill, canvas, Knowledge) |

**Fixed rules.**
- The **progress file always travels with the knowledge base**; a session cannot resume without it.
- Prefer formats that survive a harness change: Markdown, CSV, generated HTML are portable everywhere.
