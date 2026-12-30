"""Exact unified actual additive level full interacting coproduct and deck trace theorem."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_native_level_coproduct_2475_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class NativeLevelCoproduct(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2475';self.assertEqual(set(m['assets']),{cid});self.assertEqual(len(m['normalizations']),2)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_LEVEL_COPRODUCT_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-FM-001','BGS-TRACE-765','BGS-TRACE-2474'})
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/unified-manifest.json','63313a1a38308c5098f7fb768e131b16503fd5db98e8c4bf35393c8beba659b7'),('packets/main-manifest.json','400bcba356d5e06e1b4a20ce453f1e887d2b39e6d66719defd50ed34cf9aa854'),('audits/main-audit_exact_additive_level_center_relative_coproduct.md','6d1755bcec61434c20d6a30fb288baecad8d91c874381f515fe15dd409286f1f'),('audits/deck_companion-audit_additive_coproduct_deck_twist_sector_trace.md','02cade92d909be8463bffea98775e6b0589bb2d170f0a385e2d23c6ef0da43b2')]:self.assertEqual(sha(E/path),digest)
  for expected in ['ALL clocks','Delta²','constant in N and clock','positive shores only','even levels auxiliary only','no signed conjugate theorem here']:self.assertIn(expected,row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_LEVEL_COPRODUCT_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2475','2475']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[20,13])
  for i,(p,expected) in enumerate(zip(render['sources'],['3122b2ab14028a321057f96cb474f981b6a34f1674418e3483b4c20d6c38ccff','fba414f65a017c480ffb2917ea9b110e703b393eb80a9a23417bedaa5bf0567f'])):
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],['full' if i==0 else 'exactly'])
   n=m['normalizations'][p['path']];self.assertEqual(p['source_sha256'],n['maintained_sha256']);lines=raw.split(b'\n')
   for change in n['changes']:lines[change['line']-1]+=change['suffix'].encode('ascii')
   self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),n['checkpoint_sha256']);self.assertEqual(n['checkpoint_sha256'],expected)
 def test_exact_finite_and_lean_replay(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),18);self.assertTrue(all(x['pass_expected'] for x in r));pos=[x for x in r if x['mode'].startswith('positive-')];self.assertEqual(len(pos),4);self.assertTrue(all(x['exit']==0 for x in pos))
  for target in ['verify_native_additive_level_coproduct.py','verify_native_additive_deck_twist.py']:
   selected=[x for x in pos if x['path'].endswith(target)];self.assertEqual(len(selected),2);self.assertEqual(len({x['stdout'] for x in selected}),1);self.assertTrue(is_root_python_check(ROOT/selected[0]['path']))
  main=json.loads(next(x['stdout'] for x in pos if x['part']=='main'));self.assertEqual(main['weighted_exact_plans'],1500);self.assertEqual(main['exact_parity'],1500);self.assertEqual(main['exact_covariance_phase_or_invalid'],41620);self.assertEqual(main['interaction_exact_noalias'],128);self.assertEqual(len(main['finite_bare_and_nonnative_kick']),8)
  deck=json.loads(next(x['stdout'] for x in pos if x['part']=='deck_companion'));self.assertEqual(sum(x['sector_count'] for x in deck['cases']),260)
  bad=[x for x in r if x['mode'].startswith(('mutant','guard-'))];self.assertEqual(len(bad),12);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in bad));ll=[x for x in r if x['mode']=='lean'];self.assertEqual(len(ll),2);self.assertEqual([x['stdout'].count('depends on axioms:')+x['stdout'].count('does not depend on any axioms') for x in ll],[10,6]);self.assertTrue(all(x['exit']==0 and 'sorryAx' not in x['stdout'] for x in ll))
 def test_exact_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_branch_cartan_2473_2474.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_level_coproduct_2475.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_BRANCH_CARTAN_TEX,audit.GROTH_LEVEL_COPRODUCT_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2473\nBGS-TRACE-2474\n');y.write_text('BGS-TRACE-2475\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2475})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
