# Paired Learning

A skill for studying a book, course, or other learning material jointly: you study via skimmable HTML cards generated from a Markdown wiki, while the agent encodes durable knowledge into a new, reusable skill. Two learners, one graph, never merged.

## Problems it solves

- **Summaries that lose the book.** Generic chapter-by-chapter recaps re-bucket material into arbitrary categories and throw away the authors' integrated structure. Paired Learning preserves the source's own index: same parts, same chapters, same order.
- **Study notes that die in chat.** Highlights and summaries scroll away and are never seen again. The wiki is a durable, linkable knowledge base you can open in Obsidian, search, and keep.
- **An agent that half-knows the material.** The model knows software architecture in general, but not your edition's case studies, terms, and structure. Encoding only what training cannot infer makes the agent layer small, accurate, and trustworthy.
- **Reading 400 pages for 20 percent of the value.** A Pareto ladder: the material index first, chapter cards next, deeper work only on demand. The levels are internal vocabulary; user-facing artifacts stay clean.
- **Walls of text nobody skims.** Bold keywords and underlined phrases form a readable skeleton, so a 30-second skim reconstructs a chapter.
- **Hand-built HTML that rots.** Markdown is canonical and HTML is generated; re-rendering after every session keeps links and layout correct with zero manual work.

## Design philosophy

1. **Two learners, one graph.** The human layer (study artifacts) and the agent layer (skill encoding) are separate and never merged; they converge on a shared concept map.
2. **Encode only what the agent cannot infer.** The agent layer records material-specific facts, decisions, and structure, nothing the model already knows.
3. **Preserve the source's own structure.** The book's index carries its authors' integrated knowledge; human deliverables mirror it rather than re-bucket it.
4. **The depth ladder is internal.** material index -> chapter cards -> interiorize-and-apply cards; level names never appear in user-facing artifacts.
5. **Markdown is canonical, HTML is a generated view.** Judgment lives in the wiki; scripts only render; generated HTML is never hand-edited.
6. **Compressed, skimmable, never vague.** Brief means compression, never omission; bold keywords, underlined phrases, jargon defined inline.

## What you get

- A **Markdown knowledge base** (Obsidian-compatible) for the material: `index.md` with a comprehensive overview and one expandable topic row per chapter, `chapters/*.md` study cards, `concepts/*.md` cards for cross-chapter ideas.
- A **generated HTML view** of the same wiki: the material index (titled with the material's name) and standalone cards, linked as they come into existence.
- A **learning path** through the material and a **skill skeleton** the agent builds from the same source.

## Pipeline

```
python3 scripts/render-card.py <card.md> [out.html]   # one card
python3 scripts/build-index.py <wiki_dir> [out_dir]    # all cards + index, index last
```

After each study session: update the Markdown, update the agent reference, re-run `build-index.py`. New topic titles light up as links automatically. Storage follows the user's preference; by default the skill installs via the harness and the knowledge base stays in project files.

## Repository layout

| Path | Purpose |
| --- | --- |
| `SKILL.md` | Orchestrator: principles, workflow, reference index |
| `README.md` | This file |
| `references/human-outlining.md` | Writing convention: structure, markup, voice |
| `references/human-deliverables.md` | Wiki formats, index and card conventions, rendering pipeline |
| `references/learning-path.md` | Units, testable outcomes, sequencing |
| `references/skill-creation.md` | Outline to skeleton, mapped to the Agent Skills standard |
| `references/artifacts.md` | Three layers, formats, storage policy |
| `scripts/render-card.py` | Single-card renderer (Markdown to HTML) |
| `scripts/build-index.py` | Full-view renderer: all cards, then the index last |
| `examples/software-architecture/` | Rendered example: Fundamentals of Software Architecture |

See `examples/software-architecture/` for a live view of every convention described in the references.
