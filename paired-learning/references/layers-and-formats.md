# Layers and formats

## Three artifacts per unit

1. **Agent layer** (target skill's `references/*.md`): compressed, imperative, assumes common knowledge. Written to the Agent Skills standard; validate frontmatter, links, and size before saving.
2. **Human layer** (learning materials): narrative, motivation, worked examples, exercises, flashcards. Written for first understanding and retention; never compressed to agent style.
3. **Shared core**: a concept map (nodes = concepts, edges = relationships, each trade-off annotated) and a glossary. Deliberately dual-use: the piece the human revisits later and the piece that most improves the agent's routing.

Never merge layers 1 and 2. Converge only at the shared core.

## Canonical source formats

- Curriculum, notes, progress: **Markdown**.
- Flashcards: **CSV** with columns `front,back,unit`. Diffable, agent-editable, and importable into Anki or any spaced-repetition tool.
- Concept map: **Markdown** outline of nodes/edges (render to SVG when shown).

## HTML study pack

Generate a single self-contained **HTML** file from the Markdown/CSV sources: flashcards with flip interaction, progress checkboxes, the concept map embedded. It is a *view*:
- Regenerate it from source after each session; never hand-edit it.
- It goes wherever the user wants their study material; the Markdown/CSV source stays in canonical storage.
