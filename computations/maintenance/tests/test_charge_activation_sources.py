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

E=ROOT/'evidence/research/grothendieck_2154_2157_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class ChargeActivationScope(unittest.TestCase):
    def test_exact_chapter_chain_and_negatives(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX]
            paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
            for p,k in zip(paths,[2134,2137,2142,2147,2152,2157]):p.write_text('BGS-TRACE-'+str(k)+'\n')
            links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names]
            master=root/'manuscript/BGS_unified.tex'
            def invoke():
                with patch.object(audit,'ROOT',root):
                    audit.audit_recent_frontier({'BGS-TRACE-2157':{'state':'proved','manuscript':[names[-1]]}})
            master.write_text('\n'.join(links)+'\n');invoke()
            tests=[links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(6)]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(6)]
            for v in tests:
                master.write_text('\n'.join(v)+'\n')
                with self.subTest(v=v),self.assertRaises(SystemExit):invoke()
            master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2157\n')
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
        self.assertEqual((len(vs),len(set(vs)),len(ls),len(set(ls))),(7,6,6,5))



    def test_two_exact_inputs_negative_and_unchanged_core(self):
        data=ASSETS['2157']['verifiers'][0]
        self.assertEqual(data['path_origin_sha256'],'cf8939d0a1fd31773f5a367d2484d806cbaae845b97ab821c9f6d21df7b968f9')
        original=(ROOT/data['path_origin']).read_bytes()
        self.assertEqual(hashlib.sha256(original).hexdigest(),data['path_origin_sha256'])
        p=ROOT/data['path'];canonical=p.read_bytes()
        self.assertEqual(hashlib.sha256(canonical).hexdigest(),data['sha256'])
        # All computations run before the path selector and all actual result fields are unchanged.
        start_old=original.index(b'here=Path(__file__).resolve().parent\n')
        start_new=canonical.index(b'root=Path(__file__).resolve().parents[2]\n')
        tail=b'print(json.dumps({"scope":"genuine exact B-grid'
        self.assertEqual(original[:start_old],canonical[:start_new])
        self.assertEqual(original[original.index(tail):],canonical[canonical.index(tail):])
        bound=data['proof_bindings'];self.assertEqual(len(bound),2)
        paths=[ROOT/v['path'] for v in bound]
        for path,v in zip(paths,bound):self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),v['sha256'])
        self.assertEqual([x['sha256'] for x in ASSETS['2157']['proofs']],[bound[0]['sha256']])
        self.assertIn('numerical_input_only',str(paths[1]))
        with tempfile.TemporaryDirectory() as d:
            fake=Path(d)/'different.md';fake.write_text('mutated input')
            for i in range(2):
                inputs=list(paths);inputs[i]=fake
                rr=subprocess.run([sys.executable,str(p),*map(str,inputs)],cwd=d,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
                self.assertNotEqual(rr.returncode,0);self.assertIn(b'RuntimeError: Invalid exact proof source: different.md',rr.stdout)
        self.assertEqual(hashlib.sha256((E/'related-prior-work-2156.md').read_bytes()).hexdigest(),'240ee3e35f6c48e6f46334acc427bc6710c8f8a538172f256c68a194549c4aca')

if __name__=='__main__':unittest.main()
