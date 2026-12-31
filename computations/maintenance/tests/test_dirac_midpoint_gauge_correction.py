"""ERR-146: enforce physical dictionary, frozen-source integrity and fail-closed entry."""
from fractions import Fraction
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
E = ROOT/'evidence/research/dirac_modular_midpoint_gauge_erratum_20261231'
P = ROOT/'computations/verification/verify_native_raw_midpoint_correction.py'
SPEC = importlib.util.spec_from_file_location('raw_midpoint_err146', P)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


class TestGauge(unittest.TestCase):
    def test_hash_and_permanent_errata_bindings(self):
        data = json.loads((E/'MANIFEST.json').read_bytes())
        self.assertEqual(len(data['per_program']), 5)
        self.assertEqual(set(data['corrected_claims']), {'BGS-TRACE-2557','BGS-TRACE-2562'})
        for p, digest in data['sha256'].items():
            self.assertEqual(sha256((ROOT/p).read_bytes()).hexdigest(), digest, p)
        errata = json.loads((ROOT/'record/errata.json').read_bytes())['entries']
        self.assertEqual([x['authority'] for x in errata if x['id']=='ERR-146'], [data['audit']]); self.assertTrue((ROOT/data['audit']).is_file())
        cs = {r['id']: r for r in json.loads((ROOT/'record/claims.json').read_bytes())['claims']}
        for cid in data['corrected_claims']:
            self.assertIn('ERR-146', cs[cid]['boundary']); self.assertIn(str((E/'MANIFEST.json').relative_to(ROOT)),cs[cid]['evidence'])
        self.assertEqual([cs[x]['state'] for x in ('BGS-TRACE-005','BGS-BGS-001')], ['open','open'])
        self.assertIn(r'\input{unified_sections/dirac_raw_midpoint_gauge_erratum.tex}',(ROOT/'manuscript/BGS_unified.tex').read_text())
        self.assertIn('import Bgs.RawMidpointGaugeCorrectionFinite', (ROOT/'formalization/Bgs.lean').read_text())

    def test_odd_aliases_and_independent_position_space(self):
        weights = M.fourier_weights()
        for n, value in [(3,Fraction(0)),(7,Fraction(3,10000))]+[(n,Fraction(1,5000)) for n in (5,9,13,15,21,41,49,169,287,1681)]:
            self.assertEqual(M.collision_energy(n, weights),value)
            self.assertAlmostEqual(M.direct_native_energy(n),float(value),places=15)
        # Dropping a cancellation letter cannot retain the N=3 diagnostic.
        self.assertNotEqual(M.collision_energy(3,{k:v for k,v in weights.items() if k != -1}),0)
        # The independent position-space path must reject even a globally
        # coherent wrong normalization of the *two* exact-data paths.
        orig = M.collision_energy
        with patch.object(M,'expected_energy',lambda n:2*(Fraction(0) if n==3 else Fraction(3,10000) if n==7 else Fraction(1,5000))), patch.object(M,'collision_energy',lambda n,w:2*orig(n,w)):
            with self.assertRaisesRegex(ValueError,'position-space energy'):
                M.exact_and_adverse()

    def test_all_programs_reexecuted_and_frozen_source_guard(self):
        expected = json.loads((E/'active_replay.json').read_bytes())
        self.assertEqual(M.exact_and_adverse(),expected['independent'])
        self.assertEqual(M.five_replays(),expected['source_replays'])
        with TemporaryDirectory() as name:
            p = Path(name)/'input'; p.write_bytes(b'altered')
            with self.assertRaisesRegex(ValueError,'changed frozen input'):
                M.checked_file(p, '0'*64)

    def test_optimizer_refused_on_import_and_cli_before_work(self):
        for opt_var,flags in [('', ['-O']),('', ['-OO']),('1',[]),('2',[])]:
            env = dict(os.environ); env['PYTHONDONTWRITEBYTECODE']='1'
            if opt_var: env['PYTHONOPTIMIZE']=opt_var
            else:env.pop('PYTHONOPTIMIZE',None)
            for args in [[str(P)], ['-c',f'import runpy;runpy.run_path({str(P)!r})']]:
                z=subprocess.run([sys.executable,*flags,*args],capture_output=True,env=env,timeout=10)
                self.assertNotEqual(z.returncode,0);self.assertEqual(z.stdout,b'')
                self.assertIn(b'Verification requires assertions',z.stderr)
                self.assertNotIn(b'changed frozen input',z.stderr)


if __name__ == '__main__':
    unittest.main()
