---
name: research-primer
description: Teach the mathematics behind a new research question at the reader’s level. Build a short prerequisite path, definitions, worked examples, a counterexample and a self-check before deeper reading.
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

1. Preserve the reader's exact question, current background and goal. When the background is absent, state a modest working assumption and make each extra prerequisite earn its place by identifying the step that needs it. If a word has two meanings that change the answer, work both versions.
2. Begin with an answer in the reader's language. Pin the objects, domain, endpoints, quantifiers and allowed dependence of constants. Give a short path from a familiar computation to the first unfamiliar definition. For a research audience state the formal claim and its hypotheses up front.
3. Work a positive case and a near miss. Change one feature at a time, verify the premises and locate the failed step. If a requested counterexample cannot exist, explain the obstruction and vary a hypothesis explicitly. Distinguish a finite calculation from the argument for the whole family.
4. Give a hand exercise, a hint and a separately checkable solution. Pick one accessible reading with an exact section and say what to verify there. A learner can stop after the check. Preserve any open mathematical question separately.

For limits of powers, use [the short reading](references/uniform-limits.md) and
[exact witnesses](scripts/powers.py). For a different topic replace the family,
proof and exercise together. See the [English example](README.md) or [中文示例](README.zh-CN.md).
