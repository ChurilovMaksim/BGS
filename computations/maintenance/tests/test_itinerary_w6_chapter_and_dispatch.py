"""Preserve all old chapter guards; require the true new W6 article link and CI dispatch."""
from pathlib import Path
import json
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

class ItineraryScope(unittest.TestCase):
    def test_links_and_scoped_negatives(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX]
            paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
            for p,k in zip(paths,[2134,2137,2142]):p.write_text('BGS-TRACE-'+str(k)+'\n')
            links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names]
            master=root/'manuscript/BGS_unified.tex'
            def invoke():
                with patch.object(audit,'ROOT',root):
                    audit.audit_recent_frontier({'BGS-TRACE-2142':{'state':'proved','manuscript':[names[-1]]}})
            master.write_text('\n'.join(links)+'\n');invoke()
            for v in [links[:2],links+[links[-1]],links[::-1],['%'+links[0],links[1],links[2]],[links[0],links[1],'%'+links[2]]]:
                master.write_text('\n'.join(v)+'\n')
                with self.subTest(v=v),self.assertRaises(SystemExit):invoke()
            master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2142\n')
            with self.assertRaises(SystemExit):invoke()
    def test_exact_native_itinerary_sources_dispatched(self):
        path=ROOT/'evidence/research/grothendieck_2141_2144_20261229/MANIFEST.json'
        sources=json.loads(path.read_text())['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
        vs=[]
        for k,g in sources.items():
            direct=[q['path'] for q in g['verifiers']]
            self.assertEqual(direct,r['BGS-TRACE-'+k]['verifiers']);vs+=direct
            for source in direct:self.assertTrue(is_root_python_check(ROOT/source),source)
        self.assertEqual(len(set(vs)),9)
if __name__=='__main__':unittest.main()
