---
name: |
  llm-wiki
description: |
  Create and maintain an LLM wiki: a folder of interlinked Markdown pages that an LLM agent builds up over time instead of re-reading raw sources. Use this skill when the user asks to set up, document, update, query, or lint an LLM wiki, or mentions llm-wiki, Karpathy wiki, agent-maintained knowledge base, or "record this in the wiki".
---

# LLM Wiki

An LLM wiki is a persistent knowledge base of interlinked Markdown pages maintained by an agent. Instead of RAG (re-reading raw documents on every query), the agent compiles sources into wiki pages once, and answers come from the wiki. The wiki compounds: every session adds or refines pages.

Typical uses: studying (raw lecture notes and exercises compiled into concept pages), server documentation (services, ports, configs), project documentation (architecture, decisions), personal knowledge bases.

## Workflow

1. **Before implementing anything, run the setup and planning flow** → [references/setup.md](references/setup.md). It has the agent interview the user (purpose, audience, sources, location), propose a tailored structure, and get approval before writing files. Do not skip this step for a new wiki.
2. **For day-to-day work**, follow the conventions and operations below:
   - Structure and layout → [references/structure.md](references/structure.md)
   - Page conventions (frontmatter, wikilinks, logs) → [references/conventions.md](references/conventions.md)
   - Operations: ingest, query, lint, session end → [references/operations.md](references/operations.md)
   - Secrets and sensitive data → [references/secrets.md](references/secrets.md)
## Core rules

1. A wiki is just a folder of Markdown files — no git workflow, no tooling required.
2. The agent owns writing and maintaining pages; the user owns judgment calls and provides sources/instructions.
3. Never edit raw sources; the wiki is the compiled layer on top of them.
4. Every page gets YAML frontmatter with at least a `type:` field; pages cross-link with `[[wikilinks]]`.
5. Keep an `index.md` that catalogs every page, and dated, newest-first logs.
6. Never write plaintext secrets into wiki pages — see [references/secrets.md](references/secrets.md).

## Reference index

| File | Contents | Read when |
|---|---|---|
| [references/setup.md](references/setup.md) | Interview + structure proposal flow; required before implementing a new wiki | Starting a new wiki |
| [references/structure.md](references/structure.md) | Folder anatomy: entry file, wiki pages by concept, raw sources, logs, secrets | Designing or restructuring a wiki |
| [references/conventions.md](references/conventions.md) | Frontmatter, wikilinks, naming, index and log formats | Writing or editing any page |
| [references/operations.md](references/operations.md) | Ingest / query / lint / end-of-session operations | Every working session on a wiki |
| [references/secrets.md](references/secrets.md) | Handling credentials and sensitive data safely | Any wiki that touches passwords, keys, or tokens |
