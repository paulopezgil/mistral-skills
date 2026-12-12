# Secrets and sensitive data

Golden rule: **never write plaintext secrets into wiki pages.** The wiki is read by agents on every session; anything in it can leak into answers, logs, or commits.

## Do

- Record only *pointers* in pages: "DB password in `/etc/app/.env` as `DB_PASS`" or "see `secrets/docker.md`".
- Keep actual secrets in a `secrets/` folder at the wiki root, excluded via `.gitignore`.
- Prefer the OS/environment for secrets (env vars, `.env` files outside the wiki, a secrets manager like `pass`, Vault, or a cloud secrets service).
- If a secret was ever committed by mistake: rotate it first, then purge it from git history (`git filter-repo` or BFG), and log the incident in `logs/sessions.md`.

## Don't

- Don't put passwords, API keys, or tokens in page bodies, frontmatter, log entries, or commit messages.
- Don't commit `secrets/` — verify `.gitignore` covers it before the first commit.
