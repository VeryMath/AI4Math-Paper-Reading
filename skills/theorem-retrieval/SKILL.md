---
name: theorem-retrieval
description: Find mathematical results in a local paper collection, retrieve the original statements and export source locations, symbol mappings, dependency paths and applicability checks for a new goal.
---

## Skill Version Check

Resolve the package symlink. Use Python 3.10+ and Git from the full checkout.
Run `python3 ../../scripts/check_skill_version.py --skill "$PWD/SKILL.md" --task-dir "$TASK_DIR"`
from the physical package directory, with TASK_DIR set to an absolute directory outside the checkout for this task.
Keep pinned sources fixed. On task_version_changed stop and report the change.
If unpinned, show local edits and upstream status before asking which version to keep.
Rerun with --pin after selection. Never overwrite edits or update automatically.
If verification is unavailable, identify the missing evidence.

## Workflow

1. Extract the desired conclusion, quantifier order, domain, conventions, regularity and unknown constants from the query. Search user-provided papers first. Expand notation and synonyms. Search external literature when requested and record edition and theorem number.
2. Use [retrieve.py](scripts/retrieve.py) with one or more math-paper-reading structure JSON files. It ranks literal matches and checks cited lines against local source. For method transfer, query a preserved structure index or a paper-to-skill source map with `--records`. Reuse the same index, ID and `source.locator` in the card. Treat missing matches as a search limitation. Check surrounding definitions, global hypotheses, and errata before using a hit.
3. For each promising result give the verbatim label, path or URL, lines, a variable map and one row per assumption with supported, contradicted or open status. Derive the requested conclusion with constants or identify the first missing hypothesis. Verify direct dependencies at their uses, then follow the routes to indirect ones. A partial graph may omit definitions and cited results.
4. Return applicable, conditional or rejected with evidence. Lexical rank and matching text never certify applicability. Route requests for Lean names to lean-formalization.

## Source records

- Preserve the file digest and one-based line span, including the distinction between the source statement and a later interpretation. Record all parameter ranges, dependence of constants and a concrete changed premise that breaks the transfer.
- A structure index may lack transfer annotations. Save reviewed additions separately using [the notes example](examples/gowers-notes.json) with the source SHA-256, exact entity labels and a literal anchor per span. Supply `--notes` with one structure index. A shared source map already includes these fields.
- Keep missing annotations open. An annotation match can describe a failure case. Read the original excerpt before judging applicability. The checker validates references and computes graph reachability only.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for reproducible checks.
