# Structure

Flexible anatomy of an LLM wiki. Adapt folder names to the domain; keep the pattern.

```
<wiki-root>/
├── AGENTS.md or llms.txt   # entry point: what this wiki is, rules for agents working in it
├── .gitignore              # excludes secrets/ and other sensitive files
├── raw/                    # immutable source material (only if the user supplies sources)
├── wiki/                   # the compiled layer — the only part agents edit
│   ├── index.md            # catalog of every page, grouped by topic
│   ├── overview.md         # the one standalone page at the root: purpose and orientation
│   ├── <concept>/          # one folder per concept, one page per subject
│   │   └── ...
│   └── logs/
│       ├── sessions.md     # what each agent session did (request -> actions -> pages changed)
│       ├── references.md   # user-provided material: repos, docs, URLs, snippets
│       └── decisions.md    # decisions taken and why
└── secrets/                # gitignored — actual secrets or pointers to them
```

Rules of thumb:

- Group by concept, not by file type: `config/network.md` + `config/firewall.md` beat loose `network.md`/`firewall.md`.
- If everything enters through agent sessions (no human-dropped sources), omit `raw/` and rely on `logs/references.md` to record where each input came from.
- Keep the entry file short; it is read on every session.
- A wiki is a plain folder — if the user wants version control, that is their own git setup around it, not part of the wiki pattern.
