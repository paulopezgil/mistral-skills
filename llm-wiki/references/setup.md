# Setup and planning

Required flow **before implementing a new wiki**. The goal: understand what the wiki is for, then propose a structure the user approves. Never scaffold a wiki from a template without this step.

## Step 1 — Clarify purpose and usage

Ask the user (one batch of questions, adapt to what is already known):

1. What is this wiki for? (e.g. studying a degree, documenting a home server, tracking a coding project)
2. Who reads it — only agents, only you, both?
3. What raw material will feed it? (lecture notes, exercises, configs, command output, repos, docs — where do they come from?)
4. Where should it live? (standalone folder, inside a project like `.vibe/wiki`?)
5. Anything sensitive involved (passwords, keys, personal data)?

If the user seems unsure what an LLM wiki is, briefly explain: raw sources in, interlinked compiled pages out, maintained by the agent across sessions, answers come from the wiki instead of re-reading sources.

## Step 2 — Propose a structure

Based on the answers, propose a concrete layout and explain each choice. Always include:

- An entry file at the root (`AGENTS.md` or `llms.txt`) stating what the wiki is, its rules, and how agents should work in it.
- A `wiki/` folder organized **by concept folders** (e.g. `config/`, `services/`, `courses/`), one page per subject inside. Avoid loose files at the wiki root except `index.md` and the single overview page.
- `raw/` (or per-domain source folders) only if the user actually supplies source material; if everything enters through agent sessions, replace it with a references log.
- `logs/` with dated, newest-first entries — at minimum a sessions/changes log; add references (user-provided material) and decisions logs if relevant.
- A secrets policy from day one (see [secrets.md](secrets.md)).

## Step 3 — Confirm, then implement

Show the proposed tree, get the user's approval (adjust as needed), then create it: folders, entry file, `index.md`, empty logs, and a `.gitignore` covering `secrets/`. Only then is the wiki ready for ingest sessions.
