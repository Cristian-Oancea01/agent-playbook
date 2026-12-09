---
name: verify-before-done
description: Use before declaring any task complete; show concrete evidence that the change works and nothing else broke
license: MIT
---

## Rule

Do not say "done", "fixed", or "works" without evidence gathered after the final change.

## Evidence, strongest first

1. Tests that exercise the change, passing
2. Build, type-check, or lint passing
3. Running the command, script, or app and observing the expected result
4. Reviewing the final diff for scope and correctness

Use the strongest kind available. If none can be run, say exactly what was not verified and why.

## Checklist

- [ ] Re-ran verification after the last edit, not before it
- [ ] Final diff contains only intended changes
- [ ] No debug output, temporary files, or commented-out code left behind
- [ ] Related docs or references updated if structure or behavior changed
- [ ] Remaining risks or unverified areas are stated

## Report format

- What changed
- How it was verified (command and result)
- What was not verified, if anything
