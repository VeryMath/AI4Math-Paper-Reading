# theorem-retrieval

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Find cond-dist-fact and decide if its statement permits arbitrary noncommutative groups.

The companion paper index points to a lemma assuming an abelian group. A general noncommutative application is unsupported. Check the lines returned against the TeX and the definition of conditional distance. A nonexistent label must produce no candidate. Python standard library only.

Run from this package in a full checkout.

```bash
python3 scripts/retrieve.py cond-dist-fact ../math-paper-reading/examples/gowers2024_marton_structure.json
```

## Portable evidence for another task

Use Python 3.10+ with the same structure index. The optional [notes](examples/gowers-notes.json) bind reviewed symbols, ranges and failure conditions to the SHA-256 of the TeX and its original labels. The index remains the sole source of the statement line numbers.

```bash
python3 scripts/retrieve.py --records --notes examples/gowers-notes.json cond-dist-fact ../math-paper-reading/examples/gowers2024_marton_structure.json
python3 scripts/retrieve.py --records --notes examples/gowers-notes.json de-prop ../math-paper-reading/examples/gowers2024_marton_structure.json
```

For `cond-dist-fact`, read lines 672–676, then the proof at 677–687 and the definition at 1063–1068. The conditioning weights are the product of the two marginals. Substituting a general joint law changes the quantity. An empty dependency list in this partial index leaves these definitions to check.

For `de-prop`, lines 292–299 fix the group, references and η=1/9. Lines 303–308 assume strictly positive distance. The four direct dependencies are cor-fibre, first-useful, second-useful and lem:abstract. The recorded paths to cond-dist-fact through first-useful and lem:abstract are indirect. Its location is exactly the one returned by the first command.

The `--records` output is a JSON list. Reuse the index, `id` and `source.locator` for each result. The source path is relative to that index. Query the locator to recover the same span or use `'*'` for every record. A shared `verymath-source-map-v1` from paper-to-skill can replace the structure index directly, without `--notes`. Queries also search symbols, ranges and failure conditions, so a match can identify a rejected use.

The record mode checks every local statement or map anchor, and rejects changed pinned source bytes, duplicate IDs, cycles and unknown internal references. It reports only indirect dependencies outside the direct set. Unresolved and external references remain separate. Missing annotations are null. The result keeps `applicability` at `unchecked` until a mathematical review.
