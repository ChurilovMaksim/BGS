"""The manuscript historical receipt table is derived from the exact index."""
import json
from pathlib import Path
import tempfile
import unittest
from computations.maintenance import render_status as R

class ManuscriptHistoryNavigationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "README.md"
        self.text = "before\n" + R.HISTORY_BEGIN + "\nold\n" + R.HISTORY_END + "\nafter\n"
        self.rows = [{"label": f"edition_{i}", "page_count": i+100, "commit": f"{i:040x}"} for i in range(1,11)]
        self.index = {"schema": "bgs-manuscript-artifact-history-v1",
                      "verified_public_branch_baseline": self.rows[-1]["commit"],
                      "snapshots": self.rows}
    def tearDown(self):
        self.tmp.cleanup()
    def render(self, text=None):
        (self.path.parent / "artifact_history.json").write_text(json.dumps(self.index))
        return R.render_manuscript_history(self.path, self.text if text is None else text)
    def test_latest_eight_and_immutable_links(self):
        out = self.render()
        self.assertIn("Latest 8 of 10", out)
        self.assertNotIn("| edition 1 |", out)
        self.assertNotIn("| edition 2 |", out)
        for row in self.rows[-8:]:
            self.assertIn("/blob/" + row["commit"] + "/manuscript/current_snapshot.json", out)
        self.assertLess(out.index("| edition 10 |"), out.index("| edition 3 |"))
        self.assertTrue(out.startswith("before\n"))
        self.assertTrue(out.endswith("\nafter\n"))
        self.assertEqual(self.render(out), out)
    def test_reject_stale_or_malformed_index(self):
        self.rows[-1]["commit"] = self.rows[0]["commit"]
        with self.assertRaises(ValueError): self.render()
        self.rows[-1]["commit"] = "a"*40
        self.rows[-1]["page_count"] = True
        with self.assertRaises(ValueError): self.render()
        self.rows[-1]["page_count"] = 101
        self.rows[-1]["label"] = "bad|label"
        with self.assertRaises(ValueError): self.render()
    def test_reject_bad_markers(self):
        with self.assertRaises(SystemExit): self.render("no markers")
        with self.assertRaises(SystemExit): self.render(self.text + R.HISTORY_BEGIN)

if __name__ == "__main__":
    unittest.main()
