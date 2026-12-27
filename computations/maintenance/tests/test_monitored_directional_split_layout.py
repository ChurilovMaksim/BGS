"""Keep both hypothesis columns of the registered TRACE1839 display intact and compilable."""
from hashlib import sha256
from pathlib import Path
import unittest

class DirectionalSplitLayout(unittest.TestCase):
    def test_scoped_multicolumn_layout_and_unchanged_formula(self):
        path=Path(__file__).resolve().parents[3] / "manuscript/unified_sections/fixed_map_frontier.tex"
        text=path.read_text();i=text.index("Here is a matching finite lower mechanism.")
        prefix=r"\begingroup\let\split\aligned\let\endsplit\endaligned "
        q=text.index(r"\[\begin{split}",i);s=text.index(r"\tag{4}\]",q)+len(r"\tag{4}\]")
        self.assertEqual(text[q-len(prefix):q],prefix)
        self.assertTrue(text[s:].startswith(r"\endgroup{}"))
        body=text[q:s];self.assertEqual(body.count("&&"),2)
        self.assertEqual(sha256(body.encode()).hexdigest(),"ae4350ab8a3f16458d119d0a70bac353ee5a9ee5312447faa7daf267676bc5c9")

if __name__=="__main__":unittest.main()
