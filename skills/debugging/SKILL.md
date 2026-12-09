---
name: debugging
description: Use for bugs, failing tests, crashes, or unexpected behavior; reproduce, isolate, fix the root cause, and lock it in with a regression test
license: MIT
---

## Rule

Do not change code until the bug is reproduced or the failure evidence is clear.

## Workflow

### 1. Reproduce
- get the exact error, stack trace, input, and environment
- build the smallest reliable reproduction (failing test, command, or script)
- if it cannot be reproduced, gather more evidence (logs, versions, config) before guessing

### 2. Isolate
- form one hypothesis at a time and test it with the cheapest check
- narrow the search: binary-search inputs, comment out halves, or use version-control bisect against a known-good revision
- check recent changes, config, dependency versions, and environment differences
- read the actual code path; do not assume from names

### 3. Fix
- fix the root cause, not the symptom
- keep the fix minimal; no opportunistic refactors
- if the root cause is outside scope, say so and propose the smallest safe mitigation

### 4. Lock in
- turn the reproduction into a regression test that fails before and passes after
- run nearby tests to check for collateral breakage

## Anti-patterns

- changing several things at once
- adding retries, sleeps, or broad try/catch to hide a failure
- declaring fixed without re-running the reproduction

## Report

- root cause in one or two sentences
- the fix and why it addresses the cause
- evidence: the reproduction now passes, plus related tests
