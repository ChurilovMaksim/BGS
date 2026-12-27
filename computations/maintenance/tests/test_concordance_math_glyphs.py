"""The concordance must preserve distinct Greek constants in the registry's scope text."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from render_manuscript_scope import tex


class ConcordanceMathGlyphs(unittest.TestCase):
    def test_expansion_rate_and_order_bounds_remain_distinct(self):
        self.assertEqual(tex("λΛθΘ"),
                         r"\ensuremath{\lambda}\ensuremath{\Lambda}"
                         r"\ensuremath{\theta}\ensuremath{\Theta}")


if __name__ == "__main__":
    unittest.main()
