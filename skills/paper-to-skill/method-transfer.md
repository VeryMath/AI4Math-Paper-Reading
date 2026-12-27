# Transfer a method to a new problem

1. Fix a source span and a precise target. For each source hypothesis record its target counterpart, evidence or a failing example. Track spaces, quantifiers, measures and constants.
2. Reproduce the critical inequality. Mark the first operation that needs a new argument. Give the corrected bound with its conditions.
3. Test equality and a failing shortcut. Deliver a source map, transferred steps, open obligations and verdict. Keep the original card unchanged.

> Can the endpoint estimate on [0,1] be used on [0,T] with the same constant?

Audit the [ODE card](examples/auto_research_trial/synthesized_skills/merged_skill_cards/ode_flow_stability_to_wasserstein_error.yaml) against its two cited papers. For absolutely continuous trajectories with common initial data, Cauchy–Schwarz gives
`|X(T)−Y(T)| ≤ √T ‖X'−Y'‖₂` for the unnormalized time integral. With time averaging the factor is T. A field mismatch along one trajectory additionally needs a stability bound.

> 将单位时间上的误差界迁移到 T=4。分别检查积分与平均两种误差定义。

取 X(t)=0、Y(t)=0.2t。终点差为 0.8，速度差的积分二范数为 0.4，均方根为 0.2。两种定义对应的系数分别为 2 和 4。若只测量一条轨迹上的向量场差，还需验证稳定性条件。见[推导与失败案例](examples/auto_research_trial/flow_stability_validation.md)。

```bash
python3 examples/auto_research_trial/flow_stability_check.py
```

## Shared source records

Use a single [source map](examples/auto_research_trial/source-map.json) for the
paper, retrieval notes and card. The two full Markdown sources stay in place.
In a full checkout, run these commands from this package with Python 3.10+.

```bash
python3 ../theorem-retrieval/scripts/retrieve.py --records unit-bound examples/auto_research_trial/source-map.json
python3 ../theorem-retrieval/scripts/retrieve.py --records flow-discrepancy examples/auto_research_trial/source-map.json
```

| Record | Source operation | Transfer check |
| --- | --- | --- |
| unit-bound | Theorem 1, time 1, approximate flow Y and exact flow Z | Map Z to the target X. Under the time change t=Ts the integral squared error gains a factor T. |
| jacobian-proof | Differentiate the approximate flow and use Proposition 2 | The generic X in Proposition 2 becomes Y in this application. A nondifferentiable drift can prevent this step. |
| flow-discrepancy | Estimate the path discrepancy R with Lemma C.6 | Here X is exact and X-hat is approximate. Keep the exponential dependence on elapsed time. |
| clipped-objective | The training loss averages over a clipped time interval | A mean squared error needs its time factor restored before substitution in an integral estimate. |

For the trajectory question above the velocities are taken on their own paths.
If only the field difference at X is known, insert and subtract w(X,t).
The remaining term w(X,t)−w(Y,t) needs spatial stability. For example, with
an integrable Lipschitz envelope L and common starts, the integral Gronwall
argument in [the derivation](examples/auto_research_trial/flow_stability_validation.md)
gives the factor √T exp(∫₀ᵀ L) for the integral norm or T exp(∫₀ᵀ L) for RMS.
Those factors follow from the new argument. They are not quoted source constants.

## Recording a transfer

1. Put the map in a directory containing the preserved source files or their subdirectories. Use `format` equal to `verymath-source-map-v1` and state the reviewed `scope`. In `sources`, record each file once with its relative path and SHA-256 over the original bytes. Use the full source even if the extraction concerns one lemma.
2. Give each step a stable `id`, source ID, label, one-based inclusive line numbers and a literal anchor in that span. Keep the original `source_context`, `symbol_map`, `parameter_ranges` and `failure_conditions` separate from the excerpt. Mark any unverified conditions explicitly. Include only immediate record IDs in `direct_dependencies`. Keep unverified links and outside citations in `uncertain_dependencies` and `external_refs`.
3. Query an ID or its exact `source.locator`. Use `'*'` to check all records. Inspect the original proof and each returned dependency location. The checker verifies file digests, ranges and anchors and derives the indirect links. The mathematical annotations require separate review.
4. Add the record link to the new card while retaining its original line fields. If the checker is absent, review the cited text directly and state which machine checks remain unavailable. A changed source requires renewed inspection before updating the saved locator.

For example, a new transfer card can point to the unit-time statement as follows.

```yaml
source_records:
  - index: examples/auto_research_trial/source-map.json
    id: unit-bound
    locator: "sha256:50d004187c19e69cd716c1beba48b26df9616e4ccbedb9427ac4acf3ee860d91#L113-L117"
```

## 原文与迁移条件

原文索引由论文提取和定理检索共同使用。第一条查询返回单位时间定理及其直接依赖，沿证明可以找到间接使用的 Proposition 2。该命题中的 X 在应用时对应近似流 Y。第二条查询返回另一篇论文中的误差传播步骤，其中 X 表示精确轨迹。合并前需要逐篇核对符号所指的对象。

如果只知道同一条精确轨迹上的向量场差，先加减 w(X,t)，剩余的 w(X,t)−w(Y,t) 需要空间稳定性控制。若共同初值和可积的 Lipschitz 上界 L 成立，积分 Gronwall 推导给出积分二范数的系数 √T exp(∫₀ᵀ L)，时间均方根的系数是 T exp(∫₀ᵀ L)。这两条界来自单独推导。原命题的单位时间常数不能直接用于 T=4。

新卡片保留原文文件和行号，同时记录索引、记录编号和包含文件摘要的定位值。原文变化、参数范围扩大或证明步骤改变时重新检查。查询结果中的 `unchecked` 表示尚未判断新问题能否使用这条结果。
