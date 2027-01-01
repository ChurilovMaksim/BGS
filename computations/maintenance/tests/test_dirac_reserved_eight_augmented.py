"""Exact reviewed scoped admission and source closure check for the supplemented eight."""
from pathlib import Path
import hashlib
import json
import unittest
ROOT=Path(__file__).resolve().parents[3]
E=ROOT/'evidence/research/dirac_20270101_reserved_eight'
def get(p):return json.loads(Path(p).read_text())
class ReservedAugmentedTests(unittest.TestCase):
 def setUp(self):
  self.c={r['id']:r for r in get(ROOT/'record/claims.json')['claims']}
 def test_explicit_physical_closure(self):
  p='mathematics/fixed-map/native_uniform_dual_holonomy_wiener_and_exact_section_intertwining.md'
  for n in (2728,2730,2735):
   r=self.c[f'BGS-TRACE-{n}']
   self.assertIn('BGS-TRACE-1256',r['dependencies'])
   self.assertIn(p,r['proof_dependencies'])
   self.assertEqual(r['state'],'proved')
   self.assertIn('evidence/research/dirac_20270101_reserved_eight/admission_20270101/ADMISSION.json',r['evidence'])
  self.assertIn('BGS-TRACE-765',self.c['BGS-TRACE-2735']['dependencies'])
 def test_hash_attested_supplement(self):
  m=get(E/'MANIFEST.json')['supplemental_adjudication']
  for p,sha in m.items():
   self.assertEqual(hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),sha)
  self.assertEqual(len(m),7)
 def test_new_thin_gate(self):
  r=get(E/'thin_completed_replacement_receipt.json')
  self.assertEqual(sum(r['counts'].values()),9477)
  self.assertEqual(r['counts']['wrong_parity_detected'],816)
  self.assertGreater(r['counts']['even_branch'],0)
  self.assertGreater(r['counts']['odd_branch'],0)
  self.assertEqual(r['status'],'PASS')
  p='computations/verification/verify_thin_completed_exact_parity_replacement.py'
  self.assertIn(p,self.c['BGS-TRACE-2734']['verifiers'])
  self.assertIn('Verification requires assertions',(ROOT/p).read_text())
 def test_bounded_formalization_only(self):
  ims=(ROOT/'formalization/Bgs.lean').read_text()
  for name,k in [('ReturnFreePackingFinite',7),('RankRectangleFinite',8)]:
   self.assertIn('import Bgs.'+name,ims)
   log=(E/'lean'/f'{name}.log').read_text()
   self.assertEqual(sum(x.startswith("'") for x in log.splitlines()),k)
   self.assertNotIn('sorryAx',log)
   self.assertNotIn('error:',log)
 def test_actual_supplement_in_article_and_global_unchanged(self):
  s='mathematics/fixed-map/native_open_flight_actual_leaf_and_connection_reattestation.md'
  self.assertIn(s,self.c['BGS-TRACE-2735']['proof_dependencies'])
  tex=(ROOT/'manuscript/unified_sections/dirac_20270101_reserved_eight.tex').read_text()
  self.assertIn(s,tex)
  self.assertIn(r'\operatorname{dist}(F^t x,F^t r)',tex)
  self.assertIn('Proof',tex)
  self.assertTrue(all(self.c[f'BGS-TRACE-{n}']['state']=='proved' for n in range(2728,2736)))
  self.assertTrue(all(self.c[x]['state']=='open' for x in ('BGS-TRACE-005','BGS-BGS-001')))
 def test_independent_peer_exact_sha_and_scope(self):
  q=get(E/'MANIFEST.json')['independent_peer_revalidation']
  self.assertEqual(q['covered_addendum_sha256'],'a904fc886aee94e3b5f43fa91c32d846299544351f51e51a82a2c99ed085ddde')
  self.assertEqual(q['covered_dependency_adjudication_sha256'],'b52116724156f55bdd406ec40a079fde27419b43d27e3393b98a1e251ed36ab2')
  self.assertEqual(len(q['exact_files']),4)
  for p,sha in q['exact_files'].items():
   self.assertEqual(hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),sha)
  self.assertTrue(any(sha=='245fed41052df312c1ed9a7219aee83f25dea7c04b89ac9bcaf9e77a3398f20b' for sha in q['exact_files'].values()))
  peer=get(E/'peer/supplemental_open_flight/open_flight_leaf_model_independent.json')
  self.assertEqual(sum(peer.values()),2376)
if __name__=='__main__':unittest.main()
