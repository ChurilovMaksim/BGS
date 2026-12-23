"""Registry-driven landing page integrity, without modifying the repository."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "render_status.py"
SPEC = importlib.util.spec_from_file_location("render_status_under_test", SCRIPT)
R = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(R)

class ReadmeSnapshot(unittest.TestCase):
    def test_both_languages_follow_registry_without_overwriting_prose(self):
        rows = R.registry_rows()
        trace = [x for x in rows if R.area_of(x["id"]) == "TRACE"]
        for ru in (False, True):
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / "README.md"
                p.write_text("before\n" + R.README_BEGIN + "\nold\n" + R.README_END + "\nafter\n")
                result = R.render_readme(p, ru)
                self.assertTrue(result.startswith("before\n" + R.README_BEGIN))
                self.assertTrue(result.endswith(R.README_END + "\nafter\n"))
                self.assertIn(f"**{len(rows)} ", result)
                self.assertIn(trace[-1]["id"], result)
                for row in trace[-16:]:
                    self.assertIn(f"[{row['id']}]({row['source']})", result)
                p.write_text(result)
                self.assertEqual(R.render_readme(p, ru), result)

    def test_markers_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "README.md"
            p.write_text("no markers")
            with self.assertRaises(SystemExit):
                R.render_readme(p, False)
            p.write_text(R.README_BEGIN + "\n" + R.README_BEGIN + "\n" + R.README_END)
            with self.assertRaises(SystemExit):
                R.render_readme(p, False)

if __name__ == "__main__":
    unittest.main()
