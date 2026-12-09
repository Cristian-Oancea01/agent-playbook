---
name: orchestration-router
description: Use before any orchestration skill; picks none, small, medium, or enterprise orchestration for the task
license: MIT
---

## Rule

Use this skill before loading any orchestration skill.

Its job is to classify the task into exactly one of these modes:
- `none`
- `small-task-orchestration`
- `agent-orchestration`
- `enterprise-agent-orchestration`

## Decision rubric

Choose `none` when:
- the task is informational only
- the task is trivial and can be completed as a single obvious action
- orchestration would add more overhead than value

Choose `small-task-orchestration` when:
- the task is implementation work but narrow in scope
- likely touches one or two files
- the path is clear after brief context reading
- one verification step is enough

Choose `agent-orchestration` when:
- the task has multiple dependent stages
- design decisions need to be separated from implementation
- tests and review should run as distinct phases
- the task may branch into parallel or partially independent work
- failures likely require a structured remediation loop

Choose `enterprise-agent-orchestration` when:
- the task is enterprise-scale or program-like
- explicit specialist role boundaries are important
- auditability and state ownership matter
- the workflow benefits from strict staged outputs and formal remediation
- you want the most deterministic orchestration mode, even with extra overhead

## Output format

State the decision in one line, e.g. `Orchestration: none — single-file config tweak`.

Use this JSON form only when the decision feeds another agent or a structured handoff:

```json
{
  "mode": "none | small-task-orchestration | agent-orchestration | enterprise-agent-orchestration",
  "reason": "short justification"
}
```

## Follow-through

- If `mode` is `none`, proceed directly; the `always-plan` plan is enough.
- Otherwise load the selected skill and follow it.
- Do not load multiple orchestration skills for the same task. Downgrade or upgrade only if the task changes materially.
