---
name: safe-file-edits
description: Use whenever editing files, especially with scripts or bulk replacements; preserve encoding and line endings and verify the diff
license: MIT
---

## Rules

- Prefer dedicated edit or write tools over shell rewrites.
- Use targeted find-and-replace edits instead of rewriting whole files.
- Preserve the file's existing encoding, BOM, and line endings.
- Never rewrite files you only needed to read.

## Scripted or bulk edits

When a script must modify files:

- Read and write with an explicit encoding (normally UTF-8 without BOM). Never rely on shell or platform default encodings; some shells default to legacy code pages and silently corrupt non-ASCII text such as dashes, arrows, and box-drawing characters.
- Run on a small sample first, inspect the result, then run on the rest.
- Make the script idempotent where possible.

## Verify after editing

- Review the diff; it should contain only intended changes.
- Check for corruption markers such as `â€`, `Ã`, or `�` in changed files.
- Check that line-ending or whitespace-only churn did not slip in.
- Run the project's formatter or linter if one exists.

## Recovery

- If corruption is found, compare against the last good version in version control.
- Repair by reversing the faulty transformation or re-applying intended edits on the clean version, then re-check the diff.
