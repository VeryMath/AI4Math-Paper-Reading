# Research primer

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> I know geometric sequences. Is a limit of continuous functions continuous? Give me a test I can do by hand.

Start with powers, then compare thresholds, then read [§2 on continuity](references/uniform-limits.md#2-continuity-at-one-point). Check why the same index must control the error at two points.

For xⁿ on [0,1], every term is continuous. The limit is 0 below 1 and 1 at 1, so continuity fails at 1. Pointwise convergence lets the threshold depend on x. Uniform convergence uses one threshold over the domain for each tolerance and preserves continuity. On [0,1) the limit is the continuous zero function even though the supremum error stays 1. On [0,a] with 0<a<1 the maximum error aⁿ tends to zero.

**Exercise.** For a=1/2, find the first positive N giving errors strictly below 1/8 for all n≥N. Does that N work on [0,1)?

**Hint.** Check equality at n=3. For the second interval try a point near 1.

**Check.** N=4 because 1/8 equals the tolerance and 1/16 is smaller. At n=4, x=57/64 has error at least 9/16 on [0,1). The [moving witness in §3](references/uniform-limits.md#3-a-moving-witness) explains why no N works there.

Run from this package with Python 3.10+ and the standard library. Use rational inputs in (0,1). The script checks n and searches for N up to 10,000.

```bash
python3 scripts/powers.py --n 4 --a 1/2 --epsilon 1/8
```
