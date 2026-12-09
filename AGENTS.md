# AGENTS.md â€” Project Reference for AI Agents

Read this file first before exploring any other file in this repo.
It documents the repository structure, skill inventory, and maintenance rules.
Update this file whenever the repo structure or skill set changes.

---

## Project Overview

`ai-skills` is a repository of reusable, tool-agnostic AI agent skills.
Each skill lives in `skills/<name>/SKILL.md` and is designed to be loaded into sessions as focused guidance.

---

## Directory Structure

```
ai-skills/
â”œâ”€â”€ .github/
â”‚   â””â”€â”€ workflows/
â”‚       â”œâ”€â”€ README.md              # Notes for GitHub workflow usage
â”‚       â””â”€â”€ opencode.yml           # GitHub Action entrypoint for OpenCode
â”œâ”€â”€ skills/
â”‚   â”œâ”€â”€ agent-orchestration/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Medium orchestration for larger multi-step work
â”‚   â”œâ”€â”€ always-plan/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Planning-first rule before non-trivial implementation
â”‚   â”œâ”€â”€ coding-standards/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Minimal coding, testing, and commit hygiene rules
â”‚   â”œâ”€â”€ cost-optimized-defaults/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Convenience bundle for prompt and session efficiency
â”‚   â”œâ”€â”€ coverage-increase/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Minimal-risk workflow for improving automated test coverage
â”‚   â”œâ”€â”€ enterprise-agent-orchestration/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Heavyweight orchestration for enterprise-scale work
â”‚   â”œâ”€â”€ frontend-ui-guide/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Reuse-first frontend UI composition and review guidance
â”‚   â”œâ”€â”€ implementation-review/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Findings-first review workflow for completed implementations
â”‚   â”œâ”€â”€ personal-assistant-lite/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Lightweight web-to-Markdown notes assistant workflow
â”‚   â”œâ”€â”€ orchestration-router/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Decides whether to use orchestration and which mode
â”‚   â”œâ”€â”€ prompt-efficiency/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Prompt and context shaping for lower token and cache usage
â”‚   â”œâ”€â”€ project-bootstrap/
â”‚   â”‚   â””â”€â”€ SKILL.md               # AGENTS.md-first workflow for projects
â”‚   â”œâ”€â”€ research-agent/
â”‚   â”‚   â”œâ”€â”€ SKILL.md               # Evidence-first workflow for market and opportunity research
â”‚   â”‚   â”œâ”€â”€ examples/
â”‚   â”‚   â”‚   â””â”€â”€ example-opportunity-report.md
â”‚   â”‚   â””â”€â”€ templates/
â”‚   â”‚       â”œâ”€â”€ opportunity-report.md
â”‚   â”‚       â”œâ”€â”€ research-brief.md
â”‚   â”‚       â””â”€â”€ source-log.md
â”‚   â”œâ”€â”€ session-efficiency/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Session continuation, compaction, and agent-spawning efficiency rules
â”‚   â”œâ”€â”€ structured-handoff/
â”‚   â”‚   â””â”€â”€ SKILL.md               # Selective JSON or graph-style handoff for complex coordination tasks
â”‚   â””â”€â”€ small-task-orchestration/
â”‚       â””â”€â”€ SKILL.md               # Lightweight orchestration for small tasks and scripts
â”œâ”€â”€ AGENTS.md                      # This file
â”œâ”€â”€ LICENSE
â””â”€â”€ README.md                      # Repo overview and usage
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
- Skills must remain tool-agnostic: no references to a specific agent, IDE, app, or plugin.

---

## Known Constraints

- The repo contains skills only; there is no runtime application code.
- `README.md` should stay aligned with the actual skill inventory.
- Any new skill added under `skills/` should also be reflected here.
