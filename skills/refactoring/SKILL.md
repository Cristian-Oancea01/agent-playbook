---
name: refactoring
description: Use when restructuring code without changing behavior; small reversible steps, tests green after every step
license: MIT
---

## Rule

A refactor changes structure, not behavior. If behavior must change, do it in a separate step or commit.

## Before starting

- Confirm tests cover the code being changed. If not, add characterization tests that pin current behavior first.
- Define the target shape and why it is better (duplication removed, clearer boundaries, easier to test).

## Workflow

1. Make one small, mechanical step (rename, extract, move, inline).
2. Run the relevant tests.
3. Commit or checkpoint when green.
4. Repeat. If tests go red, undo the last step instead of debugging forward.

## Guidelines

- Prefer tool-assisted renames and moves over manual text edits.
- Update all references, including docs, config, and string-based lookups.
- Keep public APIs stable unless the task says otherwise; deprecate before removing.
- Stop when the stated goal is reached; do not keep polishing.

## Avoid

- mixing refactors with feature or bug-fix changes
- large rewrites without intermediate green states
- introducing abstractions with only one user
