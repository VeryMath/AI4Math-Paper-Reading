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
