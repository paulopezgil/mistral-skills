# Proposing a skill skeleton

Convert the human-facing outline into an agent-focused skill structure, following the Agent Skills standard (progressive disclosure: frontmatter for discovery, a minimal SKILL.md router, concept-scoped reference files).

## Starting point: the agent already knows a lot

The agent has broad context from training. The skill must encode only what the agent **cannot infer**:

- The source's specific concepts, terminology, and definitions.
- Its particular mappings, taxonomies, and trade-off framing.
- Its concrete rules, checklists, and decision procedures.
- Anything the source says that contradicts or refines common knowledge.

Never restate general knowledge the model already has; that wastes the context window, the agent's scarcest resource.

## Procedure

1. Start from the approved outline. Identify the **distinct concept domains** in it.
2. **Group by concept, not by source order.** Several source units covering one concept merge into one reference file; a single source unit spanning several concepts splits across files. The outline guarantees coverage; the skill's structure follows the knowledge graph.
3. Mark units that are **curriculum-only** (soft skills, career content, biographies): they stay in the human layer and are not distilled into the skill.
4. Draft the skeleton as a table: one row per proposed reference file, with a one-line scope and which source units feed it.
5. Propose the frontmatter: skill name (lowercase, hyphenated, action-oriented) and a description stating **what** the skill does and **when** to use it, with trigger words.
6. Validate: every outlined unit maps to a file or is explicitly curriculum-only; no file without source content; SKILL.md stays an index with no inlined detail.

## Output

A proposal for the user to approve or edit, listing: proposed skill folder, reference files with scopes, frontmatter draft, and the source-unit-to-file mapping.
