---
name: context-efficiency
description: Use in any working session to keep prompts, context, sessions, and agent handoffs lean without losing correctness
license: MIT
---

## Goal

Spend context on what changes the outcome. Drop everything else.

## Prompts

- Before acting, reduce the task to: goal, constraints, target files, verification step
- Use concrete file paths, symbols, commands, and error strings instead of descriptions
- Drop repeated background once the task is clear
- Ask at most one short clarifying question, and only when a missing decision blocks correct work

## Reading and tools

- Search narrowly before reading; read only what the current step needs
- Do not reread unchanged files; reuse what you already learned
- Quote small excerpts of logs or files, not whole outputs
- Summarize conclusions instead of replaying reasoning

## Sessions

- Continue the session when follow-up work is related and prior context still helps
- Start fresh when the topic changes or old context has become noise
- When compacting, prune tool output first and keep a short summary of facts, decisions, and next steps

## Sub-agents and handoffs

- Spawn extra agents only for truly parallel or specialized work
- Prefer one direct edit-and-verify loop for small and medium tasks
- Pass only the minimum context a sub-agent needs, and name the exact deliverable
- Use plain language by default. Use a small structured handoff only for complex, multi-constraint work:

```json
{
  "task": "short statement",
  "constraints": ["..."],
  "targets": ["file or area"],
  "deliverable": "expected output",
  "verification": "how success is checked"
}
```

## Output

- Concise by default; expand only when correctness or the user requires it

## Rule of thumb

- Keep context warm when it helps, reset when it costs more than it saves, branch only when the branch earns its cost.
