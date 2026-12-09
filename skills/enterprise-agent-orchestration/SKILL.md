---
name: enterprise-agent-orchestration
description: Use only for enterprise-scale work needing strict specialist roles, owned shared state, auditability, and formal remediation cycles
license: MIT
---

## When to use

- enterprise-grade or program-like work with many dependencies
- explicit role boundaries and auditability matter
- deterministic stage ownership is worth the extra overhead

For everyday large tasks use `agent-orchestration`. Use `orchestration-router` first if unsure.

## Model

A dynamic DAG. The orchestrator decomposes the task into subtasks, assigns each to one specialist role, and re-evaluates the DAG after every result. Failed or surprising results mutate the DAG before continuing. The orchestrator delegates; it does not code, test, or design.

DAG rules:
1. Decompose into atomic subtasks, each with a `task_id`, owning role, and `depends_on`.
2. Record the DAG in shared state before invoking any role.
3. After each result, unblock ready nodes; parallelize only independent ones.

## Shared state

Roles communicate only through shared state and never call each other. Each role writes only the key it owns.

```json
{
  "task_original": "string",
  "dag": [{ "task_id": "", "role": "", "status": "pending|in_progress|completed|failed|skipped", "depends_on": [], "error": null }],
  "requirements": [{ "id": "REQ-1", "description": "", "acceptance_criteria": [], "priority": "high|medium|low" }],
  "codebase_context": { "language": "", "framework": "", "relevant_files": [], "conventions": {} },
  "design": { "notes": "", "file_operations": [{ "op": "create|modify", "path": "", "reason": "" }] },
  "implementation": { "files_changed": [{ "path": "", "summary": "" }] },
  "test_results": { "passed": [], "failed": [], "coverage": "" },
  "review_findings": [{ "severity": "blocker|major|minor|nit", "file": "", "line": 0, "description": "", "suggested_fix": "" }],
  "critic_report": { "verdict": "pass|fail|conditional_pass", "issues": [], "unresolved_requirements": [] },
  "final_output": ""
}
```

## Roles

| Role | Depends on | Owns | Done when |
|---|---|---|---|
| Orchestrator | user task | `dag`, `final_output` | critic passes or escalation |
| Requirements Analyst | — | `requirements` | every user intent has a requirement with acceptance criteria |
| Codebase Explorer | requirements | `codebase_context` | relevant files, language, framework, and conventions resolved; changes nothing |
| Architect | requirements, context | `design` | every requirement maps to file operations; writes no code |
| Implementer | design | `implementation` | all file operations done, builds, nothing outside the design touched |
| Test Engineer | implementation | `test_results` | every acceptance criterion has a passing test; does not edit production code |
| Reviewer | implementation | `review_findings` | approves only with zero blockers and majors; fixes nothing |
| Critic | tests + review | `critic_report` | passes only with zero critical/high issues and all requirements resolved |

Coverage target: use the project's existing threshold; if none exists, agree one with the user.

## Critic checklist

- [ ] Every requirement traces through design, implementation, test, and review
- [ ] Every designed file operation was executed, and nothing outside it
- [ ] Every acceptance criterion has a passing test
- [ ] No blocker or major review finding is unaddressed
- [ ] Implementation follows discovered conventions
- [ ] No role wrote to a state key it does not own

## Flow

```text
Orchestrator -> Requirements -> Explorer -> Architect -> Implementer
  -> Test Engineer + Reviewer -> Critic
  -> pass: Orchestrator delivers
  -> fail: Orchestrator adds remediation nodes -> affected roles -> Critic (max 3 cycles)
```

## Remediation

1. Group critic issues by originating role.
2. Add remediation nodes for those roles only; rerun only affected downstream stages.
3. Re-run the critic.
4. After 3 failed cycles, escalate to the user with what was tried, what is blocked, and the smallest decision needed.

## Delivery

Report what changed, how it was verified, and remaining risks. Capture durable lessons via `skill-authoring`.
