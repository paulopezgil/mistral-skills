# Mistral Skills

Personal skills for [Mistral Vibe](https://chat.mistral.ai), following the open [Agent Skills](https://agentskills.io) standard: each skill is a folder with a `SKILL.md` entry point plus optional `references/`, `scripts/`, `examples/`, and `assets/` subdirectories, loaded through progressive disclosure.

## Skills

| Skill | Description |
|---|---|
| [skill-creator-pro](skill-creator-pro/) | Modern skill creator following Anthropic's progressive disclosure standard. For creating, updating, deleting, restructuring, or reviewing Skills. |
| [llm-wiki](llm-wiki/) | Create and maintain an LLM wiki: a folder of interlinked Markdown pages an agent compiles from raw sources and keeps current via ingest/query/lint. |

## Usage

Copy a skill folder into your own environment (or ask Vibe to create a new skill and paste the `SKILL.md` contents), then enable it from **Context > Skills** in Vibe.
