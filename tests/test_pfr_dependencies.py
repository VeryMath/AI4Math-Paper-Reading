from graphlib import TopologicalSorter
import json
from pathlib import Path
import unittest


EXAMPLES = Path(__file__).resolve().parents[1] / "skills/math-paper-reading/examples"
INDEX = json.loads((EXAMPLES / "gowers2024_marton_structure.json").read_bytes())


class SelectedResults(unittest.TestCase):
    def test_statements_match_local_paper(self):
        source = (EXAMPLES / INDEX["paper"]["source_file"]).read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(INDEX["entities"]), 17)
        self.assertTrue(INDEX["merge_status"].startswith("partial:"))
        for entry in INDEX["entities"]:
            with self.subTest(label=entry["label"]):
                start, end = map(int, entry["location"]["source_lines"].split("–"))
                self.assertTrue(1 <= start <= end <= len(source))
                span = " ".join(source[start-1:end])
                # 只消除换行和空白，保留所有数学符号。
                self.assertTrue(entry["statement"].strip())
                self.assertIn("".join(entry["statement"].split()), "".join(span.split()))

    def test_prerequisites_and_reverse_citations_agree(self):
        entries = {row["label"]:row for row in INDEX["entities"]}
        self.assertEqual(len(entries), len(INDEX["entities"]))
        graph = {name: row["dependencies"] for name, row in entries.items()}
        ordered = list(TopologicalSorter(graph).static_order())
        self.assertEqual(set(ordered), set(entries))
        for name, row in entries.items():
            dependents = {key for key, dependencies in graph.items() if name in dependencies}
            self.assertEqual(dependents, set(row["cited_by"]))
            self.assertEqual(len(set(row["dependencies"])), row["in_degree"])
            self.assertEqual(len(dependents), row["out_degree"])
        chain = ["Lemma cond-dist-fact", "Lemma first-useful", "Lemma second-useful",
                 "Proposition de-prop", "Theorem pfr-entropy", "Theorem 1 (pfr)"]
        for prerequisite, conclusion in zip(chain, chain[1:]):
            self.assertIn(prerequisite, graph[conclusion])
            self.assertLess(ordered.index(prerequisite), ordered.index(conclusion))
