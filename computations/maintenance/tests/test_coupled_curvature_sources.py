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
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/grothendieck_2145_2148_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class CoupledScope(unittest.TestCase):
    def test_exact_chapter_chain_and_negatives(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX]
            paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
            for p,k in zip(paths,[2134,2137,2142,2147]):p.write_text('BGS-TRACE-'+str(k)+'\n')
            links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names]
            master=root/'manuscript/BGS_unified.tex'
            def invoke():
                with patch.object(audit,'ROOT',root):
                    audit.audit_recent_frontier({'BGS-TRACE-2147':{'state':'proved','manuscript':[names[-1]]}})
            master.write_text('\n'.join(links)+'\n');invoke()
            tests=[links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(4)]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(4)]
            for v in tests:
                master.write_text('\n'.join(v)+'\n')
                with self.subTest(v=v),self.assertRaises(SystemExit):invoke()
            master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2147\n')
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
        self.assertEqual((len(vs),len(set(vs)),len(ls),len(set(ls))),(9,8,6,5))

    def test_exact_old_new_and_forged_inputs(self):
        verifiers={v['path']:v for r in ASSETS.values() for v in r['verifiers'] if 'path_origin' in v}
        self.assertEqual(len(verifiers),2)
        with tempfile.TemporaryDirectory() as d:
            fake=Path(d)/'different.md';fake.write_text('altered proof\n')
            for canonical,data in verifiers.items():
                p=ROOT/canonical;old=(ROOT/data['path_origin']).read_bytes()
                self.assertEqual(hashlib.sha256(old).hexdigest(),data['path_origin_sha256'])
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),data['sha256'])
                args=[ROOT/'mathematics/fixed-map'/b['name'] for b in data['proof_bindings']]
                self.assertEqual(len(args),2)
                for a,b in zip(args,data['proof_bindings']):self.assertEqual(hashlib.sha256(a.read_bytes()).hexdigest(),b['sha256'])
                # Exactly one path relocation and one pinned block, every calculation byte unchanged.
                new=p.read_text();start=new.index('\n# Source binding: verify the exact registered proof notes before reporting.')
                end=new.index('\n',new.index("raise RuntimeError('Invalid exact proof source:",new.index("raise RuntimeError('Invalid exact proof source:",start)+1))+1
                reverted=(new[:start]+new[end:]).replace("here=Path(__file__).resolve().parents[2]/'mathematics'/'fixed-map'","here=Path(__file__).resolve().parent")
                self.assertEqual(reverted.encode(),old)
                for i in range(2):
                    inputs=list(args);inputs[i]=fake
                    r=subprocess.run([sys.executable,str(p),*map(str,inputs)],cwd=d,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
                    self.assertNotEqual(r.returncode,0);self.assertIn(('RuntimeError: Invalid exact proof source: '+args[i].name).encode(),r.stdout)

if __name__=='__main__':unittest.main()
