from fractions import Fraction
from pathlib import Path
import runpy
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
powers = runpy.run_path(str(SKILLS / "research-primer/scripts/powers.py"))["powers"]
endpoint = runpy.run_path(str(SKILLS / "result-comparison/scripts/endpoints.py"))["endpoint_checks"]


class PowerTests(unittest.TestCase):
    def test_strict_threshold_and_moving_witness(self):
        for a, epsilon in [(Fraction(1, 2), Fraction(1, 8)), (Fraction(9, 10), Fraction(1, 3))]:
            for n in [1, 3, 4, 100]:
                result = powers(n, a, epsilon)
                start = result["first_strict_N_on_closed_subinterval"]
                self.assertGreaterEqual(a ** (start - 1), epsilon)
                self.assertLess(a ** start, epsilon)
                self.assertEqual(result["strict_bound_at_n"], n >= start)
                x = Fraction(result["moving_x"])
                self.assertLess(x, 1)
                self.assertGreater(x**n, epsilon)

    def test_endpoints_and_budget(self):
        for a in (Fraction(0), Fraction(1), Fraction(99999, 100000)):
            with self.assertRaises(ValueError):
                powers(1, a, Fraction(1, 2))


class EndpointTests(unittest.TestCase):
    def test_sharpness_and_unit_factor(self):
        for time in [Fraction(1, 3), Fraction(1), Fraction(4)]:
            check = endpoint([(time, Fraction(1, 5))])
            self.assertTrue(check["attains_bound"])
            self.assertEqual(check["corrected_bound_squared"], str((time / 5) ** 2))
            self.assertEqual(check["violates_unit_factor_integral"], time > 1)
            self.assertEqual(check["violates_unit_factor_RMS"], time > 1)

    def test_cancellation(self):
        check = endpoint([(Fraction(2), Fraction(1, 5)), (Fraction(2), Fraction(-1, 5))])
        self.assertEqual(check["distance"], "0")
        self.assertEqual(check["integral_L2_squared"], "4/25")
        self.assertEqual(check["RMS_squared"], "1/25")
        self.assertFalse(check["attains_bound"])

    def test_invalid_time(self):
        for segments in [[], [(Fraction(0), Fraction(1))], [(Fraction(-1), Fraction(0))]]:
            with self.assertRaises(ValueError):
                endpoint(segments)
