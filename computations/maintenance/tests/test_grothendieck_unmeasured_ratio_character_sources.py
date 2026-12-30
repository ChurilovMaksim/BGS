"""Exact independently reviewed full unmeasured finite-hole character hierarchy assets."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_unmeasured_ratio_character_2470_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class UnmeasuredRatioCharacter(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2470';self.assertEqual(set(m['assets']),{cid});self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_RATIO_CHARACTER_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-TRACE-2422','BGS-TRACE-2452','BGS-TRACE-2464','BGS-TRACE-2465'});self.assertEqual(sha(ROOT/row['proof_dependencies'][0]),'54de9f0994e6e7cb80a235a29b986c2ddea34d6004a14ae94cef341955c8a293')
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/manifest/manifest.json','df5f7a24fe1fba86a4fd7c76840b73eea0752a0af135943c6299d04cccdf474a'),('audits/2470-audit_full_positive_ratio_finite_hole_character_cancellation.md','0c8c6e942bbcb245f9e5833d4bfe8a4463ce4d026502afabb20e10b0c73b5f15'),('packets/2470/verify_ratio_two_hole_independent.py','fd0d5022afb874b25412a172f9e9f16ab1b8a4618adae5005851f227c79d7827'),('packets/2470/verify_ratio_two_hole_independent.log','27f534bb5059335959965cf32252a8be89cafc1fe09782b4598b8912e72aee14')]:self.assertEqual(sha(E/path),digest)
  self.assertIn('at most p upper and p lower exterior rows',row['boundary']);self.assertIn('centered Haar norm squared at fixed p only',row['boundary']);self.assertIn('No literal pointwise residual bound',row['boundary']);self.assertIn('hyperbolic-sine-ratio weight',row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_RATIO_CHARACTER_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2470']);p=render['sources'][0];self.assertEqual(p['math_ast_count'],11)
  raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
  for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
  self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_titles'],['Toeplitz Minors','Toeplitz minors and specializations of skew Schur polynomials'])
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),14);self.assertTrue(all(x['pass_expected'] for x in r));pos=[x for x in r if x['mode'].startswith('positive-')];self.assertEqual(len(pos),2);self.assertEqual(len({x['stdout'] for x in pos}),1);self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']))
  d=json.loads(pos[0]['stdout']);self.assertEqual(d['exact_one_ratio_wedges'],2040);self.assertEqual(d['exact_identity'],24);self.assertEqual(d['neutral_multiratio_cases'],1409);self.assertEqual(d['repeated_pole_tail_ranks'],40);self.assertEqual(d['exact_neutral_forbidden'],402);self.assertTrue(d['wrong_sort_sign_rejected'])
  bad=[x for x in r if x['mode'].startswith('guard-') or x['mode']=='mutant'];self.assertEqual(len(bad),6);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in r if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['exit'],0);self.assertEqual(ll[0]['stdout'].count('depends on axioms:')+ll[0]['stdout'].count('does not depend on any axioms'),7);self.assertNotIn('sorryAx',ll[0]['stdout'])
  ind=[x for x in r if x['mode'].startswith('independent-')];self.assertEqual(len(ind),5);self.assertEqual({x['stdout'] for x in ind},{'independent exact identity and signed two-hole tests: 4888\n'});self.assertTrue(all(x['exit']==0 for x in ind))
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_critical_eulerian_2469.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_unmeasured_ratio_character_2470.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_CRITICAL_EULERIAN_TEX,audit.GROTH_RATIO_CHARACTER_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2469\n');y.write_text('BGS-TRACE-2470\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2470})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
