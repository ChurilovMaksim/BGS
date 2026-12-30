"""One unified actual zero-contrast pair and plane graph stationary proof packet."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_plane_graph_pair_2471_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativePlaneGraphPair(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2471';self.assertEqual(set(m['assets']),{cid});self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_PLANE_GRAPH_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-FM-021','BGS-TRACE-113','BGS-TRACE-2466'});self.assertEqual([sha(ROOT/p) for p in row['proof_dependencies'][:2]],['ca8d92447c95b02e9141604a28f1b4d2ffa23b089b323cc5f7bead9e6e25b5aa','951ab86fc4e115888e415f26a1316e928842f77f8477e5379415b395ca54b10f'])
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  self.assertEqual(len(row['verifiers']),2);self.assertEqual(len(row['formalization']),2)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/manifest/manifest.json','780f33064483a23e77e4151ecc6e200e221b04fad410fbd0aa42f353c01a43cc'),('packets/manifest-unified/manifest.json','a1ed69fc5aeeed27c26e875d838215d979403662a739ae651bd650d6330c6ce3'),('audits/base-audit_zero_contrast_original_giant_component_pair_transfer.md','932dea683944981ab690967c88180e8e732f80884b27bf59068d68169d1e2e45'),('audits/strong-audit_uniform_plane_graph_stationary_signed_sum_working.md','97e4f612b0d115b2bbcb8a652dc346e5ac9e7d7ee90d95ce49c2e6226746be08'),('packets/secondary-core/independent_exact_plane_eulerian_graph_poisson_review.md','8546638f0b44378bd0634e86ee6baa1463611983332069d2cb8df1fb8141bcab'),('packets/secondary-core/native_uniform_plane_graph_stationary_signed_sum_working.md','a41bf70d7e2dbbd1deacdde901b2f25ee9334ccad98acde67b4f4e228f2e62ad')]:self.assertEqual(sha(E/path),digest)
  self.assertIn('WITHOUT pair UI',row['boundary']);self.assertIn('No positive-contrast deletion',row['boundary']);self.assertIn('no actual signed J2',row['boundary']);self.assertIn('k≤eta sqrt N',row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_PLANE_GRAPH_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2471','2471']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[13,4])
  for p,italic in zip(render['sources'],['every','full']):
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],[italic])
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),57);self.assertTrue(all(x['pass_expected'] for x in r))
  for part,bnum,lnum in [('base',20,7),('strong',25,10)]:
   sub=[x for x in r if x['part']==part];pos=[x for x in sub if x['mode'].startswith('positive-')];self.assertEqual(len(pos),5);self.assertEqual(len({x['stdout'] for x in pos}),1);self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']));d=json.loads(pos[0]['stdout'])
   if part=='base':self.assertEqual(d,dict(degree_one_steps=35,graph_derivative_coefficients=405,mobius_sums=6,multinomial_rows=18,nonvacuous_pair_differences=3,pair_coefficients=21,quotient_graph_contractions=43))
   else:self.assertEqual(d['bare_four_image_phases'],27344);self.assertEqual(d['bare_gauss_graphs'],72);self.assertEqual(d['quotient_graph_histograms'],498);self.assertEqual(d['partition_encodings'],26442);self.assertEqual(d['mixed_negative_controls'],11)
   bad=[x for x in sub if x['mode'].startswith('adverse-')];self.assertEqual(len(bad),bnum);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in sub if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['exit'],0);self.assertEqual(ll[0]['stdout'].count('depends on axioms:')+ll[0]['stdout'].count('does not depend on any axioms'),lnum);self.assertNotIn('sorryAx',ll[0]['stdout'])
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_unmeasured_ratio_character_2470.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_plane_graph_pair_2471.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_RATIO_CHARACTER_TEX,audit.GROTH_PLANE_GRAPH_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2470\n');y.write_text('BGS-TRACE-2471\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2471})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
