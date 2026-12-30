"""Exact independently reviewed critical Eulerian graph deletion assets."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_critical_eulerian_2469_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativeCriticalEulerian(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2469';self.assertEqual(set(m['assets']),{cid});self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_CRITICAL_EULERIAN_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-FM-021','BGS-TRACE-027','BGS-TRACE-2466','BGS-TRACE-2468'});self.assertEqual(sha(ROOT/row['proof_dependencies'][0]),'1b81e08ac0bbf8bbb919c435fd380f00850792cd14a4fca82f66e21ff0edf9b4')
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  self.assertEqual(sha(E/'packets/critical-eulerian-component-manifest/manifest.json'),'5406b5c838c68961684f7725bbf9c9366b6809aac952f9810e9e968c6535e22f');self.assertEqual(sha(E/'audits/2469-audit_all_fixed_critical_eulerian_component_signed_deletion.md'),'7251f1fffbdb0e973d84d75a24057c8c5a613d260e87280320373c2e25e7ffa6');self.assertEqual(sha(ROOT/'computations/verification/verify_native_complete_edge_graph_polymer.py'),'fa2ded294380aecd028da54719460eaf117a46ad8103244470738b21c42d038e')
  self.assertIn('Sparse components with m<2k−2 and giant supports',row['boundary']);self.assertIn('not a primitive W6 orbit identification',row['boundary']);self.assertIn('not an unrestricted growing source family or explicit rate',row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_CRITICAL_EULERIAN_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2469']);p=render['sources'][0];self.assertEqual(p['math_ast_count'],93);self.assertEqual(p['raw_math_inline_count'],1)
  raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
  for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
  self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript'])
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),21);self.assertTrue(all(x['pass_expected'] for x in r));pos=[x for x in r if x['mode'].startswith('positive-')];self.assertEqual(len(pos),5);self.assertEqual(len({x['stdout'] for x in pos}),1);self.assertTrue(all(x['exit']==0 for x in pos));self.assertTrue(is_root_python_check(ROOT/pos[0]['path']))
  self.assertEqual(json.loads(pos[0]['stdout']),dict(critical_graphs=230,degree_one_distinct=396,degree_one_same=116,exact_contractions=8,exact_relabelings=18,finite_norm_inequalities=40,loop_graphs=162,multiple_edge_graphs=60))
  bad=[x for x in r if x['mode'].startswith('adverse-')];self.assertEqual(len(bad),15);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in r if x['mode']=='lean'];self.assertEqual(len(ll),1);self.assertEqual(ll[0]['exit'],0);self.assertEqual(ll[0]['stdout'].count('depends on axioms:')+ll[0]['stdout'].count('does not depend on any axioms'),7);self.assertNotIn('sorryAx',ll[0]['stdout'])
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_edge_polymer_fermionic_2466_2468.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_critical_eulerian_2469.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_EDGE_FERMIONIC_TEX,audit.GROTH_CRITICAL_EULERIAN_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2466 BGS-TRACE-2467 BGS-TRACE-2468\n');y.write_text('BGS-TRACE-2469\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2469})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
