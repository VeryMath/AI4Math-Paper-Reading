---
name: paper-to-skill-workflow
description: Run the complete AI4Math paper-to-skill workflow from a user-provided PDF or Markdown paper. Use when a coding agent should preserve the original paper, convert PDF to paper.md when needed, extract proof-pattern SkillCandidates and SkillCards with line evidence, and optionally route reviewed cards into cross-paper synthesis.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Paper To Skill Workflow

## Purpose

Use this skill as the default user-facing entrypoint. A user should be able to provide a `paper.pdf` and an output directory, then receive reusable `proof_pattern` SkillCandidates, SkillCards, and a review report.

If the user already provides `paper.md`, skip conversion and run extraction directly. Still keep the workflow-level artifact structure.

## Inputs

Accept:

- `paper.pdf` as the primary user input.
- `paper.md` when the paper has already been converted.
- Optional `metadata.json`.
- Optional `human_feedback_state.json`.
- Optional output directory such as `outputs/<research_project_id>/papers/<paper_id>/`.

## Default Flow

```text
paper.pdf
  -> pdf-to-markdown-converter
  -> paper.md
  -> paper-to-skill-extractor
  -> skill_candidates.json + skill_cards/*.yaml + report.md
```

For already-converted papers:

```text
paper.md
  -> paper-to-skill-extractor
  -> skill_candidates.json + skill_cards/*.yaml + report.md
```

## Workflow

1. Choose or create an output paper directory. Prefer `outputs/<research_project_id>/papers/<paper_id>/` when the user is running a project, otherwise use a clear local output folder derived from the input filename.
2. Preserve the original `paper.pdf` when a PDF is provided.
3. If the input is PDF, use `pdf-to-markdown-converter` to create `paper.md`, `mineru/`, and `conversion_report.json`.
4. Treat the full `paper.md` as the source for line-referenced extraction evidence.
5. If `human_feedback_state.json` exists, pass it through to the extraction step.
6. Use `paper-to-skill-extractor` to produce `skill_candidates.json`, `skill_cards/*.yaml`, and `report.md`. For a transfer or a reusable theorem index, include the [shared source map](../../method-transfer.md) with the corresponding card IDs. Reuse an existing checked location for the same file revision and span.
7. In the final response, report source checking, independent mathematics, reuse, and promotion separately. Missing verification fields in an older card mean unchecked; a high extraction score does not imply readiness.
8. If the user asks to synthesize across papers, route accepted or review-worthy SkillCards to `cross-paper-skill-synthesizer`.

## Review Gates

- Ask before downloading PDFs from the network.
- Ask before installing or changing dependencies for PDF conversion.
- Ask before accepting unsafe mathematical generalizations.
- Ask before merging or generalizing SkillCards across papers.

## Completion Check

Before finishing, confirm:

- The original `paper.pdf` is preserved when provided.
- The full `paper.md` exists.
- `skill_candidates.json` is valid JSON.
- Each accepted or review-worthy SkillCard has `source.paper_md`, `source.start_line`, and `source.end_line`.
- When a shared map is present, its referenced records resolve to the original file revision. State which symbol mappings, ranges and failure conditions remain open.
- `report.md` separates accepted, needs-review, and rejected candidates.
