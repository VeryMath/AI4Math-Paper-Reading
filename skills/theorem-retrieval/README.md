# theorem-retrieval

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Find cond-dist-fact and decide if its statement permits arbitrary noncommutative groups.

The companion paper index points to a lemma assuming an abelian group. A general noncommutative application is unsupported. Check the lines returned against the TeX and the definition of conditional distance. A nonexistent label must produce no candidate. Python standard library only.

Run from this package in a full checkout.

```bash
python3 scripts/retrieve.py cond-dist-fact ../math-paper-reading/examples/gowers2024_marton_structure.json
```
