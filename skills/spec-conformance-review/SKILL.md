---
name: spec-conformance-review
description: Use when checking whether an implementation actually delivers what a spec, prompt, or task asked for; traces each requirement to evidence and reports gaps
license: MIT
---

## Goal

Answer one question: **was everything that was asked for actually delivered, and does it really work?**

For code-quality review, use `implementation-review`.

## Workflow

1. **List requirements.** Split the request into small, checkable items (`R-1`, `R-2`, …). Keep exact values as written. Mark each `must`, `should`, or `nice`.
2. **Trace each one.** Find where it is implemented and give it a verdict:
   - `done`: works end-to-end, with evidence
   - `partial`: some of it is missing
   - `stubbed`: looks present but is fake, hard-coded, or a placeholder
   - `missing`: not found
   - `diverged`: built differently from what was asked
3. **Look for hollow work.** Things that look finished but aren't: fake data, actions that do nothing, claims never exercised, code nothing calls.
4. **Check the acceptance criteria.** Re-run or inspect the stated success scenario step by step, with evidence for each step.
5. **Report.**

## Report

```markdown
Conformance: X/Y must-items done · Verdict: ready | ready with follow-ups | not ready

Gaps
- R-n [verdict] — what is missing, smallest fix

| ID | Requirement | Verdict | Evidence |
```

## Rules

- No evidence, no `done`. Unproven claims are `unverified`.
- Judge against the request as written; flag ambiguity instead of guessing.
- Fix or report the biggest gaps first.
