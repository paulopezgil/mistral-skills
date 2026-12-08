---
name: |
  skill-creator-pro
description: |
  Modern skill creator following Anthropic's progressive disclosure standard. Use this skill when the user asks to create, update, delete, restructure, or review a Skill, or mentions skill authoring, SKILL.md format, progressive disclosure, or skill structure.
---

# Skill Creator Pro

Create and maintain Skills following Anthropic's progressive disclosure standard: a minimal SKILL.md that tells what the Skill does and routes to bundled reference files loaded only when needed.

## Core rules

1. A Skill is a folder with a required `SKILL.md` and optional `references/`, `scripts/`, `examples/`, and `assets/` subdirectories.
2. `SKILL.md` has three jobs only: (a) YAML frontmatter for discovery, (b) a short overview of what the Skill does and the core workflow, (c) a table of contents pointing to each bundled file, saying what it contains and when to read it.
3. Never inline detailed instructions in `SKILL.md`. Move everything else to reference files and link them by relative path.
4. Keep the `SKILL.md` body under 500 lines (ideally under 100). Assume the model is smart; only write what it could not figure out alone.

## Workflow

1. **Before writing**, read the target skill's existing files if any, and read the reference below that matches the task:
   - Structure and folder anatomy → [references/structure.md](references/structure.md)
   - SKILL.md format, frontmatter, naming, descriptions → [references/format.md](references/format.md)
   - How to split content, progressive disclosure patterns → [references/authoring.md](references/authoring.md)
   - Create / update / delete / testing procedures → [references/workflows.md](references/workflows.md)
2. Draft or edit the skill using those references.
3. Validate: frontmatter present and correct, description specific and third-person, every linked file exists, no orphaned files, body within size limits.
4. Report changes to the user as a creation, update, or deletion proposal; keep the final answer brief and do not paste full file contents unless asked.

## Reference index

| File | Contents | Read when |
|---|---|---|
| [references/structure.md](references/structure.md) | Skill folder anatomy, when to use references/, scripts/, examples/, assets/ | Any skill creation or restructuring |
| [references/format.md](references/format.md) | SKILL.md frontmatter rules, naming conventions, description writing | Writing or fixing frontmatter, names, or descriptions |
| [references/authoring.md](references/authoring.md) | Progressive disclosure patterns, degrees of freedom, conciseness guidance | Deciding what goes in SKILL.md vs reference files |
| [references/workflows.md](references/workflows.md) | Step-by-step create, update, delete, and testing checklists | Performing a concrete skill change |
