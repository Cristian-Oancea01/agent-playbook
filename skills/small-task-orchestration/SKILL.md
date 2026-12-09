---
name: small-task-orchestration
description: Use for small scripts, narrow fixes, and one- or two-file changes; plan, explore minimally, implement, verify
license: MIT
---

## When to use

Use this skill for:
- small scripts
- one or two file changes
- narrow bug fixes
- straightforward automation tasks
- config edits with a clear path

Do not use this skill when the task needs a full design phase, multiple independent workstreams, or a remediation loop. Use `agent-orchestration` instead.

## Flow

```mermaid
flowchart TD
    U([User Task]) --> P[Plan]
    P --> X[Explore Minimal Context]
    X --> I[Implement]
    I --> V[Verify]
    V --> D([Deliver])
```

## Stages

### 1. Plan
- reuse the `always-plan` plan if one exists; do not plan twice
- otherwise: restate the task, name likely files, name the verification step

### 2. Explore Minimal Context
- read only the files needed to implement safely
- avoid broad exploration
- read before editing; do not change files blindly

### 3. Implement
- make the smallest correct change
- avoid adding abstractions unless required
- prefer existing project patterns over new structure

### 4. Verify
- run the smallest meaningful verification
- prefer targeted tests, lint, build, or command validation
- if the first verification fails, fix the issue before broadening scope

## Rule of thumb

- One path, one implementer, one verification pass.
- No specialist graph unless the task expands during execution.
- If the task grows materially, stop and switch to `agent-orchestration`.
