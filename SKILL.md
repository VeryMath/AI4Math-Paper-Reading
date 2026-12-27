---
name: ai4math-paper-reading
description: Route AI4Math paper-reading tasks to the appropriate bundled skill package.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# AI4Math Paper Reading

Use this repository as a routing layer for mathematical paper-reading
workflows.

## Packages

- [research-primer](skills/research-primer/SKILL.md) for first definitions, hand checks and a reading path.
- [result-comparison](skills/result-comparison/SKILL.md) for comparing quantifiers, constants and implication directions.

- [theorem-retrieval](skills/theorem-retrieval/SKILL.md) for source-backed theorem lookup and applicability.
- For method transfer to a new target use [paper-to-skill](skills/paper-to-skill/method-transfer.md).

- `skills/paper-to-skill/`: run the full paper-to-skill workflow, including
  PDF preparation, triage, extraction, and synthesis. Read `SKILL.md` and
  `README.md` before use.
- `skills/math-paper-reading/`: paper-reading assistant modules. Start with
  `SKILL.md`, `README.md`, and `agent_router.md`.
- `skills/after-ocr/`: review formula-heavy OCR Markdown, apply evidence-backed
  local repairs, and maintain complete coverage and audit logs.
- `skills/graph-theory-paper-reading/`: deep-read graph theory papers and
  build structured LaTeX reports and proof trees.

Prefer package-local instructions over this router when running a concrete
workflow.
