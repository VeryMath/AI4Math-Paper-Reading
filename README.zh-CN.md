<div align="center">

# AI4Math · 论文阅读

面向数学论文精读、证明依赖拆解与 paper-to-skill 提取的 AI4Math 技能集合。

[English](README.md) · [贡献者](CONTRIBUTORS.md) · [技能包](#技能包) · [安装](#安装) · [快速开始](#快速开始) · [安全边界](#安全边界)

![version](https://img.shields.io/badge/version-0.1.0-blue)
![skills](https://img.shields.io/badge/skills-7-2ea44f)
![license](https://img.shields.io/badge/license-MIT-green)

</div>

<p align="center">
  如果这个项目对你有帮助，欢迎为仓库点 Star ⭐
  <a href="https://github.com/VeryMath/AI4Math-Paper-Reading"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/VeryMath/AI4Math-Paper-Reading?style=social"></a>
</p>

## 更新记录
- **2026-12-27** — 核对 17 条已收录命题与 TeX 原文的位置，检查依赖关系与引用方向。
- **2026-12-27** — 增加双语任务检索、独立预览版本、依赖变化报告和离线检查，详见[任务目录](scripts/skill-catalog.json)和[方法版本](scripts/skill-version.json)。
- **2026-12-21** — 新增定理检索和[方法迁移](skills/paper-to-skill/method-transfer.md)示例。

- **2026-12-10** — 增加统一的 Skill 版本检查规范，基于 Git Tree SHA 检查更新，保护本地修改并记录科研任务版本，提供 CI 验证。

## 这个仓库是什么

这个仓库是 AI4Math 论文阅读方向的技能入口。它不是一个巨大的单体 Agent，而是把不同工作流拆成独立技能包：每个包都有自己的 README、`SKILL.md` 和必要的路由文件。

根 README 负责说明地图；真正执行任务时，请进入对应的 `skills/` 子目录。

## 技能包

| 包 | 适用任务 | 入口 |
| --- | --- | --- |
| [research-primer](skills/research-primer/) | 从先修知识、正反例和手算练习开始研究 | [逐点与一致收敛](skills/research-primer/README.zh-CN.md) |
| [result-comparison](skills/result-comparison/) | 比较定理范围、常数与推导方向 | [终止时刻](skills/result-comparison/README.zh-CN.md) |
| [theorem-retrieval](skills/theorem-retrieval/) | 定位定理原文并核查适用条件 | [条件距离](skills/theorem-retrieval/README.zh-CN.md) |
| [`paper-to-skill`](skills/paper-to-skill/) | 运行完整 paper-to-skill 工作流：PDF 预处理、论文筛选、证明模式抽取和跨论文综合。 | [`README`](skills/paper-to-skill/README.md) · [`SKILL`](skills/paper-to-skill/SKILL.md) |
| [`math-paper-reading`](skills/math-paper-reading/) | 深度阅读论文、提取定理依赖、生成证明路径、维护本地文献笔记。 | [`README`](skills/math-paper-reading/README.md) · [`SKILL`](skills/math-paper-reading/SKILL.md) · [`router`](skills/math-paper-reading/agent_router.md) |
| [`after-ocr`](skills/after-ocr/) | 通篇审校并修复公式密集型 OCR Markdown，保留覆盖记录和多轮日志。 | [`README`](skills/after-ocr/README.md) · [`SKILL`](skills/after-ocr/SKILL.md) |
| [`graph-theory-paper-reading`](skills/graph-theory-paper-reading/) | 深度阅读图论论文并生成结构化 LaTeX 报告和证明树。 | [`README`](skills/graph-theory-paper-reading/README.md) · [`SKILL`](skills/graph-theory-paper-reading/SKILL.md) |

## 安装

推荐方式是 AI 自动安装：让你的 coding agent 自己 clone 或更新仓库、读取 Skill 说明、安装入口并验证 discovery。

```text
请帮我安装这些 AI4Math Skills。

仓库：https://github.com/VeryMath/AI4Math-Paper-Reading.git
分支：main
Skill 路径：
- skills/research-primer
- skills/result-comparison
- skills/theorem-retrieval
- skills/paper-to-skill
- skills/math-paper-reading
- skills/after-ocr
- skills/graph-theory-paper-reading

请执行：
1. 本地 clone 或更新仓库。
2. 读取 README.md、SKILL.md、AGENTS.md（如果存在）以及每个目标 Skill 入口。
3. 如果当前环境支持本地 Skill discovery，把每个包含 SKILL.md 的目录链接到本地 skills 目录。
4. 如果某个 Skill 依赖相邻的共享支持目录，请保留这些 sibling 目录。
5. 验证安装后的 Skills 是否可被发现。
6. 告诉我安装路径、是否需要重启 agent，并给我一个测试 prompt。
```

Codex 风格本地 discovery 的手工 fallback：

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

如果你的 agent 使用别的本地 Skill 目录，把 `~/.codex/skills` 替换成对应配置路径。

## 快速开始

克隆仓库并选择技能包：

```bash
git clone https://github.com/VeryMath/AI4Math-Paper-Reading.git
cd AI4Math-Paper-Reading
```

如果目标是从论文中提取可复用技能，请从这里开始：

```text
skills/paper-to-skill/SKILL.md
```

如果目标是结构化精读论文，请从这里开始：

```text
skills/math-paper-reading/agent_router.md
```

OCR 审校或图论专项阅读从这里开始：

```text
skills/after-ocr/SKILL.md
skills/graph-theory-paper-reading/SKILL.md
```

## 仓库结构

[仓库入口](SKILL.md)按任务选择[技能包](skills/)。链接入口时保留完整仓库，在[版本清单](scripts/skill-version.json)中查看源文件和共享依赖。

包内 examples 只作为公开示例。由私有论文生成的报告、JSON、笔记和数据库不要提交，除非已经明确脱敏并适合公开发布。

## 验证

运行仓库测试和变更包自己的测试：

```bash
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s skills/after-ocr/tests -v
```

如果使用 Codex 本地 skill validator，请对每个变更包运行验证。

## 安全边界

不要提交私有论文、未公开笔记、带个人标注的本地数据库、API key、`.env` 文件或生成缓存。公开示例应尽量小、来源清楚，并确认可以再分发。


## Skill 版本检查规范

运行 `python3 scripts/check_skill_version.py --batch --offline` 查看本地版本。去掉 `--offline` 后，每个仓库只查询一次上游。
用 `python3 scripts/check_skill_version.py --report --base HEAD^1` 比较本地提交。仅修改目录时沿用原方法。检查程序、方法和依赖发生变更时分别核对。
[项目版本工具](https://github.com/VeryMath/AI4Math-MathTool)支持独立试用、项目版本固定和任务恢复。预览版需要明确选择。清单中的检查指令与运行结果分别记录。

使用 Co-Math 时，可在研究项目中运行 `co-math skill-source add --repo /path/to/this/checkout` 登记当前仓库，再用 `co-math suggest-skills --query "研究问题"` 查找方法。单个 Skill 也可独立使用。

Codex、OpenCode 及其他 Coding Agent 统一按照 `SKILL.md` 中的版本检查指令，在科研任务首次使用对应 Skill 时运行公共检查程序。无需安装 Skillshare、Agent 插件或配置原生 Hook。该规范依赖 Agent 执行指令，无法保证宿主强制触发检查；应以检查程序的返回结果为准。

保留完整 Git 仓库及原有链接安装方式。使用 Python 3.10+ 和 Git 运行 `scripts/check_skill_version.py`，传入 `--skill` 指定的绝对 SKILL.md 路径和 `--task-dir` 指定的任务记录目录（位于安装仓库之外）。检查仅获取 Git 对象，更新须经用户批准；任务期间固定版本。无 Git 历史的独立副本无法确认来源版本。修改 Skill 时在各根 README 增加日期和一句说明，CI 检查覆盖情况及更新记录。
