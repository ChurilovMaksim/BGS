"""Exact independently reviewed actual synchronous tensor-position support deletion."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_composite_pair_2472_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativeCompositePair(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2472';self.assertEqual(set(m['assets']),{cid});self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_COMPOSITE_PAIR_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-TRACE-2471'});self.assertEqual(sha(ROOT/row['proof_dependencies'][0]),'af044057061bfbc83d7c0e1ebf632f06b0704fe96cc282d6956919172038ac61')
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/manifest/manifest.json','a96bef9560f5823f6dcfc60d6ddf72f99754ae0f5664878de612e600f2be589a'),('audits/2472-audit_synchronous_tensor_position_support_signed_deletion.md','511dd3c72bbff96f24388e296b0f3f730802a449f57e484654f5e3d75bb508f8')]:self.assertEqual(sha(E/path),digest)
  self.assertEqual(sha(ROOT/'evidence/research/grothendieck_native_plane_graph_pair_2471_20261230/packets/manifest-unified/manifest.json'),'a1ed69fc5aeeed27c26e875d838215d979403662a739ae651bd650d6330c6ce3')
  for expected in ['at most lambda N distinct ordered synchronous position pairs','exponentially small additive error in actual canonical V_N','fixed before labels are summed','Near-simple surviving composite giant sector']:self.assertIn(expected,row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_COMPOSITE_PAIR_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2472']);p=render['sources'][0];self.assertEqual(p['math_ast_count'],13);raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
  for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
  self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],['synchronous composite','composite'])
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),26);self.assertTrue(all(x['pass_expected'] for x in r));pos=[x for x in r if x['mode'].startswith('positive-')];self.assertEqual(len(pos),5);self.assertEqual(len({x['stdout'] for x in pos}),1);self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']))
  self.assertEqual(json.loads(pos[0]['stdout']),dict(alignment_difference_witnesses=58,exact_quotient_and_mobius_patterns=214,joint_not_separate_distinct_witnesses=40,repeated_fraction_rational_bounds=40,signed_negative_patterns=73,tensor_cases=12,weighted_mobius_checks=42))
  bad=[x for x in r if x['mode'].startswith('adverse-')];self.assertEqual(len(bad),20);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in r if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['exit'],0);self.assertEqual(ll[0]['stdout'].count('depends on axioms:')+ll[0]['stdout'].count('does not depend on any axioms'),9);self.assertNotIn('sorryAx',ll[0]['stdout'])
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_plane_graph_pair_2471.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_composite_pair_2472.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_PLANE_GRAPH_TEX,audit.GROTH_COMPOSITE_PAIR_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2471\n');y.write_text('BGS-TRACE-2472\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2472})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
