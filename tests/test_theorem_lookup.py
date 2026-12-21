from pathlib import Path
import runpy
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"


class RetrievalTests(unittest.TestCase):
    def test_source_lines(self):
        search = runpy.run_path(str(SKILLS / "theorem-retrieval/scripts/retrieve.py"))["search"]
        index = SKILLS / "math-paper-reading/examples/gowers2024_marton_structure.json"
        first = search("cond-dist-fact", [index])[0]
        self.assertTrue(first["text_matches"])
        self.assertIn("abelian group", first["excerpt"])
        self.assertEqual(first["applicability"], "unchecked")
        self.assertEqual(search("noncommutative cond-dist-fact", [index]), [])

    def test_transfer(self):
        path = SKILLS / "paper-to-skill/examples/auto_research_trial/flow_stability_check.py"
        check = runpy.run_path(str(path), run_name="__main__")
        self.assertEqual(check["kernel_factor"](0, 4), 2)
