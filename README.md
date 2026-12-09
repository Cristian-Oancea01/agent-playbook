# agent-playbook

Reusable, tool-agnostic AI agent skills for planning, implementation, orchestration, review, and efficient execution.

## What this repo is for

Each skill lives in `skills/<name>/SKILL.md` and is meant to be loaded into any AI coding agent session as focused behavior.

The repo emphasizes:
- small correct changes
- clear orchestration boundaries
- reviewable workflows
- lower token and cache usage

## Skill catalog

| Skill | Purpose |
| --- | --- |
| `agent-orchestration` | Medium orchestration for larger multi-step software work |
| `always-plan` | Require a short plan before non-trivial implementation |
| `coding-standards` | Minimal, production-quality coding and testing rules |
| `cost-optimized-defaults` | Convenience bundle for prompt and session efficiency |
| `coverage-increase` | Improve automated coverage in low-risk batches |
| `enterprise-agent-orchestration` | Heavyweight orchestration for enterprise-scale work |
| `frontend-ui-guide` | Reuse-first frontend implementation guidance |
| `implementation-review` | Findings-first review workflow |
| `personal-assistant-lite` | Lightweight web-to-Markdown notes assistant workflow |
| `orchestration-router` | Decide whether to use no orchestration, small, medium, or enterprise orchestration |
| `project-bootstrap` | Read `AGENTS.md` first or create it if missing |
| `prompt-efficiency` | Tighten prompts and context to reduce token and cache usage |
| `research-agent` | Evidence-first workflow for market and competitor research |
| `session-efficiency` | Manage continuation, compaction, fresh starts, and agent fanout efficiently |
| `small-task-orchestration` | Lightweight plan-explore-implement-verify flow |
| `structured-handoff` | Use structured JSON or graph prompts only for complex coordination |

## Recommended default stack

For most coding sessions, load:
- `project-bootstrap`
- `always-plan`
- `orchestration-router`
- `coding-standards`

Add these when efficiency matters:
- `cost-optimized-defaults`
- `prompt-efficiency`
- `session-efficiency`

Add this when the task has complex handoffs or many constraints:
- `structured-handoff`

If you prefer one skill instead of two, load `cost-optimized-defaults`.

## Efficiency workflow

Use this sequence when you want better prompt and session efficiency:

1. Load `prompt-efficiency` to shorten prompts, reduce repeated context, and keep tool requests narrow.
2. Load `session-efficiency` to decide whether to continue, compact, restart, or avoid extra agents.
3. Use `orchestration-router` before any orchestration skill.
4. Prefer `small-task-orchestration` for narrow tasks instead of heavier multi-agent flows.

Or use `cost-optimized-defaults` to apply steps 1 and 2 together.

Use `structured-handoff` only when explicit JSON or graph structure will make a complex handoff clearer.

## Repository structure

```text
agent-playbook/
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ AGENTS.md
Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ README.md
Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ skills/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ agent-orchestration/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ always-plan/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ coding-standards/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ cost-optimized-defaults/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ coverage-increase/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ enterprise-agent-orchestration/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ frontend-ui-guide/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ implementation-review/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ personal-assistant-lite/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ orchestration-router/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ project-bootstrap/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ prompt-efficiency/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ research-agent/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ session-efficiency/
    Ã¢â€Å“Ã¢â€â‚¬Ã¢â€â‚¬ small-task-orchestration/
    Ã¢â€â€Ã¢â€â‚¬Ã¢â€â‚¬ structured-handoff/
```

## Install

Clone the repo and point your agent at `skills/*/SKILL.md`. Each skill is plain Markdown with a small front-matter header (`name`, `description`), so it works with any agent that supports skill files, custom instructions, or rules.

```bash
git clone https://github.com/Cristian-Oancea01/agent-playbook.git
```

## Usage

Load a skill through your agent's skill or rules mechanism, or paste its `SKILL.md` into the session.

Reference them from `AGENTS.md`:

```md
- `project-bootstrap` Ã¢â‚¬â€ read `AGENTS.md` first
- `always-plan` Ã¢â‚¬â€ make a short plan before non-trivial work
- `orchestration-router` Ã¢â‚¬â€ choose no orchestration, small, medium, or enterprise
- `coding-standards` Ã¢â‚¬â€ keep code changes minimal and verified
- `cost-optimized-defaults` Ã¢â‚¬â€ load prompt and session efficiency together
- `personal-assistant-lite` Ã¢â‚¬â€ execute web-to-Markdown assistant workflows
- `prompt-efficiency` Ã¢â‚¬â€ reduce token and cache usage through tighter prompts
- `session-efficiency` Ã¢â‚¬â€ keep useful context and drop stale context cheaply
- `structured-handoff` Ã¢â‚¬â€ use structured prompts only when plain language is not enough
```

## Maintenance

- Keep skills short and high signal
- Edit an existing skill when the new rule is inseparable from its purpose
- Add a new skill when the workflow has a distinct trigger or objective
- Update `AGENTS.md` and this `README.md` whenever the skill inventory changes
- Use dedicated commits for skill changes
