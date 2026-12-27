# 已知结果比较

[English](README.md) · [Agent 使用说明](SKILL.md) · [比较表](assets/comparison.md)

> 比较单位时间和任意终止时间的终点距离界。把时间积分换成时间平均时，请保留所有系数。

**来源范围。** 本例只比较[方法迁移说明中的终点界及算例](https://github.com/VeryMath/AI4Math-Paper-Reading/blob/54aa032b4ce78f827e35153428a49b3bb54d3f2d/skills/paper-to-skill/method-transfer.md#L7-L16)里确定性轨迹的两个命题。没有复查其引用的论文，也没有判断首创性。

任取 T>0。设 X、Y 是 [0,T] 上初值相同的绝对连续实值函数，且 v=X′−Y′ 平方可积。记 D=|X(T)−Y(T)|、E²=∫₀ᵀ |v|²dt、R²=E²/T。

| 命题 | 上界 | 推导 |
| --- | --- | --- |
| A，T=1 | D≤E | 对 v 的积分使用 Cauchy–Schwarz 不等式 |
| B，任意 T>0 | D≤√T E | 对 0≤s≤1 上的 X(Ts)、Y(Ts) 使用 A。速度差的平方积分为 ∫₀¹ T²v(Ts)²ds=T E²。反过来，在 B 中令 T=1 即得 A。 |
| C，时间平均 | D≤T R | 由 E=√T R 可双向代换。 |

三条命题等价。关键在于时间变换后的轨迹仍满足 A 的前提。若要求轨迹满足某个指定方程，需要再检查时间变换能否保留方程。若只沿同一条参考轨迹比较两个向量场，积分中的量已经改变，需要另证稳定性。

在本包目录运行以下命令。需要 Python 3.10+ 标准库。每个 `--segment` 后写正的持续时间和带符号的常数速度差。较早版本的 Python 可将负数写成小数，例如 `-0.2`，程序会精确读为 −1/5。

```bash
python3 scripts/endpoints.py --segment 4 1/5
python3 scripts/endpoints.py --segment 2 1/5 --segment 2 -0.2
```

第一次运行得到 D=4/5、E=2/5、R=1/5。两个修正后的上界都取等号。直接保留系数 1 会使两条界都失效。第二次的平方积分相同，两段位移抵消。一般情形由上表推导保证。
