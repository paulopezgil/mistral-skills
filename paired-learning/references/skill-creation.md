# Skill creation: from source outline to skill skeleton

Convert the human-facing outline into an agent-focused skill structure, then map it explicitly to the Agent Skills standard.

## Starting point: the agent already knows a lot

The agent has broad context from training. The skill must encode only what the agent **cannot infer**:

- The source's specific concepts, terminology, and definitions.
- Its particular mappings, taxonomies, and trade-off framing.
- Its concrete rules, checklists, and decision procedures.
- Anything the source says that contradicts or refines common knowledge.

Never restate general knowledge the model already has; that wastes the context window, the agent's scarcest resource.

## Procedure

1. Start from the approved outline. Identify the **distinct concept domains** in it.
2. **Group by concept, not by source order.** Several source units covering one concept merge into one reference file; a single source unit spanning several concepts splits across files.
3. Mark units that are **curriculum-only** (soft skills, career content, biographies): they stay in the human layer.
4. Draft the skeleton as a table: one row per proposed reference file, with a one-line scope and which source units feed it.
5. Propose the frontmatter: skill name (lowercase, hyphenated, action-oriented) and a description stating **what** the skill does and **when** to use it, with trigger words.
6. Validate: every outlined unit maps to a file or is explicitly curriculum-only; no file without source content; SKILL.md stays an index.

## Mapping to the Agent Skills standard (Anthropic)

The conceptual process above maps one-to-one onto the open Agent Skills standard. A skill is a **folder** containing:

| Standard element | What it is | What it holds in this process |
|---|---|---|
| `SKILL.md` (required) | The main entry point: YAML frontmatter (`name`, `description`) plus a minimal body | The router: overview, core workflow, and a reference index. Frontmatter is the discovery level (name + description only); the body is the activation level |
| `references/` (optional) | Detailed documentation loaded on demand | One file per concept domain from step 2: compressed, imperative, principles only. This is the execution level, the distillation target of every session |
| `scripts/` (optional) | Executable code, run not loaded | Any generator (e.g. HTML card builders); robust and parameterized |
| `examples/` (optional) | Worked samples the model imitates | Example cards or outputs for calibration |
| `assets/` (optional) | Templates, icons, files consumed by output | Output templates |

The standard's **progressive disclosure** has three loading levels, and this process mirrors them:

1. **Discovery** (always loaded): frontmatter name + description. This is why the description must state what and when, with trigger words: routing depends entirely on it.
2. **Activation** (loaded when triggered): the SKILL.md body: overview and routing only, no inlined detail.
3. **Execution** (loaded only when needed): the reference files, one concept domain each, so irrelevant context is never loaded.

Frontmatter rules: `name` is lowercase, hyphenated, max 64 characters, no reserved words; `description` is third person, max 1024 characters, and states both what the skill does and when to use it.
