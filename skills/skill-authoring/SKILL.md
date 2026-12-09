---
name: skill-authoring
description: Use when creating, editing, or capturing lessons into skills in this playbook; keeps skills short, consistent, and tool-agnostic
license: MIT
---

## Skill format

Each skill is `skills/<name>/SKILL.md`:

```markdown
---
name: <name>            # must match the folder name; lowercase-kebab-case
description: Use when <trigger>; <what it does>
license: MIT
---

## When to use / Rule
## Workflow or rules
## Rule of thumb (optional)
```

Optional `templates/` and `examples/` folders live next to `SKILL.md`.

## Writing rules

- The description starts with the trigger ("Use when…") so agents can pick the skill from its description alone.
- Keep skills short and high signal; prefer bullets over prose.
- One distinct trigger or workflow per skill. Edit an existing skill when a rule is inseparable from its purpose.
- No duplication: reference another skill by name instead of copying its rules.
- Tool-agnostic: no specific agents, IDEs, apps, models, providers, or plugins.
- No project- or user-specific data (hosts, paths, names, IDs). Those belong in the project's own repo.
- UTF-8 without BOM; follow `safe-file-edits`.

## Capturing lessons

When a session reveals a durable lesson (a wrong assumption, a new pattern, a recurring mistake):
- add it to the most relevant skill, or rewrite the stale entry it replaces
- keep entries compact; merge instead of appending forever
- commit separately as `<skill-name>: <what was learned>`

## Checklist for changes

- [ ] Front matter valid; `name` matches the folder
- [ ] `README.md` and `AGENTS.md` skill lists updated
- [ ] Cross-references to renamed or removed skills updated
- [ ] Validation script passes: `python scripts/validate_skills.py`
