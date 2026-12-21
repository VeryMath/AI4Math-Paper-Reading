import json
from pathlib import Path
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
EXAMPLES = SKILLS / "math-paper-reading/examples"


class PfrDependenciesTests(unittest.TestCase):
    def test_direct_users(self):
        source = (EXAMPLES / "gowers2024_marton_structure.json").read_text(encoding="utf-8")
        nodes = {e["label"]: e for e in json.loads(source)["entities"]}
        self.assertEqual(len(nodes), 17)
        self.assertEqual(sum(len(e["dependencies"]) for e in nodes.values()), 18)
        for name, node in nodes.items():
            users = {n for n, other in nodes.items() if name in other["dependencies"]}
            self.assertEqual(set(node["cited_by"]), users, name)
            self.assertEqual(node["in_degree"], len(node["dependencies"]), name)
            self.assertEqual(node["out_degree"], len(users), name)
        target = nodes["Lemma cond-dist-fact"]
        self.assertEqual(target["dependencies"], [])
        self.assertEqual(set(target["cited_by"]), {"Lemma first-useful", "Lemma lem:abstract"})
        note = (EXAMPLES / "Gowers_PFR_证明路径_2026-05-15.md").read_text(encoding="utf-8")
        self.assertIn("Gowers_PFR_全局依赖图_2026-05-15.md", note)
        self.assertIn(f"入度为 {target['in_degree']}，出度为 {target['out_degree']}", note)
