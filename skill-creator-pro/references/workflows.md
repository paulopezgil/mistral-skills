# Workflows: create, update, delete, test

## Create

1. Choose a slug name (see [format.md](format.md)). Create `skills/<slug>/`.
2. Write `SKILL.md`: frontmatter (name, description with triggers), short overview, core workflow, reference index.
3. Add `references/`, `scripts/`, `examples/`, `assets/` files only as needed (see [structure.md](structure.md)); every file must be listed in SKILL.md.
4. Validate (checklist below).
5. Present to the user as a creation proposal; summarize structure briefly, do not paste full contents unless asked.

## Update

1. Read ALL existing files of the skill first; preserve useful guidance and user edits.
2. Make targeted edits rather than full rewrites.
3. Keep the progressive disclosure structure: if a section grows, move it to a reference file and link it.
4. Re-validate and present as an update proposal.

## Delete

1. Remove the entire skill directory, not just SKILL.md.
2. Confirm intent if other skills or knowledge reference it.
3. Present as a deletion proposal.

## Validation checklist

- [ ] Frontmatter present; `name` valid (lowercase, hyphens, ≤64 chars, no reserved words); `description` non-empty, ≤1024 chars, third person, includes what + when + triggers.
- [ ] Body < 500 lines; no detailed instructions inlined that belong in references.
- [ ] Every bundled file linked from SKILL.md with a "when to read" note; every link resolves to an existing file.
- [ ] No orphaned files; no dead links.
- [ ] Scripts, if present, are runnable and referenced with exact invocation.
- [ ] Tested against realistic and near-miss requests.
