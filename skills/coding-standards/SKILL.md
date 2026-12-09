---
name: coding-standards
description: Use for any coding task; smallest correct change, existing patterns first, tests for behavior changes
license: MIT
---

## Style

- Make the smallest correct change; no unrelated refactors or extra features.
- Read relevant files before editing them.
- Reuse existing patterns, components, and conventions before inventing new ones.
- Prefer readable code over clever code; avoid unnecessary abstractions.
- Preserve existing behavior unless the task explicitly changes it.
- Fix root causes, not symptoms.
- Remove dead code and unused imports introduced by the change.

## Testing

- Behavior changes need tests.
- Prefer TDD: failing test first, smallest fix, then refactor.
- Start with the narrowest meaningful test scope; broaden only if needed.
- Match the project's existing test stack and style.

## Comments

- Do not restate obvious code.
- Comment only non-obvious intent, constraints, or workarounds.

## Example

```js
// Good: test first, minimal implementation
test('sum adds two numbers', () => {
  expect(sum(1, 2)).toBe(3);
});

function sum(a, b) {
  return a + b;
}
```

```js
// Avoid: comment restates code, needless temp variable
// Adds two numbers together and returns the result.
function sum(a, b) {
  const result = a + b;
  return result;
}
```

## Related skills

- Commits, branches, and secrets: `git-workflow`
- File edits that must preserve encoding and line endings: `safe-file-edits`
- Finishing a task: `verify-before-done`

## Rule of thumb

- Smallest correct change. No extra code, no extra comments. Tests for behavior changes.
