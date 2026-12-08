# Authoring: progressive disclosure and conciseness

## Three loading levels

1. **Frontmatter** (always loaded): name + description only. Written for discovery.
2. **SKILL.md body** (loaded when the skill triggers): overview, core workflow, routing.
3. **Bundled files** (loaded only when needed): references, examples. Scripts are executed, not loaded.

Design each level so the model can stop loading as soon as it has what it needs.

## SKILL.md body: table-of-contents pattern

Treat SKILL.md like an onboarding guide's TOC. For each bundled file state: what it contains, when to read it, and what to do with it.

```
## References

**Form filling**: read [FORMS.md](FORMS.md) when the user asks to fill or extract PDF forms; follow its decision tree.
**Advanced API**: read [reference.md](reference.md) only if quick-start operations are insufficient.
```

## Splitting patterns

- **High-level guide + references**: lean SKILL.md quick start; details in reference files by topic.
- **Domain split**: one reference per domain; SKILL.md routes by domain so irrelevant context is never loaded.
- **Conditional decision tree**: SKILL.md gives a condition ("if the PDF has fillable fields..."), the reference file gives the branch-by-branch instructions.

## Conciseness

- Assume the model already knows common knowledge; only encode what it cannot infer (project conventions, tool quirks, exact commands, preferences).
- Every paragraph must justify its token cost. Delete explanations of things the model knows.
- Prefer imperative bullets over prose.

## Degrees of freedom

Match specificity to fragility:

- **High freedom** (text guidance): many valid approaches, context-dependent. Give goals and heuristics.
- **Medium freedom** (pseudocode/templates): a preferred pattern exists; allow customization.
- **Low freedom** (exact scripts/commands): fragile operations, consistency critical. Give exact commands and forbid modification.

## Testing

- Test with realistic requests, not just happy paths; include edge cases and near-miss requests that should NOT trigger the skill.
- Verify: description triggers correctly, SKILL.md loads only when relevant, each reference is found and sufficient when its condition occurs, and no file is loaded needlessly.
