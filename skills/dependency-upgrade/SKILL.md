---
name: dependency-upgrade
description: Use when upgrading libraries, frameworks, runtimes, or tools; read changelogs, upgrade in small steps, verify after each
license: MIT
---

## Before upgrading

- Record current versions and confirm the test suite passes on them.
- Read release notes and migration guides between current and target versions; list breaking changes that affect this project.
- Check peer and transitive dependency constraints.

## Workflow

1. Upgrade one dependency (or one tightly coupled group) at a time.
2. For large jumps, step through major versions instead of skipping.
3. Apply required code changes from the migration guide.
4. Update the lockfile with the project's package manager; do not hand-edit it.
5. Build and run tests; fix failures before the next upgrade.
6. Commit each upgrade separately with the old and new versions in the message.

## Guidelines

- Prefer official codemods or migration tools when available.
- Do not silence new deprecation warnings; fix them or list them as follow-ups.
- Do not bump unrelated dependencies in the same change.
- If an upgrade is blocked, pin the version, document why, and report it.

## Report

- versions changed
- breaking changes handled
- verification run and results
- follow-ups (deprecations, deferred upgrades)
