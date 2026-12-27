from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
import sys
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
RETRIEVAL = SKILLS / "theorem-retrieval"
SCRIPT = RETRIEVAL / "scripts/retrieve.py"
TRIAL = SKILLS / "paper-to-skill/examples/auto_research_trial"
FLOW = TRIAL / "source-map.json"
GOWERS = SKILLS / "math-paper-reading/examples/gowers2024_marton_structure.json"
NOTES = RETRIEVAL / "examples/gowers-notes.json"
API = runpy.run_path(str(SCRIPT))
search = API["search"]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


class SourceMapTests(unittest.TestCase):
    def test_original_location_roundtrip(self):
        rows = search("*", [FLOW], records=True)
        self.assertEqual(len(rows), len(read(FLOW)["records"]))
        self.assertEqual(len({row["source"]["sha256"] for row in rows}), 2)
        for row in rows:
            source = row["source"]
            paper = TRIAL / source["file"]
            self.assertEqual(source["sha256"], sha256(paper.read_bytes()).hexdigest())
            lines = paper.read_text(encoding="utf-8").splitlines()
            exact = "\n".join(lines[source["start_line"] - 1:source["end_line"]])
            self.assertEqual(row["excerpt"], exact)
            self.assertEqual(search(source["locator"], [FLOW], records=True), [row])
            self.assertEqual(row["applicability"], "unchecked")
            self.assertTrue(row["symbol_map"] and row["parameter_ranges"] and row["failure_conditions"])

    def test_unit_time_and_proof_dependency(self):
        unit, = search("unit-bound", [FLOW], records=True)
        self.assertIn("under Assumptions 1-3", unit["excerpt"])
        self.assertEqual(unit["source"]["start_line"], 113)
        self.assertIn("T = 1", unit["parameter_ranges"])
        self.assertIn("jacobian-proof", unit["direct_dependencies"])
        self.assertEqual(unit["indirect_dependencies"], ["variation"])
        proposition, = search(unit["dependency_locations"]["variation"]["locator"], [FLOW], records=True)
        self.assertIn("Proposition 2 (Alekseev-Grobner)", proposition["excerpt"])
        self.assertEqual(proposition["symbol_map"]["X"], "approximate flow map")
        coupling = search("coupling", [FLOW], records=True)[0]
        self.assertEqual(coupling["symbol_map"]["X_t"], "exact trajectory X(t)")
        flow, = search("flow-discrepancy", [FLOW], records=True)
        self.assertEqual(flow["dependency_locations"]["coupling"], coupling["source"])
        self.assertIn("gronwall", flow["direct_dependencies"])
        self.assertTrue(flow["uncertain_dependencies"])
        # 原论文的单位时间系数用于 T=4 时会低估常速度差产生的终点距离。
        velocity = Fraction(1, 5)
        distance = 4 * velocity
        integral_squared = 4 * velocity**2
        self.assertGreater(distance**2, integral_squared)
        self.assertEqual(distance**2, 4 * integral_squared)

    def test_index_annotation_and_transitive_reference(self):
        args = [sys.executable, str(SCRIPT), "--records", "--notes", str(NOTES), "de-prop", str(GOWERS)]
        response = subprocess.run(args, capture_output=True, text=True, check=True)
        proposition, = json.loads(response.stdout)
        self.assertIn("eta = 1/9", proposition["parameter_ranges"])
        self.assertIn("X_1^0,X_2^0", proposition["symbol_map"])
        self.assertEqual(set(proposition["direct_dependencies"]), {
            "Corollary cor-fibre", "Lemma first-useful", "Lemma second-useful", "Lemma lem:abstract",
        })
        lemma, = search("cond-dist-fact", [GOWERS], records=True, notes=read(NOTES))
        self.assertIn(lemma["id"], proposition["indirect_dependencies"])
        self.assertEqual(proposition["dependency_locations"][lemma["id"]], lemma["source"])
        self.assertIn("some abelian group", lemma["excerpt"])
        self.assertIn(lemma["anchor"], lemma["excerpt"])
        self.assertIn("noncommutative", lemma["failure_conditions"][0])
        self.assertEqual((lemma["source"]["start_line"], lemma["source"]["end_line"]), (672, 676))
        self.assertIsNone(search("cond-dist-fact", [GOWERS], records=True)[0]["symbol_map"])
        self.assertFalse(search("noncommutative cond-dist-fact", [GOWERS]))
        self.assertEqual(search("not-an-indexed-lemma", [GOWERS], records=True), [])

    def test_reject_revision_and_range_conflicts(self):
        original = read(FLOW)
        papers = list(original["sources"].values())
        papers[0]["sha256"] = papers[1]["sha256"]
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            API["transfer_records"](original, TRIAL, "*")
        changed = read(FLOW)
        changed["records"][0]["start_line"] = 0
        with self.assertRaisesRegex(ValueError, "Out-of-range"):
            API["transfer_records"](changed, TRIAL, "*")
        changed = read(FLOW)
        changed["records"][0]["anchor"] = changed["records"][-1]["anchor"]
        with self.assertRaisesRegex(ValueError, "anchor absent"):
            API["transfer_records"](changed, TRIAL, "*")
        moved = read(GOWERS)
        moved["entities"][0]["location"] = moved["entities"][1]["location"]
        with self.assertRaisesRegex(ValueError, "statement does not match"):
            API["transfer_records"](moved, GOWERS.parent, "*")

    def test_reject_bad_graph_and_foreign_notes(self):
        changed = read(FLOW)
        changed["records"][0]["direct_dependencies"] = [changed["records"][0]["id"]]
        with self.assertRaises(ValueError):
            API["transfer_records"](changed, TRIAL, "*")
        changed = read(FLOW)
        changed["records"].pop()
        changed["records"][0]["direct_dependencies"] = ["unit-bound"]
        with self.assertRaisesRegex(ValueError, "unresolved dependency"):
            API["transfer_records"](changed, TRIAL, "*")
        notes = read(NOTES)
        notes["source_sha256"] = read(FLOW)["sources"]["uqQPyWFDhY"]["sha256"]
        with self.assertRaisesRegex(ValueError, "different source revision"):
            search("de-prop", [GOWERS], records=True, notes=notes)
        notes = read(NOTES)
        notes["records"]["Proposition de-prop"]["start_line"] = 292
        with self.assertRaisesRegex(ValueError, "notes may only provide"):
            search("de-prop", [GOWERS], records=True, notes=notes)
        notes = read(NOTES)
        notes["records"]["Proposition de-prop"] = notes["records"]["Lemma cond-dist-fact"]
        with self.assertRaisesRegex(ValueError, "annotation anchor absent"):
            search("de-prop", [GOWERS], records=True, notes=notes)
