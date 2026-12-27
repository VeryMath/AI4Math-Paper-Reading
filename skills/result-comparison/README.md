# Result comparison

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [Blank sheet](assets/comparison.md)

> Compare the unit-time endpoint bound with its version at any final time. Keep every factor when switching to an average.

**Scope.** The source is the [method-transfer note, endpoint question and example](https://github.com/VeryMath/AI4Math-Paper-Reading/blob/54aa032b4ce78f827e35153428a49b3bb54d3f2d/skills/paper-to-skill/method-transfer.md#L7-L16). The argument below compares the deterministic path statements in that note. It makes no priority claim and does not audit the cited papers.

Take any T>0 and any absolutely continuous real paths X,Y on [0,T] starting together with v=X′−Y′ square integrable. Let D=|X(T)−Y(T)|, E²=∫₀ᵀ |v|²dt, R²=E²/T.

| Statement | Bound | Connection |
| --- | --- | --- |
| A, T=1 | D≤E | Cauchy–Schwarz applied to the integral of v |
| B, every T>0 | D≤√T E | Apply A to X(Ts),Y(Ts) for 0≤s≤1. The squared norm becomes ∫₀¹ T²v(Ts)²ds=T E². Conversely set T=1 in B. |
| C, time average | D≤T R | Substitute E=√T R in either direction. |

The two rescaled statements are equivalent to the unit-time result because this class is closed under the time substitution. A restricted differential equation might require a separate invariance proof. Comparing two fields at the same reference path changes the integrand and requires a stability argument.

Run in this package with Python 3.10+ and the standard library. Repeat `--segment` to give positive rational durations and signed constant velocity differences. For negative values use a decimal such as `-0.2` on older Python versions. The program reads this exactly as −1/5.

```bash
python3 scripts/endpoints.py --segment 4 1/5
python3 scripts/endpoints.py --segment 2 1/5 --segment 2 -0.2
```

The first run has D=4/5, E=2/5 and R=1/5. Both corrected bounds are sharp. Keeping coefficient 1 fails for both norms. In the second run the endpoint displacement cancels with the same energy. Neither test alone proves the general bound.
