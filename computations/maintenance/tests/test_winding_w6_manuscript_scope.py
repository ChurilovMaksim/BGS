"""Neither an arbitrary file nor a dangling ID substitutes for an in-article anchor."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'computations/verification'))
import scientific_registry_audit as audit

class WindingW6ManuscriptScope(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.old=self.root/audit.FRONTIER_TEX;self.child=self.root/audit.WINDING_W6_TEX
        self.master=self.root/'manuscript/BGS_unified.tex'
        self.old.parent.mkdir(parents=True)
        self.old.write_text('BGS-TRACE-2134\n')
        self.child.write_text('BGS-TRACE-2135\n')
        self.oldlink=r'\input{unified_sections/fixed_map_frontier.tex}'
        self.newlink=r'\input{unified_sections/winding_w6_2135_2140.tex}'
        self.master.write_text(self.oldlink+'\n'+self.newlink+'\n')
    def check(self, key, path):
        with patch.object(audit,'ROOT',self.root):
            audit.audit_recent_frontier({'BGS-TRACE-'+str(key):{'state':'proved','manuscript':[path]}})
    def test_exact_and_legacy_paths(self):
        self.check(2134,audit.FRONTIER_TEX);self.check(2135,audit.WINDING_W6_TEX)
    def test_wrong_registered_chapter(self):
        with self.assertRaises(SystemExit): self.check(2135,audit.FRONTIER_TEX)
    def test_comment_missing_or_wrong_anchor(self):
        for content in ['% BGS-TRACE-2135\n','BGS-TRACE-2136\n','']:
            with self.subTest(content=content),self.assertRaises(SystemExit):
                self.child.write_text(content);self.check(2135,audit.WINDING_W6_TEX)
    def test_missing_reordered_commented_or_duplicate_include(self):
        for text in [self.oldlink,self.newlink+'\n'+self.oldlink,self.oldlink+'\n%'+self.newlink,self.oldlink+'\n'+self.newlink+'\n'+self.newlink]:
            with self.subTest(text=text),self.assertRaises(SystemExit):
                self.master.write_text(text);self.check(2135,audit.WINDING_W6_TEX)
    def test_old_ids_cannot_be_routed_to_new_chapter(self):
        self.child.write_text('BGS-TRACE-2134\n')
        with self.assertRaises(SystemExit): self.check(2134,audit.WINDING_W6_TEX)
    def test_unrelated_future_ids_still_need_old_guard(self):
        self.child.write_text('BGS-TRACE-2141\n')
        with self.assertRaises(SystemExit): self.check(2141,audit.WINDING_W6_TEX)

if __name__=='__main__': unittest.main()
