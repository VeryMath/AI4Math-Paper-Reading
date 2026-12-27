---
name: result-comparison
description: Compare a candidate mathematical result against located statements. Recover quantifiers, assumptions, domains and constants, test both implication directions and limit novelty claims to the sources inspected.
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

1. Freeze the candidate verbatim. Locate the exact source statement, edition, section, standing assumptions, nearby definitions and any corrections. Record the search scope and inaccessible texts. Use theorem-retrieval for missing sources if available. A title, abstract or similar phrase alone leaves the relation open.
2. For each pair fill [the comparison sheet](assets/comparison.md). State each result as quantified hypotheses and conclusion. Include which parameters constants may depend on, endpoint conventions, units, measure normalization, and the class of allowable objects. Keep the original alongside the symbol map.
3. Test A → B and B → A separately. To use A on a B-instance, construct an admissible A-instance using only B's premises. Derive B's conclusion with all factors restored. List any additional lemma. Compare the hypothesis sets independently of the conclusion strengths. Smaller bounds need the same norm and range.
4. Mark each direction derived, refuted by a checked witness, or open at the first unmet obligation. A failed proof attempt leaves a direction open. Distinguish an object separating predicates from a counterexample to a whole conditional statement. Reserve equivalence for two derivations and incomparability for two established obstructions in the stated comparison. A one-way derivation with the converse open does not establish strictness.
5. Return a source-linked verdict, exact transformation, separating example or open step, and the narrowest defensible contribution statement. Limit searches to the scope requested. A missing match cannot establish priority.

For time normalization use [exact endpoint checks](scripts/endpoints.py) with
the [English derivation](README.md) or [中文推导](README.zh-CN.md).
