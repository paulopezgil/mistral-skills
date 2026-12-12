# Operations

The recurring loops that keep a wiki healthy. Run these during working sessions.

## Ingest

When new material arrives (user drops a source, or asks the agent to fetch/use one):

1. Record the source in `logs/references.md` (what, where from, date).
2. Read it, then weave it into the wiki: update existing pages, create new pages, add wikilinks both ways. One source often touches several pages.
3. Update `wiki/index.md` if pages were added/renamed.
4. Append a dated entry to `logs/sessions.md`.

Never edit `raw/`; the wiki is the compiled layer.

## Query

When the user asks a question answerable from the wiki:

1. Start from `wiki/index.md`, follow wikilinks to the relevant pages.
2. Answer from the wiki. If the answer reveals a gap or a new insight worth keeping, file it as a new or updated page.

## Lint

Periodically (or after big changes) run a health pass:

- Contradictions: same fact (port, version, path) with different values in two pages.
- Stale claims: entries that no longer hold; mark or fix them, and note it in the log.
- Orphan pages: no inbound wikinks and missing from `index.md`.
- Log hygiene: entries dated, newest first.

## End of session

Before finishing a session that changed the wiki, verify `index.md` is complete and all logs are updated.
