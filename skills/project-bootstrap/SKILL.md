---
name: project-bootstrap
description: On first contact with any project, check for AGENTS.md and create it if missing. Ensures every project has a single-source reference file so future sessions never need to re-explore the codebase.
license: MIT
compatibility: opencode
---

## Rule

At the start of every session involving a project:

1. Check if `AGENTS.md` exists at the project root.
2. **If it exists** — read it and use it as the primary source for structure, conventions, and file locations. Only explore beyond it when the task needs detail it lacks, or when it looks stale.
3. **If it does not exist** — explore the project, then create `AGENTS.md` before other work. Commit it with message `docs: add AGENTS.md project reference` (push if the project's policy requires it).

## What AGENTS.md should contain

Include the sections that apply to the project:

- Project overview (one or two lines)
- Directory structure (annotated tree)
- Key entry points, modules, screens, or pages with file paths and purpose
- Key entities, IDs, or config keys and where they live
- Integrations and external services, and how they are used
- Build, test, and run commands
- Conventions: naming, placeholders, secrets policy, known limitations

## Format rules

- Use tables for entities and file listings — scannable at a glance.
- Mark placeholder/template values clearly (e.g. `# replace`).
- Document known limitations inline.
- Never store secrets in `AGENTS.md`.
- Keep it current: update `AGENTS.md` in the same commit as any structural change.

## Why

Re-exploring a codebase on every session wastes tokens and time. A well-maintained `AGENTS.md` reduces session startup from many tool calls to a single file read.
