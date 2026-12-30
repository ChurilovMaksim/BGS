"""Exact all-odd two-port proof/audit, executable and manuscript bindings."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_two_port_anova_2462_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class TwoPortSource(unittest.TestCase):
 def test_exact_assets_and_scopes(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2462';self.assertEqual(set(m['assets']),{cid});bind=m['assets'][cid];self.assertEqual(m['normalizations'],{})
  row=next(x for x in json.loads((ROOT/'record/claims.json').read_text())['claims'] if x['id']==cid)
  self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_TWO_PORT_TEX]);self.assertEqual(set(row['dependencies']),{'BGS-TRACE-1447','BGS-TRACE-2447','BGS-TRACE-2448','BGS-TRACE-2461'});self.assertEqual(row['external_dependencies'],[])
  for p,d in bind.items():self.assertEqual(sha(ROOT/p),d)
  self.assertEqual(len(row['proof_dependencies']),1);self.assertEqual(sha(ROOT/row['proof_dependencies'][0]),'25f9851195d9d22d328ae195d1628b101982822c758701ea645bb7870fc06638')
  self.assertEqual(sha(E/'audits/independent_two_port_anova_signed_correction_audit.md'),'7ea76040d6c5bf5ff1501c816b8ba4ef9d04979f30aea17bd6f7c621900cd1be')
  self.assertEqual(sha(E/'packets/two-port-anova-manifest/manifest.json'),'86c3e22e6a76165f817a1a805f3d4cd6e41685b13cee52e081166e3575d39b8e')
  self.assertIn('wider pair moment',row['boundary']);self.assertIn('not evaluated',row['boundary']);self.assertIn('not pointwise total-variation',row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_TWO_PORT_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  r=json.loads((E/'canonical_render.json').read_text());self.assertEqual(len(r['sources']),1);self.assertEqual(r['sources'][0]['math_ast_count'],156);self.assertEqual(r['sources'][0]['source_sha256'],sha(ROOT/row['proof_dependencies'][0]))
 def test_replay_and_dispatch(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),8);self.assertTrue(all(x['pass_expected'] for x in r));v=[x for x in r if x['mode']!='lean'];l=[x for x in r if x['mode']=='lean'];self.assertEqual({x['mode'] for x in v},{'positive','-O','-OO','env1','env2','import-optimized','mutant'});self.assertTrue(all((x['exit']!=0)==(x['mode']!='positive') for x in v));self.assertTrue(is_root_python_check(ROOT/v[0]['path']));self.assertEqual(len(l),1);self.assertEqual(l[0]['exit'],0);self.assertEqual(l[0]['stdout'].count('depends on axioms:'),8);self.assertNotIn('sorryAx',l[0]['stdout']);self.assertEqual((ROOT/'formalization/Bgs.lean').read_text().splitlines().count('import Bgs.NativeTwoPortANOVAFinite'),1)
 def test_metadata_preservation_and_unique_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_reviewed_legacy_2449_2461.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_two_port_anova_2462.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_LEGACY_TEX,audit.GROTH_TWO_PORT_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2461\n');y.write_text('BGS-TRACE-2462\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2462})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
