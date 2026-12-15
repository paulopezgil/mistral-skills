# Paired Learning

A skill for studying a book, course, or other learning material jointly: you study via skimmable HTML cards generated from a Markdown wiki, while the agent encodes durable knowledge into a new, reusable skill. Two learners, one graph, never merged.

## What you get

- A **Markdown knowledge base** (Obsidian-compatible) for the material: `index.md` with a comprehensive overview and one expandable topic row per chapter, `chapters/*.md` study cards, `concepts/*.md` cards for cross-chapter ideas.
- A **generated HTML view** of the same wiki: the material index (titled with the material's name) and standalone cards, linked as they come into existence.
- A **learning path** through the material and a **skill skeleton** the agent builds from the same source.

## Design decisions

- The source's own structure is preserved (parts, chapters, order); topics are never re-bucketed.
- Depth follows a Pareto ladder, and its levels are internal vocabulary: they never appear in user-facing HTML.
- Markdown is canonical, HTML is a generated view: judgment lives in the wiki, rendering lives in the scripts.
- Writing is compressed, never vague: **bold keywords**, <u>underlined phrases</u>, jargon defined inline, so a skim reconstructs the meaning.
- Storage follows the user's preference; by default the skill installs via the harness and the knowledge base stays in project files.

## Pipeline

```
python3 scripts/render-card.py <card.md> [out.html]   # one card
python3 scripts/build-index.py <wiki_dir> [out_dir]    # all cards + index, index last
```

After each study session: update the Markdown, update the agent reference, re-run `build-index.py`. New topic titles light up as links automatically.

## Repository layout

```
SKILL.md                            orchestrator: principles, workflow, reference index
README.md                           this file
references/human-outlining.md       writing convention (structure, markup, voice)
references/human-deliverables.md    wiki formats, index and card conventions, pipeline
references/learning-path.md         units, testable outcomes, sequencing
references/skill-creation.md        outline -> skeleton, mapped to the Agent Skills standard
references/artifacts.md             three layers, formats, storage policy
scripts/render-card.py              single-card renderer
scripts/build-index.py              full-view renderer (cards first, index last)
examples/software-architecture/     rendered example: Fundamentals of Software Architecture
```

See `examples/software-architecture/` for a live view of every convention described in the references.
