"""Exact independently reviewed selected branch cancellation and actual Cartan obstruction."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_branch_cartan_2473_2474_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativeBranchCartan(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids=['BGS-TRACE-2473','BGS-TRACE-2474'];self.assertEqual(set(m['assets']),set(ids));self.assertEqual(len(m['normalizations']),1)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid, expected in zip(ids,[{'BGS-FM-021','BGS-TRACE-088','BGS-TRACE-2471'},{'BGS-FM-001','BGS-TRACE-765'}]):
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_BRANCH_CARTAN_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),expected)
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/branch-near-equal/manifest.json','ed24c225ca42df78243783f0742be5a91dc8a610b3ba218865d8fd85e7a7c79a'),('audits/2473-audit_literal_branch_gauge_near_equal_directed_aggregate.md','a25e60c86fe82f7e07c0db6ac00bcc551ff6ba065310a7d83e25f3d04b7c6f60'),('packets/cartantheta/manifest.json','ddc453b1881a51fbf571fc47620b49b49d7c4fc6d63792513fb13c76c0d5df68'),('audits/2474-audit_interlevel_cartan_product_nonintertwining.md','e4b2cba81eb4d8644cbc60b39911a72b19ccc5271e872d0afa113dac1ea32be2'),('packets/branch-near-equal-independent-guards/adverse_receipt.json','3d33b8ebb621ac91d96fc96865d9d8e090a9ef4cf2d6f29383b8002cb050004d')]:self.assertEqual(sha(E/path),digest)
  for expected in ['SAME occupation vectors','FULL edge union','No assertion for unequal occupations','triangular W6 transfer'] :self.assertIn(expected,rows[ids[0]]['boundary'])
  for expected in ['exact kernel vector','ANY target linear operator','Even K target theta auxiliary only','not exclusion of other spectral-dependent identifications']:self.assertIn(expected,rows[ids[1]]['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_BRANCH_CARTAN_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2473','2474']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[44,23]);self.assertEqual([x['raw_math_inline_count'] for x in render['sources']],[0,1])
  for p,expected in zip(render['sources'],['1e7c13bb9c59c561de9fecda6cfd72e44aa26f37a9845e3a151e3f730e7dfcdf','2cefada2ed12c305bebcdb943e28df88f91c42b10e87fed48611112a2e92988a']):
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],['entire'] if p['id']=='2473' else []);self.assertEqual(e['raw_inline_math_literal_repaired'],[] if p['id']=='2473' else [r'v_{\mathbf N}'])
   if p['path'] in m['normalizations']:
    n=m['normalizations'][p['path']];self.assertEqual(p['source_sha256'],n['maintained_sha256']);lines=raw.split(b'\n')
    for change in n['changes']:lines[change['line']-1]+=change['suffix'].encode('ascii')
    self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),n['checkpoint_sha256']);self.assertEqual(n['checkpoint_sha256'],expected)
   else:self.assertEqual(hashlib.sha256(raw).hexdigest(),expected)
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),30);self.assertTrue(all(x['pass_expected'] for x in r));pos=[x for x in r if x['mode'].startswith('positive-')];self.assertEqual(len(pos),12);self.assertTrue(all(x['exit']==0 for x in pos))
  for target,n in [('verify_branch_gauge_finite.py',5),('verify_near_equal_aggregate_finite.py',5),('verify_native_interlevel_cartan_product.py',2)]:
   selected=[x for x in pos if x['path'].endswith(target)];self.assertEqual(len(selected),n);self.assertEqual(len({x['stdout'] for x in selected}),1);self.assertTrue(is_root_python_check(ROOT/selected[0]['path']))
  agg=json.loads(next(x['stdout'] for x in pos if x['path'].endswith('verify_near_equal_aggregate_finite.py')));self.assertEqual(agg['counts'],dict(abstract_label_counts=22,adverse=4,binary_color_counts=630,config_compositions=86,edit_neighborhoods=5693,rooted_arrays=570,weighted_relations=274))
  cart=json.loads(next(x['stdout'] for x in pos if x['path'].endswith('verify_native_interlevel_cartan_product.py')));self.assertEqual(cart['exact_exponent_deck_parity_cases'],5000);self.assertEqual(len(cart['theta_coisometry_numeric']),10);self.assertEqual(cart['literal_H_qq_over_pi_squared'],'-19606/125');self.assertEqual(cart['NONLITERAL_kick_stress']['tau'],1e-4)
  bad=[x for x in r if x['mode'].startswith(('mutant','guard-'))];self.assertEqual(len(bad),16);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in r if x['mode']=='lean'];self.assertEqual(len(ll),2);self.assertEqual([x['stdout'].count('depends on axioms:')+x['stdout'].count('does not depend on any axioms') for x in ll],[8,7]);self.assertTrue(all(x['exit']==0 and 'sorryAx' not in x['stdout'] for x in ll))
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_composite_pair_2472.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_branch_cartan_2473_2474.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_COMPOSITE_PAIR_TEX,audit.GROTH_BRANCH_CARTAN_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2472\n');y.write_text('BGS-TRACE-2473\nBGS-TRACE-2474\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2473,2474})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
