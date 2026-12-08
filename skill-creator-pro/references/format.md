# SKILL.md format, naming, and descriptions

## Frontmatter (required)

```markdown
---
name: my-skill
description: Does X for Y. Use when the user asks to Z or mentions W.
---

# My Skill
...
```

Rules for `name`:
- Lowercase letters, numbers, hyphens only; max 64 characters.
- Never include XML tags or reserved words (`anthropic`, `claude`).
- Prefer gerund form (`processing-pdfs`) or action-oriented noun phrases (`pdf-processing`). Avoid vague names (`helper`, `utils`, `tools`).

Rules for `description`:
- Non-empty, max 1024 characters, no XML tags.
- Always third person ("Processes Excel files...", not "I can help you...").
- Must state both WHAT the skill does and WHEN to use it, including concrete trigger words and phrases the user would plausibly say.
- This is the only text visible before the skill is selected; routing depends entirely on it.

Good:
```
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

Bad (too vague to route):
```
description: Helps with documents
```

## Body structure

1. `# Title` and a 1-3 sentence overview of the skill's purpose.
2. Core workflow or quick start (the 20% used 80% of the time).
3. A reference index: each bundled file, what it contains, and when to read it.

## Platform notes (Vibe)

- User-created skills live in `skills/<slug>/SKILL.md` with valid frontmatter; first-party skills are read-only.
- Do not add `visibility` or `defaultEnabled` frontmatter to user-created skills.
- Skill changes are surfaced to the user as proposals for validation before activation.
