"""Registry-driven landing page integrity, without modifying the repository."""
import importlib.util
import hashlib
import json
from unittest.mock import patch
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

    def test_manuscript_receipt_detects_changed_pdf_and_source(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            m = root / "manuscript"
            m.mkdir()
            readme = m / "README.md"
            readme.write_text(R.MANUSCRIPT_BEGIN + "\nold\n" + R.MANUSCRIPT_END)
            pdf = m / "BGS_unified.pdf"
            tex = m / "BGS_unified.tex"
            pdf.write_bytes(b"checked PDF bytes")
            tex.write_text("verified TeX content")
            def digest(p):
                return hashlib.sha256(p.read_bytes()).hexdigest()
            receipt = {"status": "PASS", "sources_unchanged": True,
                       "forbidden_warnings": [], "pdf_sha256": digest(pdf),
                       "pdf_bytes": pdf.stat().st_size, "page_count": 737,
                       "started_utc": "2026-12-23T12:00:00Z", "engine": "test engine",
                       "source_sha256": {"manuscript/BGS_unified.tex": digest(tex)}}
            (m / "current_snapshot.json").write_text(json.dumps(receipt))
            with patch.object(R, "ROOT", root):
                result = R.render_manuscript_readme(readme)
                self.assertIn("**737 pages**", result)
                self.assertIn("input hashes match", result)
                tex.write_text("changed TeX content")
                self.assertIn("TeX inputs have changed", R.render_manuscript_readme(readme))
                pdf.write_bytes(b"changed PDF bytes")
                result = R.render_manuscript_readme(readme)
                self.assertNotIn("737 pages", result)
                self.assertIn("does not match the stored build receipt", result)

if __name__ == "__main__":
    unittest.main()
