# agent-playbook

Reusable, tool-agnostic skills for AI coding agents: planning, implementation, debugging, orchestration, review, and efficient execution.

Each skill is a plain Markdown file at `skills/<name>/SKILL.md` with a small front-matter header (`name`, `description`). Any agent that supports skill files, custom instructions, or rules can use them.

## Skill catalog

### Core workflow

| Skill | Purpose |
| --- | --- |
| `project-bootstrap` | Read the project's `AGENTS.md` first; create it before changing a project that lacks one |
| `always-plan` | Short plan with target files and verification before non-trivial work |
| `coding-standards` | Smallest correct change, existing patterns first, tests for behavior changes |
| `context-efficiency` | Lean prompts, reading, sessions, and sub-agent handoffs |
| `verify-before-done` | Concrete evidence before declaring a task complete |

### Orchestration

| Skill | Purpose |
| --- | --- |
| `orchestration-router` | Pick none, small, medium, or enterprise orchestration |
| `small-task-orchestration` | Plan, explore, implement, verify for narrow tasks |
| `agent-orchestration` | Staged design, implementation, verification, and review for larger tasks |
| `enterprise-agent-orchestration` | Strict roles, owned shared state, and formal remediation for enterprise-scale work |

### Task-specific

| Skill | Purpose |
| --- | --- |
| `debugging` | Reproduce, isolate, fix the root cause, add a regression test |
| `refactoring` | Behavior-preserving restructuring in small green steps |
| `dependency-upgrade` | Changelog-driven, one-at-a-time upgrades with verification |
| `coverage-increase` | Raise test coverage in low-risk, convention-matching batches |
| `implementation-review` | Findings-first review of completed code |
| `spec-conformance-review` | Check each requirement of a request was really delivered, with evidence |
| `frontend-ui` | Reuse existing components, patterns, and tokens before creating UI |
| `git-workflow` | Clean commits and PRs, no secrets or private data in history |
| `safe-file-edits` | Preserve encoding and line endings; verify diffs after scripted edits |

### Research and assistant

| Skill | Purpose |
| --- | --- |
| `market-research` | Evidence-first market, opportunity, and competitor research |
| `personal-assistant` | Web lookup, extraction, and clean Markdown notes |

### Maintenance

| Skill | Purpose |
| --- | --- |
| `skill-authoring` | How to write and maintain skills in this playbook |

## Recommended default stack

For most coding sessions, load:
- `project-bootstrap`
- `always-plan`
- `orchestration-router`
- `coding-standards`
- `context-efficiency`
- `verify-before-done`

Load task-specific skills when the task matches their description.

## Repository structure

```text
agent-playbook/
├── .github/workflows/validate.yml   # CI: runs the skill validator
├── scripts/validate_skills.py       # Front matter, naming, encoding, and inventory checks
├── skills/<name>/SKILL.md           # One folder per skill
├── AGENTS.md
├── LICENSE
└── README.md
```

## Install

```bash
git clone https://github.com/Cristian-Oancea01/agent-playbook.git
```

Point your agent's skills or rules directory at `agent-playbook/skills` (a symlink or junction keeps it updated with `git pull`), or paste a `SKILL.md` into a session.

## Usage

Reference skills from a project's `AGENTS.md`:

```md
- `project-bootstrap` — read `AGENTS.md` first
- `always-plan` — make a short plan before non-trivial work
- `orchestration-router` — choose no orchestration, small, medium, or enterprise
- `coding-standards` — keep code changes minimal and tested
- `context-efficiency` — keep context lean
- `verify-before-done` — prove it works before saying done
```

## Maintenance

Follow `skill-authoring`. Before committing, run:

```bash
python scripts/validate_skills.py
```
