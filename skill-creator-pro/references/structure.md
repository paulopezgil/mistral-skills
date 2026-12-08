# Skill folder anatomy

A Skill is a directory containing:

- `SKILL.md` (required): main entry point. YAML frontmatter + minimal overview + table of contents of bundled files.
- `references/` (optional): detailed documentation loaded on demand. Use for guides, API details, domain knowledge, decision trees.
- `scripts/` (optional): executable code (Python, Bash, etc.). Scripts are *run*, not loaded into context; keep them robust and parameterized.
- `examples/` (optional): worked sample outputs or complete skill excerpts the model can imitate.
- `assets/` (optional): templates, fonts, icons, or other files used in the Skill's output.

## Choosing where content goes

| Content type | Location |
|---|---|
| What the skill does, core workflow, routing | `SKILL.md` |
| Detailed how-to for a subtask | `references/<topic>.md` |
| Fragile, exact, repeatable operations | `scripts/<task>.<ext>` |
| "What good looks like" samples | `examples/` |
| Files consumed by output (templates, icons) | `assets/` |

## When to split

- SKILL.md body approaching ~400 lines, or any section exceeding a few dozen lines.
- A section is relevant only in some invocations (conditional content).
- Multiple distinct domains inside one skill: split by domain (`references/finance.md`, `references/sales.md`, ...) and route from SKILL.md.

## Rules

- Every bundled file must be linked from SKILL.md with a one-line description of its content and when to read it. Unlisted files are effectively invisible.
- Never orphan a file; never link a file that does not exist.
- Reference files are normal Markdown; they may link to each other, but SKILL.md must remain the single entry point.
- Prefer flat names under `references/` for small skills; use subdirectories only for many files or domain grouping.
