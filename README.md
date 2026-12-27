<div align="center">

# AI4Math · Paper Reading

Structured workflows for reading mathematical papers, extracting proof
dependencies, and turning papers into reusable AI4Math skills.

[中文说明](README.zh-CN.md) · [Contributors](CONTRIBUTORS.md) · [Skill packages](#skill-packages) · [Installation](#installation) · [Quick start](#quick-start) · [Security model](#security-and-scope)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-7-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  If this project helps your work, please consider giving the repository a Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Paper-Reading"><img alt="GitHub stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Paper-Reading?style=social"></a>
</p>

## Changelog
- **2026-12-27** — Check 17 indexed statements against their original TeX ranges and verify dependency directions.
- **2026-12-27** — Add bilingual task discovery, individual preview versions, dependency-aware change reports and offline checks. See the [task catalog](scripts/skill-catalog.json) and [method versions](scripts/skill-version.json).
- **2026-12-21** — Add source-based theorem retrieval and [method transfer](skills/paper-to-skill/method-transfer.md).

- **2026-12-10** — Add a host-independent Skill Version Check Protocol with Git Tree SHA update checks, local-change protection, research task version records, and CI validation.

## What This Repository Is

This repository is the AI4Math home for paper-reading skills. It does not try
to be a single monolithic agent. Instead, each package under `skills/` owns a
focused workflow, its own README, and the agent instructions needed to run it.

Use the root page as the public map, then open the package that matches your
task.

## Skill Packages

| Package | Use it for | Start here |
| --- | --- | --- |
| [research-primer](skills/research-primer/) | Start with prerequisites, examples and one checkable question | [Pointwise and uniform convergence](skills/research-primer/README.md) |
| [result-comparison](skills/result-comparison/) | Compare theorem scopes and constants | [Time intervals](skills/result-comparison/README.md) |
| [theorem-retrieval](skills/theorem-retrieval/) | Locate the original statement and check assumptions | [Conditional distance](skills/theorem-retrieval/README.md) |
| [`paper-to-skill`](skills/paper-to-skill/) | Run the full paper-to-skill workflow: PDF preparation, paper triage, proof-pattern extraction, and cross-paper synthesis. | [`README`](skills/paper-to-skill/README.md) · [`SKILL`](skills/paper-to-skill/SKILL.md) |
| [`math-paper-reading`](skills/math-paper-reading/) | Read papers deeply, extract theorem dependencies, build proof pathways, and manage local reference notes. | [`README`](skills/math-paper-reading/README.md) · [`SKILL`](skills/math-paper-reading/SKILL.md) · [`router`](skills/math-paper-reading/agent_router.md) |
| [`after-ocr`](skills/after-ocr/) | Audit and repair formula-heavy OCR Markdown with continuous coverage, evidence logs, and multi-pass reconciliation. | [`README`](skills/after-ocr/README.md) · [`SKILL`](skills/after-ocr/SKILL.md) |
| [`graph-theory-paper-reading`](skills/graph-theory-paper-reading/) | Deep-read graph theory papers and produce structured LaTeX reports with proof-tree artifacts. | [`README`](skills/graph-theory-paper-reading/README.md) · [`SKILL`](skills/graph-theory-paper-reading/SKILL.md) |

## Installation

The recommended path is AI-assisted installation: ask your coding agent to clone or update this repository, read the Skill instructions, install the entrypoints, and verify discovery.

```text
Please install these AI4Math Skills for me.

Repository: https://github.com/VeryMath/AI4Math-Paper-Reading.git
Branch: main
Skill paths:
- skills/research-primer
- skills/result-comparison
- skills/theorem-retrieval
- skills/paper-to-skill
- skills/math-paper-reading
- skills/after-ocr
- skills/graph-theory-paper-reading

Steps:
1. Clone or update the repository locally.
2. Read README.md, SKILL.md, AGENTS.md if present, and each target Skill entrypoint.
3. If this environment supports local Skill discovery, link each directory that contains SKILL.md into the local skills directory.
4. Keep shared sibling support directories in place when a Skill depends on them.
5. Verify that the installed Skills are discoverable.
6. Tell me the installed paths, whether a restart is needed, and give me one test prompt.
```

Manual fallback for Codex-style local discovery:

```bash
git clone https://github.com/VeryMath/AI4Math-Paper-Reading.git
cd AI4Math-Paper-Reading
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/research-primer" ~/.codex/skills/research-primer
ln -s "$PWD/skills/result-comparison" ~/.codex/skills/result-comparison
ln -s "$PWD/skills/theorem-retrieval" ~/.codex/skills/theorem-retrieval
ln -s "$PWD/skills/paper-to-skill" ~/.codex/skills/paper-to-skill
ln -s "$PWD/skills/math-paper-reading" ~/.codex/skills/math-paper-reading
ln -s "$PWD/skills/after-ocr" ~/.codex/skills/after-ocr
ln -s "$PWD/skills/graph-theory-paper-reading" ~/.codex/skills/graph-theory-paper-reading
```

If your agent uses a different local Skill directory, replace `~/.codex/skills` with that configured path.

## Quick Start

Clone the repository and choose a package:

```bash
git clone https://github.com/VeryMath/AI4Math-Paper-Reading.git
cd AI4Math-Paper-Reading
```

For reusable skill extraction, start with:

```text
skills/paper-to-skill/SKILL.md
```

For structured paper reading, start with:

```text
skills/math-paper-reading/agent_router.md
```

For OCR cleanup or graph-theory-specific reading, start with:

```text
skills/after-ocr/SKILL.md
skills/graph-theory-paper-reading/SKILL.md
```

## Repository Layout

The [router](SKILL.md) selects a package under [skills](skills/). Keep the full checkout when linking an entrypoint. The [version manifest](scripts/skill-version.json) lists source paths and shared dependencies.

Package-local examples are illustrative fixtures. Derived outputs from private
papers should stay outside git unless they are intentionally sanitized examples.

## Validation

Run the repository tests and any changed package's own checks:

```bash
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s skills/after-ocr/tests -v
```

If you use Codex's local skill validator, run it against every changed package
directory.

## Security and Scope

Do not commit private papers, unpublished notes, local databases with personal
annotations, API keys, `.env` files, or generated caches. Keep public examples
small, source-attributed, and safe to redistribute.


## Skill Version Check Protocol

Run `python3 scripts/check_skill_version.py --batch --offline` for a local inventory. Omit
`--offline` to compare with the configured upstream once per repository. To compare two
commits locally, use `python3 scripts/check_skill_version.py --report --base HEAD^1`.
Catalog changes alone keep the selected method. Verify protocol, method and dependency
changes separately. The [project version tool](https://github.com/VeryMath/AI4Math-MathTool)
supports isolated trials, exact project selections and task-specific restoration. Preview
entries require explicit selection. Each check lists its command. The trial record stores execution evidence.

For Co-Math, run `co-math skill-source add --repo /path/to/this/checkout` in the research
project and then `co-math suggest-skills --query "your research question"`. Direct use of a
package remains independent of Co-Math.

Codex, OpenCode, and other coding agents follow the version-check instructions in `SKILL.md` and run the shared checker on first use of a Skill in each research task. No Skillshare installation, agent plugin, or native hook configuration is required. This instruction-based protocol does not guarantee host-enforced invocation; report a version check only when the checker returns a result.

Keep the full Git checkout and existing linked installation. Run `scripts/check_skill_version.py` with Python 3.10+ and Git, passing `--skill` with the absolute SKILL.md path and `--task-dir` with a task record directory outside the installed repository. Checks only fetch Git objects; updates require approval and the selected version remains fixed during a task. Copies without Git history cannot establish a source version. Add one dated changelog sentence to every root README when changing Skills; CI verifies coverage and changelog entries.
