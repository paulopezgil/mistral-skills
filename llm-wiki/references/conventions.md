# Conventions

## Frontmatter

Every page under `wiki/` starts with YAML frontmatter containing at least:

```yaml
---
type: overview | index | concept | service | config | log | decision | ...
---
```

`type` is the only strictly required field (Open Knowledge Format style); add domain fields (e.g. `port:`, `status:`) when useful.

## Linking

Cross-link pages with wikilinks: `[[wiki/config/network.md]]`. Every page should link back to `[[wiki/index.md]]` and to its sibling/parent pages so the graph stays navigable.

## Index

`wiki/index.md` must always list every page in the wiki, grouped by topic. Update it whenever a page is added, renamed, or removed.

## Logs

- One `## YYYY-MM-DD` heading per day, newest first.
- `sessions.md`: user request, actions taken, pages changed.
- `references.md`: anything the user handed to the agent (repo, doc, URL, snippet) with date and context.
- `decisions.md`: every meaningful decision and its reasoning.

## Naming

Lowercase-hyphenated file names (`music-streaming.md`, `tailnet.md`). One subject per page; split a page when it covers clearly separate subjects.
