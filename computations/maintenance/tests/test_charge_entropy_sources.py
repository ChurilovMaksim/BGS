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

E=ROOT/'evidence/research/grothendieck_2149_2153_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class ChargeEntropyScope(unittest.TestCase):
    def test_exact_chapter_chain_and_negatives(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX]
            paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
            for p,k in zip(paths,[2134,2137,2142,2147,2152]):p.write_text('BGS-TRACE-'+str(k)+'\n')
            links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names]
            master=root/'manuscript/BGS_unified.tex'
            def invoke():
                with patch.object(audit,'ROOT',root):
                    audit.audit_recent_frontier({'BGS-TRACE-2152':{'state':'proved','manuscript':[names[-1]]}})
            master.write_text('\n'.join(links)+'\n');invoke()
            tests=[links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(5)]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(5)]
            for v in tests:
                master.write_text('\n'.join(v)+'\n')
                with self.subTest(v=v),self.assertRaises(SystemExit):invoke()
            master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2152\n')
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
        self.assertEqual((len(vs),len(set(vs)),len(ls),len(set(ls))),(8,8,8,8))


    def test_raw_programs_differ_only_by_assertion_guard(self):
        guarded=[v for r in ASSETS.values() for v in r['verifiers'] if 'original_source' in v]
        self.assertEqual(len(guarded),4)
        for v in guarded:
            raw=(ROOT/v['original_source']).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(),v['source_sha256'])
            actual=(ROOT/v['path']).read_bytes()
            guard=assertion_policy.GUARD.encode()
            self.assertEqual(actual.count(guard),1)
            self.assertEqual(actual.replace(guard,b'',1),raw)
            self.assertNotEqual(hashlib.sha256(raw+b' ').hexdigest(),v['source_sha256'])

if __name__=='__main__':unittest.main()
