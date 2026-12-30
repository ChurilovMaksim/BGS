"""Exact independently reviewed graph deletion and measured fermionic scope assets."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_edge_polymer_fermionic_2466_2468_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativeEdgeFermionic(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids=['BGS-TRACE-2466','BGS-TRACE-2467','BGS-TRACE-2468'];self.assertEqual(set(m['assets']),set(ids));self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  original=['c88c21662a80dc811cb13eef25b85494f5e130b93953fae05ca8f5c8bf5132af','4931749e8805ba30836afafaea37160b166484cd2d387d73514c81f4869af975','7ecdbb74d3a3c077b7b624c4f5083908ac695bc1329fe171b7788cf965f754b3']
  deps=[{'BGS-FM-021'},{'BGS-FM-021','BGS-TRACE-1363','BGS-TRACE-1366','BGS-TRACE-1412'},{'BGS-TRACE-027','BGS-TRACE-2466'}]
  for cid,h,d in zip(ids,original,deps):
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_EDGE_FERMIONIC_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),d);self.assertEqual(sha(ROOT/row['proof_dependencies'][0]),h)
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/edge-graph-polymer-manifest/manifest.json','f290f9fdd8662c598ffedd688ac01cf857433b8077db42fc389bd73ba30440e7'),('packets/manifest-fermionic/manifest.json','613860ace802e465c0075001fdd853394b67a0636d2c23056424d54bff6c3d20'),('packets/simple-two-cycle-manifest/manifest.json','62d63b57ec08334937afaa83e7ff51d48100c4d061f622878ec06eea1c21ee55'),('audits/2466-audit_complete_edge_graph_fermionic_determinant_polymer_deletion.md','f88b1719f0fe505e927a5c945e06255df856cb95479bded111725a1fbbf4be4c'),('audits/2467-audit_all_rank_fermionic_exclusion_gap_and_full_secular_mixing.md','86ae065ce1f0a1c16ae5748f2a25d1d89201b7c4638a17795a856e6430ddd0fd'),('audits/2468-audit_all_simple_two_cycle_component_signed_deletion.md','93908e2d2708796ffff60aed252acaf2626028d4a9073e00e94c84822a3ea516')]:self.assertEqual(sha(E/path),digest)
  self.assertIn('No deletion/evaluation of remaining sparse or giant',rows[ids[0]]['boundary']);self.assertIn('Not the unrestricted coherent physical trace',rows[ids[1]]['boundary']);self.assertIn('Does not extend to arbitrary cycles of length ≥3',rows[ids[2]]['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_EDGE_FERMIONIC_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2466','2467','2468']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[83,18,58])
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript'])
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),51);self.assertTrue(all(x['pass_expected'] for x in r))
  for cid,pnum,bnum,lnum in [('BGS-TRACE-2466',5,15,8),('BGS-TRACE-2467',2,6,6),('BGS-TRACE-2468',5,15,4)]:
   sub=[x for x in r if x['claim']==cid];pos=[x for x in sub if x['mode'].startswith('positive-')];self.assertEqual(len(pos),pnum);self.assertEqual(len({x['stdout'] for x in pos}),1);self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']))
   counts=json.loads(pos[0]['stdout'])
   if cid.endswith('2466'):self.assertEqual(counts,dict(component_products=404,disjoint_families=14,graph_coefficients=1084,polymer_graphs=325,scalar_compression=44,unbalanced=8944))
   elif cid.endswith('2467'):self.assertEqual(counts['matrix_cases'],29);self.assertEqual(counts['checks']['rank_cases'],203);self.assertEqual(counts['checks']['Johnson_dim'],490);self.assertEqual(counts['checks']['rectangular_minor_zero'],14154)
   else:self.assertEqual(counts,dict(jacobi=360,matching_factorization=9,offdiag_hs=6))
   bad=[x for x in sub if x['mode'].startswith(('adverse-','guard-')) or x['mode']=='mutant'];self.assertEqual(len(bad),bnum);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in sub if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['exit'],0);self.assertEqual(ll[0]['stdout'].count('depends on axioms:')+ll[0]['stdout'].count('does not depend on any axioms'),lnum);self.assertNotIn('sorryAx',ll[0]['stdout'])
  self.assertEqual(sha(ROOT/'computations/verification/verify_native_complete_edge_graph_polymer.py'),'fa2ded294380aecd028da54719460eaf117a46ad8103244470738b21c42d038e')
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_all_odd_schur_triangular_2464_2465.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_edge_polymer_fermionic_2466_2468.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_ALL_ODD_SCHUR_TEX,audit.GROTH_EDGE_FERMIONIC_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2464 BGS-TRACE-2465\n');y.write_text('BGS-TRACE-2466 BGS-TRACE-2467 BGS-TRACE-2468\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2466,2467,2468})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
