"""Protect complete table-of-contents navigation in the living manuscript."""
import re
import unittest
from pathlib import Path


class ManuscriptPartNavigationTests(unittest.TestCase):
    def test_all_thematic_parts_have_distinct_contents_entries(self):
        root = Path(__file__).resolve().parents[3]
        source = (root / "manuscript/BGS_unified.tex").read_text()
        parts = re.findall(r"^\\part\*\{(.*)\}$", source, re.M)
        contents = re.findall(r"^\\addcontentsline\{toc\}\{part\}\{(.*)\}$", source, re.M)
        self.assertTrue(parts)
        shorthand = {
            2: "Arithmetic core", 3: "Cayley and magnetic maps",
            5: "Return laws I", 6: "Return laws II",
            7: "Floquet and resonance fields", 10: "Resonance rigidity",
            11: "Temporal resonance",
        }
        def contents_label(title):
            m = re.fullmatch(r"Chapter (\d+) --- .+ \(continuation (\d+)\)", title)
            if not m:
                return title
            chapter, continuation = map(int, m.groups())
            return f"Chapter {chapter} --- {shorthand[chapter]} (cont. {continuation})"
        self.assertEqual([contents_label(x) for x in parts], contents)
        self.assertEqual(len(parts), len(set(parts)))


if __name__ == "__main__":
    unittest.main()
