# theorem-retrieval

[English](README.md) · [执行说明](SKILL.md)

> 查找 cond-dist-fact，判断能否直接用于任意非交换群。

原文要求交换群，不能直接推广。核对返回的 TeX 原文位置及条件距离定义。若查找的标签不存在，应报告没有匹配项。仅需 Python 标准库。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/retrieve.py cond-dist-fact ../math-paper-reading/examples/gowers2024_marton_structure.json
```

## 供下一项研究复用的原文记录

使用 Python 3.10+ 和同一份结构索引。[补充说明](examples/gowers-notes.json)通过 TeX 文件的 SHA-256 和原始标签保存已核对的符号、参数范围和失效条件。定理行号仍由原索引提供。

```bash
python3 scripts/retrieve.py --records --notes examples/gowers-notes.json cond-dist-fact ../math-paper-reading/examples/gowers2024_marton_structure.json
python3 scripts/retrieve.py --records --notes examples/gowers-notes.json de-prop ../math-paper-reading/examples/gowers2024_marton_structure.json
```

对 `cond-dist-fact`，先读第 672 至 676 行，再看第 677 至 687 行的证明以及第 1063 至 1068 行的定义。条件距离使用两个边缘分布的乘积作为权重。改用一般联合分布会改变计算对象。这份局部索引中的依赖表为空，定义仍需核对。

对 `de-prop`，第 292 至 299 行固定群、参考变量和 η=1/9。第 303 至 308 行要求距离严格为正。四条直接依赖为 cor-fibre、first-useful、second-useful 和 lem:abstract。通过 first-useful 和 lem:abstract 使用的 cond-dist-fact 属于间接依赖，其位置与第一条查询返回的位置相同。

`--records` 输出 JSON 列表。下一项研究可以复用索引、`id` 和 `source.locator`。原文路径相对于索引所在目录。按定位值可查回同一处原文，使用 `'*'` 可查全部记录。也可以直接传入 paper-to-skill 的 `verymath-source-map-v1` 索引，此时无需提供 `--notes`。查询范围还包括符号、参数和失效条件，因此命中记录也可能说明某种用法不可行。

记录模式核查全部本地陈述或原文片段。已固定摘要的原文发生变化、编号重复、依赖成环或内部引用缺失时，程序会报错。间接依赖只列出直接依赖以外的项目。未核实的引用和外部引用单独保留。缺少的补充信息记为 null。数学适用性仍标记为 `unchecked`，需要另行判断。
