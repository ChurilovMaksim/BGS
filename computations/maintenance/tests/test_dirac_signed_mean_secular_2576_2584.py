"""Exact source bindings and adverse controls for the scoped 2576--2584 packet."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[3]
E=Path('evidence/research/dirac_signed_and_integrated_mean_secular_2576_2584_20261231')
EXT='EXT-DHLM-2021-SINE-BETA-CANONICAL-DLR'
CH='manuscript/unified_sections/dirac_signed_and_integrated_mean_secular_2576_2584.tex'

def exact(root,path,digest):
    if hashlib.sha256((root/path).read_bytes()).hexdigest()!=digest:
        raise RuntimeError(f'exact signed-secular binding differs: {path}')

class SignedMeanSecularPacket(unittest.TestCase):
    def test_exact_scopes_sources_programs_and_lean(self):
        manifest=json.loads((ROOT/E/'MANIFEST.json').read_text())
        claims={c['id']:c for c in json.loads((ROOT/'record/claims.json').read_text())['claims']}
        self.assertEqual(list(manifest['claims']),[f'BGS-TRACE-{i}' for i in range(2576,2585)])
        for k,r in manifest['claims'].items():
            self.assertIn(CH,claims[k]['manuscript'])
            self.assertEqual(claims[k]['state'],'proved')
            self.assertIn(r['proof']['path'],claims[k]['proof_dependencies'])
            for row in [r['proof'],*r['reviews'],*r['programs'],*r['finite_lean']]:
                exact(ROOT,row['path'],row['sha256'])
            for path,digest in r['dependency_closure'].items():
                exact(ROOT,path,digest)
        self.assertEqual(claims['BGS-TRACE-005']['state'],'open')
        self.assertEqual(claims['BGS-BGS-001']['state'],'open')
        self.assertEqual(claims['BGS-TRACE-2581']['external_dependencies'],[EXT])
        self.assertEqual(claims['BGS-TRACE-2583']['external_dependencies'],[EXT])

    def test_adverse_bound_bytes_cannot_be_substituted(self):
        m=json.loads((ROOT/E/'MANIFEST.json').read_text())['claims']
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for k,rec in m.items():
                for r in (rec['proof'],rec['reviews'][0],rec['programs'][0],rec['finite_lean'][0]):
                    p=root/r['path'];p.parent.mkdir(parents=True,exist_ok=True)
                    data=(ROOT/r['path']).read_bytes()
                    p.write_bytes(data);exact(root,r['path'],r['sha256'])
                    p.write_bytes(data+b'\nUnreviewed conclusion.\n')
                    with self.assertRaisesRegex(RuntimeError,'exact signed-secular binding differs'):
                        exact(root,r['path'],r['sha256'])

    def test_mean_and_sample_and_actual_pin_scope_guard(self):
        m=json.loads((ROOT/E/'MANIFEST.json').read_text())['claims']
        proof=(ROOT/m['BGS-TRACE-2579']['proof']['path']).read_text()
        self.assertIn('Neither conclusion is a claim for its unheated eigenvalue statistics',proof)
        proof=(ROOT/m['BGS-TRACE-2576']['proof']['path']).read_text()
        self.assertIn('target is still open',proof)
        proof=(ROOT/m['BGS-TRACE-2583']['proof']['path']).read_text()
        self.assertIn('no simultaneous shrinking-age assertion',proof)

if __name__=='__main__':unittest.main()
