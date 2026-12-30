"""Exact all-odd matched scopes, separate native proof/finite/Lean/registry anchors."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_all_odd_schur_triangular_2464_2465_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class AllOddMatched(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={'BGS-TRACE-2464','BGS-TRACE-2465'};self.assertEqual(set(m['assets']),ids);self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_ALL_ODD_SCHUR_TEX]);self.assertEqual(row['external_dependencies'],[])
   for p,d in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),d)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  a=rows['BGS-TRACE-2464'];b=rows['BGS-TRACE-2465'];self.assertEqual(set(a['dependencies']),{'BGS-TRACE-113','BGS-TRACE-1129','BGS-TRACE-1208','BGS-TRACE-2423'});self.assertEqual(set(b['dependencies']),{'BGS-TRACE-1210','BGS-TRACE-2464'})
  self.assertEqual(sha(ROOT/a['proof_dependencies'][0]),'fdade70f9dfe7cd8631c78d6984d17a34a729a61793fd44319fc7fa0712b58a4');self.assertEqual(sha(ROOT/b['proof_dependencies'][0]),'29764f14d2c2560b44c8ba03c210dcbf8d98524bf706e74aee800a56e5b78ba2')
  self.assertEqual(sha(E/'packets/scope-manifest/manifest.json'),'abb3014ffcd28c6bb95b361dc7377a2ca88f4b648d16d76528b270465d783cdd');self.assertEqual(sha(E/'packets/scope-manifest-triangular/manifest.json'),'9c20060102a34351bf61e3f2b63acb23ac8401110b71942c797c0a9d291fca0f')
  self.assertEqual(sha(E/'audits/2464-independent_scope_audit.md'),'90b35e5cfecf43c49a6d1f5bc5ad6d7b4c384ead87e3d59f07b2c481ab78c032');self.assertEqual(sha(E/'audits/2465-independent_scope_audit.md'), '5db6f35656728e7bdfa96d0fa16aaef69c8f5bf8f136d1bd9045b2b950e100fa');self.assertEqual(sha(E/'independent-triangular/independent_triangular_matched_scope_audit.md'),'ed734298f10ccd36a31248286b363087a99afc2c1ee5f953044ffbc6972be898')
  self.assertIn('no all-odd extension of the separate triangular TRACE1210',a['boundary']);self.assertIn('NOT a separate identification',b['boundary']);self.assertIn('actual J2',b['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_ALL_ODD_SCHUR_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2464','2465'])
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));text=raw.decode();new=list(text)
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertEqual(new[offset],'_');new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript'])
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),28);self.assertTrue(all(x['pass_expected'] for x in r))
  for cid,count,adverse,lean in [('BGS-TRACE-2464',3528,10,6),('BGS-TRACE-2465',99113,5,4)]:
   sub=[x for x in r if x['claim']==cid];pos=[x for x in sub if x['mode']=='positive' or x['mode'].startswith('explicit-')];self.assertEqual(len(pos),5);self.assertEqual(len({x['stdout'] for x in pos}),1);self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']));key='deck_rows' if cid.endswith('2464') else 'exact_coeff_rows';self.assertEqual(json.loads(pos[0]['stdout'])[key],count)
   bad=[x for x in sub if x['mode'].startswith('adverse-')];self.assertEqual(len(bad),adverse);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in sub if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['exit'],0);self.assertEqual(ll[0]['stdout'].count('depends on axioms:')+ll[0]['stdout'].count('does not depend on any axioms'),lean);self.assertNotIn('sorryAx',ll[0]['stdout'])
  ind=[x for x in r if x['mode']=='independent-replay'];self.assertEqual(len(ind),1);self.assertEqual(json.loads(ind[0]['stdout'])['D_cases'],43076)
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_marked_two_port_2463.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_all_odd_schur_triangular_2464_2465.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_MARKED_NATIVE_TEX,audit.GROTH_ALL_ODD_SCHUR_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2463\n');y.write_text('BGS-TRACE-2464 BGS-TRACE-2465\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2464,2465})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
