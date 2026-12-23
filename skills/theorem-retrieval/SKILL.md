---
name: theorem-retrieval
description: Find applicable mathematical results in a paper collection, retrieve original statements with line references and check assumptions against a new goal.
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
2. Use [retrieve.py](scripts/retrieve.py) with one or more math-paper-reading structure JSON files. It ranks literal matches and checks cited lines against local source. Treat missing matches as a search limitation. Check surrounding definitions, global hypotheses, and errata before using a hit.
3. For each promising result give the verbatim label, path or URL, lines, a variable map and one row per assumption with supported, contradicted or open status. Derive the requested conclusion with constants or identify the first missing hypothesis. Separate direct and transitive dependencies.
4. Return applicable, conditional or rejected with evidence. Lexical rank and matching text never certify applicability. Route requests for Lean names to lean-formalization.

See [worked example](README.md) or [中文示例](README.zh-CN.md) for a reproducible check.
