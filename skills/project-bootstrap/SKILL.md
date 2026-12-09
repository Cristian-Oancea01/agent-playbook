---
name: project-bootstrap
description: Use at the start of project work; read the project's AGENTS.md first, and create one when making changes to a project that lacks it
license: MIT
---

## Rule

At the start of work in a project:

1. Check for `AGENTS.md` at the project root.
2. **If it exists** — read it and use it as the primary source for structure, conventions, and file locations. Explore beyond it only when the task needs detail it lacks, or when it looks stale; then update it.
3. **If it does not exist:**
   - For questions or one-off reads, do not create it; answer directly.
   - Before making changes, explore the project and create `AGENTS.md`. Commit it as `docs: add AGENTS.md project reference`.

## What AGENTS.md should contain

Include the sections that apply:

- Project overview (one or two lines)
- Directory structure (annotated tree)
- Key entry points, modules, screens, or pages with paths and purpose
- Key entities, IDs, or config keys and where they live
- Integrations and external services, and how they are used
- Build, test, and run commands
- Conventions: naming, placeholders, secrets policy, known limitations

## Format rules

- Use tables for entities and file listings.
- Mark placeholder values clearly (e.g. `# replace`).
- Document known limitations inline.
- Never store secrets in `AGENTS.md`; keep private values in an untracked local file.
- Update `AGENTS.md` in the same commit as any structural change.

## Why

A maintained `AGENTS.md` turns session startup from many exploratory tool calls into one file read.
