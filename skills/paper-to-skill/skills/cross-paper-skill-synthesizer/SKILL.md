---
name: cross-paper-skill-synthesizer
description: Cluster, deduplicate, generalize, and rank proof-pattern SkillCandidates or SkillCards extracted from multiple papers. Use when a coding agent should synthesize single-paper extractions into a domain method map, merged SkillCards, and a synthesis report for an AI4Math skill library.
---


## Skill Version Check

Before using this Skill for a research task, resolve this SKILL.md to its actual source file (follow installation symlinks). The shared checker is `../../../../scripts/check_skill_version.py` relative to this file's directory. Run it with Python 3.10+ and Git; use one absolute task-record directory outside the installed repository for the entire research task:

    python "<absolute checker path>" --skill "<absolute SKILL.md path>" --task-dir "<absolute task record directory>"

If `pinned=true`, use that version and keep it unchanged; repeat this check when reloading the Skill. For `update_available`, `different_version`, `local_ahead`, `stale`, or `locally_modified`, briefly show the upstream status and available change summary, then ask whether to keep the current version or update. Never overwrite local modifications or automatically update. After the user chooses the version, rerun with `--pin` and the same task directory. An approved update must be checked again from the updated checkout before pinning. For `unknown`, report the reason; if a local Git snapshot is available and the user chooses to proceed, pin it without claiming it is current. If the checker or Git checkout is unavailable, report that version verification is unavailable. On `task_version_changed`, stop using the changed Skill for the current task. Never delete or replace an existing task record to bypass this check.

# Cross Paper Skill Synthesizer

## Purpose

Use this skill after multiple papers have been processed by `paper-to-skill-extractor`. The goal is to build a domain method map and library-ready SkillCards, not to summarize papers.

## Inputs

Use the extraction directory supplied for each paper. A project normally uses
`outputs/<research_project_id>/papers/<paper_id>/`. Resolve the following
paths relative to that directory, including when an existing project uses
`extractions/<paper_id>/`. Keep each paper ID with its own evidence.

- `paper.md` for checking cited lines.
- `skill_candidates.json` and the selected `skill_cards/*.yaml`.
- Paper metadata files.
- User notes about which skills should be merged or rejected.
- Optional `human_feedback_state.json` from the research project.

## Workflow

1. Load the selected cards and their candidates. Check each cited span against the corresponding paper. Stop and identify missing or ambiguous paths before merging.
2. If `human_feedback_state.json` exists, read `focus_updates`, `negative_preferences`, `skill_decisions`, and `next_step_directives` before clustering.
3. Preserve source evidence from every paper. Do not drop line references.
4. Cluster candidates by proof pattern, intent, assumptions, inputs, outputs, and core steps.
5. Deduplicate near-identical skills while keeping all source references.
6. Generalize paper-specific notation into reusable method language.
7. Identify conflicts: incompatible assumptions, different conclusions, unsafe generalizations, or missing evidence. Compare the time interval, integration measure, theorem dependencies, and conclusion of each source explicitly.
8. Check the merged statement by a separate mathematical argument and attempt cross-problem reuse. Preserve failed attempts and unresolved conflicts; use the extraction card's verification and promotion fields.
9. Write `domain_method_map.yaml`, merged SkillCards, and `synthesis_report.md`.
10. In `synthesis_report.md`, explain which user feedback affected merge, reject, or library-readiness decisions.

## Required References

Read only as needed:

- `references/synthesis_rules.md`: clustering, merging, and safety rules.
- `references/schemas.md`: required output fields.

Use the templates:

- `assets/domain_method_map.template.yaml`
- `assets/merged_skill_card.template.yaml`

## Output Files

```text
outputs/<research_project_id>/synthesized_skills/
├── domain_method_map.yaml
├── merged_skill_cards/
│   └── <skill_name>.yaml
└── synthesis_report.md
```

## Synthesis Rules

- Never remove source evidence when merging.
- Merge only under conditions that imply every dependency of the selected proof route. When the routes need different assumptions, record separate conditional routes, or keep separate cards. A review label cannot make a false statement usable.
- Separate `ready_for_library`, `needs_human_review`, `too_specific`, `duplicate`, and `unsafe_generalization`.
- Keep rejected or unsafe clusters in the report so future reviewers understand the decision.
- Prefer fewer, stronger SkillCards over many thin variants.
- Apply user `skill_decisions` when grouping, merging, rejecting, or marking skills for revision.
- Use human focus updates to prioritize the domain method map, but keep conflicting or unsafe clusters visible instead of silently dropping them.

## Completion Check

Before finishing, confirm:

- Every merged SkillCard has source references to original `paper.md` files.
- `domain_method_map.yaml` records clusters, representative skills, and statuses.
- The report explains conflicts, risks, and human-review items.
- The merged card uses the extractor's `name`, `category`, `description`, `input`, and `output` fields; synthesis details go under `synthesis`.
- Library readiness follows `promotion`, not paper count, score, or the former label on an input card. Missing verification records keep older cards as candidates.
