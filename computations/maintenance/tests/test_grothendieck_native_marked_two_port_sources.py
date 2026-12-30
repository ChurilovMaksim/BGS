"""One exact marked theorem with companion: proof, audit, finite, Lean and manuscript bindings."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_marked_two_port_2463_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class MarkedTwoPortSource(unittest.TestCase):
 def test_exact_assets_and_scopes(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2463';self.assertEqual(set(m['assets']),{cid});bind=m['assets'][cid];self.assertEqual(m['normalizations'],{})
  row=next(x for x in json.loads((ROOT/'record/claims.json').read_text())['claims'] if x['id']==cid)
  self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_MARKED_NATIVE_TEX]);self.assertEqual(set(row['dependencies']),{'BGS-TRACE-2383','BGS-TRACE-2447','BGS-TRACE-2448','BGS-TRACE-2462'});self.assertEqual(row['external_dependencies'],[])
  for p,d in bind.items():self.assertEqual(sha(ROOT/p),d)
  self.assertEqual(len(row['proof_dependencies']),2);self.assertEqual([sha(ROOT/p) for p in row['proof_dependencies']],['b6068d0b09883bbec07dd8822ab54f336fbed11d18aec74f78f8f06f6ac885f1','7b688c7664bfee7251073787dcccb91dafbe19b1ce9de08323fb55cd8d9149e0'])
  self.assertEqual(sha(E/'audits/audit_native_marked_two_port_actual_evaluation.md'),'aa1e120f372f13e3234fdb611efa193bdfc8c4c8bf94e1995e0a141af104cb28');self.assertEqual(sha(E/'audits/audit_native_marked_two_port_ratio_cutoff_companion.md'),'9b0f46f959ad38e731dac6b553a5d3729420e1337f50124eb1fd333b87790d23')
  self.assertEqual(sha(E/'packets/marked-two-port-actual-manifest/manifest.json'),'044d3c54b15689e954cb59830308e930421a21d1f69209240612c12ee449149d')
  self.assertIn('not N-scaled generator-diagonal same-label Gram',row['boundary']);self.assertIn('unmarked M=1',row['boundary']);self.assertIn('not proved',row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_MARKED_NATIVE_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  r=json.loads((E/'canonical_render.json').read_text());self.assertEqual(len(r['sources']),2);self.assertEqual([x['math_ast_count'] for x in r['sources']],[128,32]);self.assertEqual([x['source_sha256'] for x in r['sources']],[sha(ROOT/p) for p in row['proof_dependencies']]);self.assertEqual((ROOT/audit.GROTH_MARKED_NATIVE_TEX).read_text().count('BGS-TRACE-2463'),1)
 def test_explicit_replay_and_dispatch(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),21);self.assertTrue(all(x['pass_expected'] for x in r));v=[x for x in r if x['mode']!='lean'];l=[x for x in r if x['mode']=='lean'];pos=[x for x in v if x['mode']=='positive' or x['mode'].startswith('explicit-')];self.assertEqual({x['mode'] for x in pos},{'positive','explicit-O','explicit-OO','explicit-env1','explicit-env2'});self.assertEqual(len({x['stdout'] for x in pos}),1);bad=[x for x in v if x['mode'].startswith('adverse-')];self.assertEqual(len(bad),15);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/v[0]['path']));self.assertEqual(len(l),1);self.assertEqual(l[0]['exit'],0);self.assertEqual(l[0]['stdout'].count('depends on axioms:'),7);self.assertNotIn('sorryAx',l[0]['stdout']);self.assertEqual((ROOT/'formalization/Bgs.lean').read_text().splitlines().count('import Bgs.NativeMarkedTwoPortActualFinite'),1)
 def test_metadata_preservation_and_unique_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_two_port_anova_2462.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_marked_two_port_2463.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_TWO_PORT_TEX,audit.GROTH_MARKED_NATIVE_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2462\n');y.write_text('BGS-TRACE-2463\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2463})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
