"""Exact recovered signed difference-level center-relative coproduct and Bell erasure."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_signed_coproduct_2476_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativeSignedCoproduct(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2476';self.assertEqual(set(m['assets']),{cid});self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_SIGNED_COPRODUCT_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-FM-001','BGS-TRACE-765','BGS-TRACE-2475'})
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/manifest-recovered-final.json','3b26398eccec2d7b36ce051431f48f6231012d3c239894b3b219ccf36b6154df'),('packets/manifest-recovered.json','197e8b11e373544ab30f38df605daeb7c7a47530652eb43bfb72494b983a5243'),('audits/audit_exact_signed_difference_level_coproduct_bell_erasure.md','703c7697964e4c0ea4e898d1b04044dfc847ff05ba27ebd7a321c59dfc787a22'),('audits/independent_signed_difference_level_source_audit.md','be7f1efce98cefd99732c9dcf7c2f81c3d1885fe5f3ad3d9076e9153729a41ec')]:self.assertEqual(sha(E/path),digest)
  for expected in ['EVERY integer clock','same-level K=0','coprime odd','Bell','Generator statement only','no actual cross-echo','J2/BGS closure']:self.assertIn(expected,row['boundary'])
  self.assertIn('old manifest was lost',row['dependency_scope'])
  self.assertEqual(sha(ROOT/audit.GROTH_SIGNED_COPRODUCT_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2476']);p=render['sources'][0];self.assertEqual(p['math_ast_count'],39)
  raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),'97c4e97d4dd7c8bd73b03f78105aca2b7c1117c684bab9a397dfef99516d8e68');self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
  for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
  self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],['same geometric coordinate','every','on the code']);self.assertEqual(len(e['raw_inline_macro_wrapped']),35);self.assertEqual({x.strip() for x in e['raw_inline_macro_wrapped']},{r'\kappa',r'\pi',r'\zeta',r'\tau'})
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),25);self.assertTrue(all(x['pass_expected'] for x in r));pos=[x for x in r if x['mode'].startswith('positive-')];self.assertEqual(len(pos),2);self.assertTrue(all(x['exit']==0 for x in pos))
  self.assertTrue(all(x['stdout'].encode()==(E/'packets/finite-recovered.json').read_bytes() for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']))
  main=json.loads(pos[0]['stdout']);self.assertTrue(main['FRESH_RECONSTITUTION']);self.assertEqual(main['exact_counts'],{'center_char':224,'crt':864,'deck':1068,'grid':3664,'invalid':25960,'metric':500,'parity':500,'phase':36640});self.assertEqual(len(main['finite_nonliteral_numeric_cases']),6);self.assertEqual(len(main['logical_generator_checks']),3)
  bad=[x for x in r if x['mode'].startswith(('mutant','guard-','adverse-'))];self.assertEqual(len(bad),22);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in r if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['stdout'].count('depends on axioms:'),11);self.assertEqual(ll[0]['stdout'].encode(),(E/'packets/lean-recovered.log').read_bytes());self.assertTrue(all(x['exit']==0 and 'sorryAx' not in x['stdout'] for x in ll))
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_level_coproduct_2475.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_signed_coproduct_2476.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_LEVEL_COPRODUCT_TEX,audit.GROTH_SIGNED_COPRODUCT_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2475\n');y.write_text('BGS-TRACE-2476\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2476})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
