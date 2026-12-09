# AGENTS.md Ã¢â‚¬â€ Project Reference for AI Agents

Read this file first before exploring any other file in this repo.
It documents the repository structure, skill inventory, and maintenance rules.
Update this file whenever the repo structure or skill set changes.

---

## Project Overview

`agent-playbook` is a repository of reusable, tool-agnostic AI agent skills.
Each skill lives in `skills/<name>/SKILL.md` and is designed to be loaded into sessions as focused guidance.

---

## Directory Structure

```
agent-playbook/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ .github/
Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ workflows/
Ã¢â€â€š       Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ README.md              # Notes for GitHub workflow usage
Ã¢â€â€š       Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ opencode.yml           # GitHub Action entrypoint for OpenCode
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ skills/
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ agent-orchestration/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Medium orchestration for larger multi-step work
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ always-plan/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Planning-first rule before non-trivial implementation
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ coding-standards/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Minimal coding, testing, and commit hygiene rules
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ cost-optimized-defaults/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Convenience bundle for prompt and session efficiency
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ coverage-increase/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Minimal-risk workflow for improving automated test coverage
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ enterprise-agent-orchestration/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Heavyweight orchestration for enterprise-scale work
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ frontend-ui-guide/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Reuse-first frontend UI composition and review guidance
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ implementation-review/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Findings-first review workflow for completed implementations
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ personal-assistant-lite/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Lightweight web-to-Markdown notes assistant workflow
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ orchestration-router/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Decides whether to use orchestration and which mode
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ prompt-efficiency/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Prompt and context shaping for lower token and cache usage
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ project-bootstrap/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # AGENTS.md-first workflow for projects
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ research-agent/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Evidence-first workflow for market and opportunity research
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ examples/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ example-opportunity-report.md
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ templates/
Ã¢â€â€š   Ã¢â€â€š       Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ opportunity-report.md
Ã¢â€â€š   Ã¢â€â€š       Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ research-brief.md
Ã¢â€â€š   Ã¢â€â€š       Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ source-log.md
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ session-efficiency/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Session continuation, compaction, and agent-spawning efficiency rules
Ã¢â€â€š   Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ structured-handoff/
Ã¢â€â€š   Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Selective JSON or graph-style handoff for complex coordination tasks
Ã¢â€â€š   Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ small-task-orchestration/
Ã¢â€â€š       Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ SKILL.md               # Lightweight orchestration for small tasks and scripts
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ AGENTS.md                      # This file
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ LICENSE
Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ README.md                      # Repo overview and usage
```

---

## Skill Inventory

| Skill | Path | Purpose |
|---|---|---|
| `always-plan` | `skills/always-plan/SKILL.md` | Require a short plan before non-trivial implementation work |
| `coding-standards` | `skills/coding-standards/SKILL.md` | Smallest-correct-change coding rules, testing, and sensitive-data hygiene |
| `cost-optimized-defaults` | `skills/cost-optimized-defaults/SKILL.md` | Apply prompt efficiency and session efficiency together for normal coding sessions |
| `coverage-increase` | `skills/coverage-increase/SKILL.md` | Improve automated test coverage in small, convention-matching batches |
| `enterprise-agent-orchestration` | `skills/enterprise-agent-orchestration/SKILL.md` | Heavyweight orchestration for enterprise-scale work with explicit role and state boundaries |
| `frontend-ui-guide` | `skills/frontend-ui-guide/SKILL.md` | Prefer existing frontend components, tokens, and patterns before creating new UI |
| `implementation-review` | `skills/implementation-review/SKILL.md` | Findings-first review of completed implementations, focused on correctness and regressions |
| `personal-assistant-lite` | `skills/personal-assistant-lite/SKILL.md` | Lightweight workflow for web research/extraction and note-ready Markdown outputs |
| `orchestration-router` | `skills/orchestration-router/SKILL.md` | Decide whether to use no orchestration, small, medium, or enterprise orchestration |
| `prompt-efficiency` | `skills/prompt-efficiency/SKILL.md` | Reduce token and cache usage by tightening prompts, context, and tool instructions |
| `project-bootstrap` | `skills/project-bootstrap/SKILL.md` | Require `AGENTS.md` lookup first for project work |
| `research-agent` | `skills/research-agent/SKILL.md` | Evidence-first workflow for market scans, competitor review, and opportunity research |
| `session-efficiency` | `skills/session-efficiency/SKILL.md` | Decide when to continue, compact, restart, or avoid extra agents to preserve useful context cheaply |
| `structured-handoff` | `skills/structured-handoff/SKILL.md` | Use JSON or graph-style prompts only where structured coordination is worth the extra input |
| `agent-orchestration` | `skills/agent-orchestration/SKILL.md` | Medium orchestration for larger software tasks |
| `small-task-orchestration` | `skills/small-task-orchestration/SKILL.md` | Lightweight plan-explore-implement-verify flow for small tasks and scripts |

---

## Conventions

- Keep skills short, direct, and high signal.
- Prefer adding a new skill when it has a distinct trigger or workflow.
- Prefer editing an existing skill when the new rule is inseparable from its current purpose.
- Keep examples minimal and operational.
- Commit skill changes with dedicated, descriptive commits.

---

## Model Neutrality

- Skills must not reference specific models, providers, or model-routing behavior.
- Skills must remain tool-agnostic: no references to a specific agent, IDE, or app.
- Project-specific skills (e.g. home automation, NAS setups) belong in their own project repos, not here.

---

## Known Constraints

- The repo contains skills only; there is no runtime application code.
- `README.md` should stay aligned with the actual skill inventory.
- Any new skill added under `skills/` should also be reflected here.
