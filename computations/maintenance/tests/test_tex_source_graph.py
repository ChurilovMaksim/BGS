"""Cross-check the shared restricted literal TeX input graph."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from computations.maintenance import audit_manuscript_references as audit
from computations.maintenance import render_appendix_a as appendix
from computations.maintenance.build_unified_manuscript import inputs
from computations.maintenance.tex_source_graph import reachable_tex_paths


class SharedTexGraph(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name).resolve()
        self.m=self.root/'manuscript'
        self.m.mkdir()
        self.master=self.m/'BGS_unified.tex'

    def tearDown(self):
        self.tmp.cleanup()

    def appendix_paths(self):
        with patch.object(appendix,'ROOT',self.root), patch.object(appendix,'LOCATOR_EXCLUDE',set()):
            return appendix.reachable()

    def test_literal_forms_and_citations_share_exact_tree(self):
        self.master.write_text(
            '% \\input{not-a-file}\n'
            r'\include {a}\verb|\input{not-a-file}|'+'\n'
            r'\begin{verbatim}\input{not-a-file}\end{verbatim}\input{b}'+'\n'
            r'\\\input{bib}'+ '\n')
        (self.m/'a.tex').write_text(r'\label{a} \cite{Key}')
        (self.m/'b.tex').write_text(r'\ref{a}')
        (self.m/'bib.tex').write_text(r'\bibitem{Key} Entry')
        paths=[self.master,self.m/'a.tex',self.m/'b.tex',self.m/'bib.tex']
        self.assertEqual(reachable_tex_paths(self.root),paths)
        self.assertEqual(self.appendix_paths(),paths)
        self.assertEqual(set(inputs(self.root)),{str(x.relative_to(self.root)) for x in paths})
        report=audit.audit(self.root)
        self.assertEqual((report['visited_files'],report['labels'],report['references']),(4,1,1))
        self.assertEqual(report['errors'],[])
        self.assertEqual(report['unresolved_labels'],[])

    def test_unsupported_graph_fails_closed_in_each_consumer(self):
        for command in (r'\input a',r'\input{\macro}',r'\input{../outside}',r'\include{missing}'):
            with self.subTest(command=command):
                self.master.write_text(command)
                with self.assertRaises(ValueError):
                    inputs(self.root)
                with self.assertRaises(ValueError):
                    self.appendix_paths()
                self.assertTrue(audit.audit(self.root)['errors'])

    def test_duplicate_and_cyclic_graph_rejected(self):
        self.master.write_text(r'\input{a}\include{a}')
        (self.m/'a.tex').write_text('same')
        with self.assertRaisesRegex(ValueError,'included twice'):
            inputs(self.root)
        self.assertTrue(any('included twice' in e for e in audit.audit(self.root)['errors']))
        self.master.write_text(r'\input{a}')
        (self.m/'a.tex').write_text(r'\include{BGS_unified}')
        with self.assertRaisesRegex(ValueError,'Cyclic'):
            inputs(self.root)
        self.assertTrue(any('Cyclic' in e for e in audit.audit(self.root)['errors']))


if __name__=='__main__':
    unittest.main()
