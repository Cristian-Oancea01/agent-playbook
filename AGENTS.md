# AGENTS.md — Project Reference for AI Agents

Read this file first before exploring any other file in this repo.
Update it whenever the repo structure or skill set changes.

---

## Project Overview

`agent-playbook` is a repository of reusable, tool-agnostic AI agent skills.
Each skill lives in `skills/<name>/SKILL.md` and is loaded into sessions as focused guidance.

---

## Directory Structure

```
agent-playbook/
├── .github/workflows/validate.yml   # CI: runs scripts/validate_skills.py on push and PR
├── scripts/
│   └── validate_skills.py           # Front matter, name/folder match, UTF-8, tool-neutrality, inventory checks
├── skills/
│   ├── agent-orchestration/
│   ├── always-plan/
│   ├── coding-standards/
│   ├── context-efficiency/
│   ├── coverage-increase/
│   ├── debugging/
│   ├── dependency-upgrade/
│   ├── enterprise-agent-orchestration/
│   ├── frontend-ui/
│   ├── git-workflow/
│   ├── implementation-review/
│   ├── market-research/
│   │   ├── SKILL.md
│   │   ├── examples/example-opportunity-report.md
│   │   └── templates/{opportunity-report,research-brief,source-log}.md
│   ├── orchestration-router/
│   ├── personal-assistant/
│   │   ├── SKILL.md
│   │   └── templates/_assistant_preferences.md
│   ├── project-bootstrap/
│   ├── refactoring/
│   ├── safe-file-edits/
│   ├── skill-authoring/
│   ├── small-task-orchestration/
│   ├── spec-conformance-review/
│   └── verify-before-done/
├── AGENTS.md                        # This file
├── LICENSE
└── README.md                        # Catalog and usage
```

Every skill folder contains `SKILL.md`; only extra files are listed above.

---

## Skill Inventory

| Skill | Group | Purpose |
|---|---|---|
| `project-bootstrap` | core | Read `AGENTS.md` first; create it before changing a project that lacks one |
| `always-plan` | core | Short plan before non-trivial work |
| `coding-standards` | core | Smallest correct change, existing patterns, tests for behavior changes |
| `context-efficiency` | core | Lean prompts, reading, sessions, and sub-agent handoffs |
| `verify-before-done` | core | Evidence before declaring done |
| `orchestration-router` | orchestration | Pick the orchestration level |
| `small-task-orchestration` | orchestration | Narrow tasks: plan, explore, implement, verify |
| `agent-orchestration` | orchestration | Larger tasks with staged design, implementation, verification, review |
| `enterprise-agent-orchestration` | orchestration | Strict roles and owned state for enterprise-scale work |
| `debugging` | task | Reproduce, isolate, root-cause fix, regression test |
| `refactoring` | task | Behavior-preserving restructuring in small green steps |
| `dependency-upgrade` | task | Changelog-driven, incremental upgrades |
| `coverage-increase` | task | Low-risk test coverage improvements |
| `implementation-review` | task | Findings-first code review |
| `spec-conformance-review` | task | Check each requirement of a request was really delivered, with evidence |
| `frontend-ui` | task | Reuse-first UI work |
| `git-workflow` | task | Commits, PRs, and keeping secrets out of history |
| `safe-file-edits` | task | Encoding- and line-ending-safe edits with diff checks |
| `market-research` | research | Evidence-first market and competitor research |
| `personal-assistant` | research | Web extraction and Markdown notes |
| `skill-authoring` | maintenance | Rules for writing and maintaining skills here |

---

## Conventions

- Follow `skill-authoring` for format, naming, and description style ("Use when…").
- Skills are short, high signal, and do not duplicate each other; cross-reference by name instead.
- Folder name equals the `name` field; lowercase-kebab-case.
- Files are UTF-8 without BOM.
- Run `python scripts/validate_skills.py` before committing.

---

## Neutrality

- Skills must not reference specific models, providers, routing, or plugins.
- Skills must remain tool-agnostic: no specific agent, IDE, or app.
- Project-specific skills (e.g. home automation, NAS setups) belong in their own project repos.

---

## Known Constraints

- No runtime application code; the only code is the validation script.
- `README.md` and this file must list every skill (enforced by the validator).
