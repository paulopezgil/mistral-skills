# Storage policy

## Decision order

1. **User preference wins.** Ask where artifacts should live and respect any explicit choice. Note:
   - Different locations may be specified separately for the **skill** and the **knowledge base** (learning materials), e.g. skill in GitHub, learning materials in Google Drive or a local folder.
   - Some users prefer **only creating the skill as files** without ever installing it into their harness; if so, create and store the skill folder only.
2. **Default (no user guidance)**: save each artifact in the most obvious place for that specific situation:
   - The **skill** goes through the harness's default skill mechanism (Vibe: workspace skill via Context > Skills; Claude Code: local skills folder; claude.ai: uploaded skill).
   - The **knowledge base** (learning materials) goes to project files or local storage, whichever is the most natural for the session: an existing project repo/folder the user already works in, or a dedicated local folder.

## Storage options

| Option | Best for | Notes |
|---|---|---|
| Git repository | Canonical, versioned, portable storage; sharing | Best default for the skill folder and sources |
| Google Drive | User-managed learning materials | Via connector; good for canvases/exports |
| Local filesystem | CLI/desktop harnesses | Fastest loop; pairs with local skill folders |
| Harness-native | Activation and drafts | Workspace skill, canvas, Knowledge |

## Fixed rules

- Installing the skill into the harness is a **default, not an obligation**; a user may keep the skill as files only.
- The **progress file always travels with the knowledge base**; a session cannot resume without it.
- Prefer formats that survive a harness change: Markdown, CSV, and the generated HTML study pack are portable everywhere.
