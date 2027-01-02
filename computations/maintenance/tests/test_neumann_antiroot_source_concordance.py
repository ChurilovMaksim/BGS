"""Exact recovered anti-root proof/source/sign/registry checks (not analytic proof)."""
from pathlib import Path
import hashlib, json, importlib.util
import unittest

ROOT=Path(__file__).resolve().parents[3]
E=ROOT/'evidence/research/neumann_20270102_antiroot_2773_2774'
MAN=json.loads((E/'MANIFEST.json').read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
spec=importlib.util.spec_from_file_location('antiroot_tex_renderer',E/'tex_renderer.py')
renderer=importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
class NativeAntirootExactSource(unittest.TestCase):
 def test_all_manifest_assets_and_frozen_proof_hashes(self):
  for rel,h in MAN['assets'].items(): self.assertEqual(sha(ROOT/rel),h,rel)
  self.assertEqual([x['sha256'] for x in MAN['claims']],[
   'd307c4a1a9fc3846e51126f0d82b83adf6f1c342d9842ad49e7a6d2258931f2f',
   '830229050bdffa089140dc15d7cb3e54481eb47a541bf9e516fe324ad57e1e0c'])
 def test_full_rendered_source_order_and_scope(self):
  tex=ROOT/'manuscript/unified_sections/neumann_20270102_antiroot_2773_2774.tex'
  text=tex.read_text()
  expected=[renderer.renderbody((ROOT/x['exact_source']).read_text()) for x in MAN['claims']]
  offsets=[text.find(v)for v in expected]
  self.assertGreaterEqual(offsets[0],0);self.assertGreater(offsets[1],offsets[0])
  self.assertEqual((ROOT/'manuscript/BGS_unified.tex').read_text().count(r'\input{unified_sections/neumann_20270102_antiroot_2773_2774.tex}'),1)
  rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for x in MAN['claims']:
   self.assertEqual(rows[x['id']]['dependencies'],x['dependencies'])
   self.assertEqual(rows[x['id']]['boundary'],x['scope'])
  self.assertIn('premise G',rows['BGS-TRACE-2773']['boundary'])
  self.assertIn('not O(N) clocks',rows['BGS-TRACE-2774']['boundary'])
 def test_sign_and_original_period_mutations_are_not_render_equivalent(self):
  s='W_pair,d(ξ)=Ad W_(Zd)(Zξ) ⊗ Ad W_(−Zd)(−Zξ).'
  self.assertNotEqual(renderer.renderbody(s),renderer.renderbody(s.replace('−Zd','Zd')))
  s2='N⁻² Σ_h w(2h/N)(E|Tr F|²−1)'
  self.assertNotEqual(renderer.renderbody(s2),renderer.renderbody(s2.replace('²−1','²+1')))
