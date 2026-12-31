"""Reproduce the seven independent scientific faults across five families at their exact assertions."""
import ast
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

R=Path(__file__).resolve().parents[3]
E=R/'evidence/research/dirac_signed_geometry_and_positive_budget_2585_2599_20261231'
H=lambda b:hashlib.sha256(b).hexdigest()


class SignedGeometryAndPositiveBudgetScientificFaults(unittest.TestCase):
    def test_seven_distinct_scientific_rejections(self):
        manifest=json.loads((E/'program_manifest.json').read_bytes())
        replay=json.loads((E/'adverse_replays.json').read_bytes())
        self.assertEqual({q['case'] for q in replay['cases']},set(range(1,8)))
        self.assertEqual({q['family'] for q in replay['cases']},{'doubleton','capacity-Fejer','tomography','Hermite32/tropical','quantitative-defect'})
        self.assertEqual({q['id'] for q in replay['cases']},{2587,2592,2595,2597,2598,2599})
        self.assertEqual(len(replay['cases']),7)
        files={}
        for row in manifest:
            p=R/row['path'];data=p.read_bytes()
            self.assertEqual(H(data),row['sha256'])
            if data.decode().endswith('\n'):
                ast.parse(data)
            files[p.name.removesuffix('.txt')]=data
        self.assertEqual(len(files),19)
        self.assertEqual({q['program'] for q in replay['positive_independent_runs']},{q['program'] for q in replay['cases']})
        for q in replay['positive_independent_runs']:
            self.assertEqual(q['source_sha256'],H(files[q['program']]))
            self.assertEqual(q['exit'],0)
        env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
        env.pop('PYTHONOPTIMIZE',None)

        def run(case):
            f=case['program'];data=files[f];self.assertEqual(H(data),case['source_sha256'])
            old,new=map(str.encode,(case['before'],case['after']))
            self.assertEqual(data.count(old),1);bad=data.replace(old,new)
            self.assertNotEqual(data,bad);self.assertEqual(H(bad),case['mutant_sha256'])
            ast.parse(bad)
            line=case['expected_assertion_line']
            self.assertEqual(bad.decode().splitlines()[line-1].strip(),case['expected_assertion_source'])
            with tempfile.TemporaryDirectory(prefix='bgs-signed-positive-mutation-') as name:
                p=Path(name)
                for k,v in files.items():(p/k).write_bytes(bad if k==f else v)
                q=subprocess.run([sys.executable,'-I','-B',str(p/f)],cwd=p,env=env,capture_output=True,timeout=240)
            self.assertNotEqual(q.returncode,0,case['fault'])
            stderr=q.stderr.decode(errors='replace')
            frames=re.findall(r'^  File "([^"]+)", line (\d+), in ',stderr,flags=re.M)
            self.assertTrue(frames,case['fault'])
            self.assertEqual((Path(frames[-1][0]).name,int(frames[-1][1])),(f,line),case['fault'])
            self.assertRegex(stderr.strip().splitlines()[-1],r'^AssertionError(?::.*)?$',case['fault'])

        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
            list(ex.map(run,replay['cases']))


if __name__=='__main__':unittest.main()
