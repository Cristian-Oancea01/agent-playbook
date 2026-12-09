---
name: git-workflow
description: Use when committing, branching, or opening pull requests; clear commits, focused diffs, and no secrets or private data in history
license: MIT
---

## Commits

- One logical change per commit; do not mix unrelated changes.
- Use Conventional Commits: `type(scope): summary` (`feat`, `fix`, `docs`, `refactor`, `test`, `chore`).
- Summary in imperative mood, under ~72 characters; add a body when the why is not obvious.
- Commit only files you intended to change; review `git status` and the staged diff first.
- Follow the project's or user's policy on whether to push after committing.

## Branches and pull requests

- Use a short, descriptive branch name, e.g. `fix/login-timeout`.
- PR description: what changed, why, how it was verified, and any risks or follow-ups.
- Keep PRs small enough to review in one sitting.

## Sensitive data

Before every commit, scan the changes for:
- credentials, tokens, keys, and passwords
- internal hostnames, IPs, and personal paths
- real names of people, devices, or locations that are private to the user

Keep real values in an untracked local file (e.g. `AGENTS.local.md`, `.env`) and commit placeholders instead. If a secret was committed, tell the user immediately: it must be rotated, and history may need rewriting.

## Safety

- Never force-push shared branches, rewrite published history, or delete branches without explicit approval.
- Do not bypass hooks (`--no-verify`) unless the user asks.
