"""The concordance must preserve distinct mathematical constants and rank subscripts in the registry's scope text."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from render_manuscript_scope import tex


class ConcordanceMathGlyphs(unittest.TestCase):
    def test_exact_finite_rank_subscript(self):
        self.assertEqual(tex("K₀"), r"K\ensuremath{{}_0}")

    def test_positive_part_superscript(self):
        self.assertEqual(tex("log₂⁺"), r"log\ensuremath{{}_2}\ensuremath{{}^{+}}")

    def test_expansion_rate_and_order_bounds_remain_distinct(self):
        self.assertEqual(tex("λΛθΘ"),
                         r"\ensuremath{\lambda}\ensuremath{\Lambda}"
                         r"\ensuremath{\theta}\ensuremath{\Theta}")


    def test_uppercase_psi_and_nary_sum(self):
        self.assertEqual(tex("Ψ∑"),
                         r"\ensuremath{\Psi}\ensuremath{\sum}")


if __name__ == "__main__":
    unittest.main()
