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

E=ROOT/'evidence/research/grothendieck_2163_2167_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class RareHistoryScope(unittest.TestCase):
    def test_exact_chapter_chain_and_negatives(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX,audit.RARE_HISTORY_TEX]
            paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
            for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161,2166]):p.write_text('BGS-TRACE-'+str(k)+'\n')
            links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names]
            master=root/'manuscript/BGS_unified.tex'
            def invoke():
                with patch.object(audit,'ROOT',root):
                    audit.audit_recent_frontier({'BGS-TRACE-2166':{'state':'proved','manuscript':[names[-1]]}})
            master.write_text('\n'.join(links)+'\n');invoke()
            tests=[links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(8)]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(8)]
            for v in tests:
                master.write_text('\n'.join(v)+'\n')
                with self.subTest(v=v),self.assertRaises(SystemExit):invoke()
            master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2166\n')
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
        self.assertEqual((len(vs),len(set(vs)),len(ls),len(set(ls))),(8,8,7,7))





    def test_new_verifier_relocations_and_old_shared_verifier(self):
        changed=[];carried=[]
        for g in ASSETS.values():
            for kind in ('proofs','audits','verifiers','formalization','receipts'):
                for v in g[kind]:
                    p=ROOT/v['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),v['sha256'])
                    if v.get('carried_prior_canonical'):carried.append(v)
                    elif 'path_origin' in v:changed.append(v)
                    elif 'original_source' in v:
                        raw=(ROOT/v['original_source']).read_bytes()
                        self.assertEqual(hashlib.sha256(raw).hexdigest(),v['source_sha256'])
                        self.assertEqual(p.read_bytes().replace(assertion_policy.GUARD.encode(),b'',1),raw)
        self.assertEqual(len(carried),1);self.assertEqual(len(changed),2)
        old=json.loads((ROOT/'evidence/research/grothendieck_2154_2157_20261229/MANIFEST.json').read_bytes())['assets']['2157']['verifiers'][0]
        self.assertEqual(carried[0]['sha256'],old['sha256']);self.assertEqual(carried[0]['path'],old['path'])
        fixture=(ROOT/old['proof_bindings'][1]['path']).read_bytes()
        primary=(ROOT/ASSETS['2164']['proofs'][0]['path']).read_bytes()
        self.assertEqual(fixture,primary)
        with tempfile.TemporaryDirectory() as d:
            fake=Path(d)/'different.md';fake.write_text('mutated input')
            for v in changed:
                p=ROOT/v['path'];raw=(ROOT/v['path_origin']).read_bytes();s=p.read_bytes()
                self.assertEqual(hashlib.sha256(raw).hexdigest(),v['path_origin_sha256'])
                start=min((raw.index(marker) for marker in (b'here=Path(__file__).resolve().parent\n',b'p=Path(__file__).resolve().parent\n') if marker in raw))
                self.assertEqual(raw[:start],s[:s.index(b'root=Path(__file__).resolve().parents[2]\n')])
                self.assertEqual(raw[raw.index(b'print(json.dumps(',start):],s[s.index(b'print(json.dumps(',start):])
                bound=v['proof_bindings'];paths=[ROOT/g['path'] for g in bound]
                for path,g in zip(paths,bound):self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),g['sha256'])
                for i in range(len(paths)):
                    inputs=list(paths);inputs[i]=fake
                    rr=subprocess.run([sys.executable,str(p),*map(str,inputs)],cwd=d,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
                    self.assertNotEqual(rr.returncode,0);self.assertIn(b'RuntimeError: Invalid exact proof source: different.md',rr.stdout)

if __name__=='__main__':unittest.main()
