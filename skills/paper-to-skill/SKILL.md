---
name: paper-to-skill
description: Extract reusable proof patterns from papers, prepare PDFs, synthesize SkillCards and test whether a method transfers to a new problem under changed assumptions.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Paper To Skill

This repository is a Skill-first paper-to-skill workflow package for AI4Math auto research. Codex is the reference operator, but the shared Skill layer is intended for any capable coding agent.

## Entry Point

For mathematical-method-transfer use [the transfer worksheet](method-transfer.md) with the source card and target problem. Keep unproved conditions visible. The [shared source map](examples/auto_research_trial/source-map.json) links each proof step to the original text. Reuse its record IDs in retrieval and transfer notes.

Start user-facing paper-to-skill work from:

```text
skills/paper-to-skill-workflow/SKILL.md
```

Use `skills/registry.yaml` to inspect phase order, review gates, and optional upstream or downstream Skills.

This root `SKILL.md` is not the workflow driver. It is a compatibility entrypoint for platforms that expect one top-level Skill file.

## Operating Boundary

- Accept `paper.pdf` as the default user input; accept `paper.md` when conversion has already happened.
- Preserve the original `paper.pdf` when provided and the full converted `paper.md`.
- Do not require external LLM APIs for extraction; the active coding agent is the extraction engine.
- Keep platform-specific adapters thin and point them back to `skills/registry.yaml` and the shared `skills/` layer.
- Every accepted or review-worthy SkillCard must include `source.paper_md`, `source.start_line`, and `source.end_line`.
- Treat structured JSON, YAML, and reports as indexes or review artifacts, not replacements for the original paper.
- Use human feedback and review decisions as explicit workflow state when available.
- Record mathematical dependencies, independent verification, failure cases, and cross-problem reuse in each SkillCard. A high extraction score does not establish library readiness.
