# Level 3: interiorize-and-apply cards

The third deliverable, generated **on demand** for individual concepts. This level is opt-in: diminishing marginal returns apply, and the user chooses where to stop.

## What it is

One HTML card per concept, designed to move the user from "informed" to "interiorized": from recognizing the concept to being able to apply it.

## Card structure

1. **The concept**: name and the one-sentence core idea to interiorize, in an emphasized line.
2. **Worked example**: one example from the source, faithful to it, chosen to show the concept's trade-off in action.
3. **Apply it**: a short section connecting the concept to the user's own current project or problem (e.g. "your project: which architecture characteristics apply here?"). This is what distinguishes Level 3 from more reading: it bridges to real work and to the session loop.

## Rules

- One card per concept, not per chapter; a chapter's Level 2 card links to its Level 3 cards.
- Max one example per card; exactly one interiorize sentence; exactly one apply-it prompt.
- The apply-it prompt is generated from the user's actual context; if none is known, ask.
- Formatting per [human-outlining.md](human-outlining.md).

## Why this level

With examples interiorized and a grasp of what each concept is, the user reaches ~80% of the source's practical value. Beyond this level, the marginal benefit drops sharply: further depth comes from the session loop (teaching, quizzing, application), not from more summary material.

## Source and generation

- Source: `learning/concepts/<concept>.md` (Markdown).
- Generated view: self-contained HTML card, inline CSS. Edit the Markdown, regenerate.
