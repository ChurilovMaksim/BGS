"""Bind all new finite sources to genuine public dispatch and exact proved scope."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import assertion_policy
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/grothendieck_2158_2162_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class SwitchingScope(unittest.TestCase):
    def test_exact_chapter_chain_and_negatives(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX]
            paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
            for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161]):p.write_text('BGS-TRACE-'+str(k)+'\n')
            links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names]
            master=root/'manuscript/BGS_unified.tex'
            def invoke():
                with patch.object(audit,'ROOT',root):
                    audit.audit_recent_frontier({'BGS-TRACE-2161':{'state':'proved','manuscript':[names[-1]]}})
            master.write_text('\n'.join(links)+'\n');invoke()
            tests=[links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(7)]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(7)]
            for v in tests:
                master.write_text('\n'.join(v)+'\n')
                with self.subTest(v=v),self.assertRaises(SystemExit):invoke()
            master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2161\n')
            with self.assertRaises(SystemExit):invoke()

    def test_sources_and_umbrella(self):
        registry={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_bytes())['claims']}
        vs=[];ls=[]
        imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines()
        for k,r in ASSETS.items():
            for key,all_paths in [('verifiers',vs),('formalization',ls)]:
                direct=[v['path'] for v in r[key]]
                self.assertEqual(direct,registry['BGS-TRACE-'+k][key]);all_paths+=direct
                for v in r[key]:
                    file=ROOT/v['path'];self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(),v['sha256'])
                    if key=='verifiers':self.assertTrue(is_root_python_check(file),file)
                    else:self.assertEqual(imports.count('import Bgs.'+file.stem),1)
        self.assertEqual((len(vs),len(set(vs)),len(ls),len(set(ls))),(6,6,6,6))




    def test_explicit_correction_and_two_scopes_never_conflated(self):
        def hashes(k):return {v['sha256'] for v in ASSETS[k]['proofs']}
        self.assertEqual(len(hashes('2158')),2)
        self.assertEqual(len(hashes('2160')),2)
        self.assertTrue(any(x.startswith('ec732b53') for x in hashes('2160')))
        self.assertEqual(len(hashes('2161')),1)
        self.assertTrue(next(iter(hashes('2161'))).startswith('ea65bf53'))
        for g in ASSETS.values():
            for kind in ('proofs','audits','verifiers','formalization','receipts'):
                for v in g[kind]:
                    p=ROOT/v['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),v['sha256'])
                    if 'original_source' in v:
                        raw=(ROOT/v['original_source']).read_bytes()
                        self.assertEqual(hashlib.sha256(raw).hexdigest(),v['source_sha256'])
                        self.assertEqual(p.read_bytes().replace(assertion_policy.GUARD.encode(),b'',1),raw)
        # Exact scoped predecessors survive with the project's microscopic target unresolved.
        rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_bytes())['claims']}
        self.assertIn('BGS-TRACE-632',rows['BGS-TRACE-2160']['dependencies'])
        self.assertEqual(rows['BGS-BGS-001']['state'],'open')
        self.assertEqual(rows['BGS-TRACE-005']['state'],'open')

if __name__=='__main__':unittest.main()
