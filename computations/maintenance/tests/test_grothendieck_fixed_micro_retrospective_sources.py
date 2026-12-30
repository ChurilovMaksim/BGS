"""Exact principal retrospective Sine2 theorem and audited backward count companion."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_fixed_micro_retrospective_2480_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class Retrospective(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());cid='BGS-TRACE-2480';self.assertEqual(set(m['assets']),{cid});self.assertEqual(m['normalizations'],{})
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']};row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_RETROSPECTIVE_TEX]);self.assertEqual(row['external_dependencies'],[]);self.assertEqual(set(row['dependencies']),{'BGS-TRACE-2477','BGS-FLOW-014','BGS-TRACE-1885','BGS-TRACE-1004','BGS-TRACE-2411'})
  for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
  for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/manifest.json','b9600205f14c72c95323d27a763993174fcec5c74e7c4a60ed69f063d348c4a7'),('audits/independent-analytic-audit.md','d342b168433431f2171cd1db45c3d22d3a67b0eb91f089f277cc7eeac6ae70c7'),('audits/independent_fixed_microscopic_dyson_retrospective_final_reattestation.md','3247c25b4779b2e8cf7fd86a674b38a232330080e5deaed58d4f75c8eb9fe334'),('packets/root_replay_receipt.json','d3c6520c00f405725089c0715d3300170090140c9a64b168bee7b9e671b3a8a3')]:self.assertEqual(sha(E/path),digest)
  for expected in ['if the heated local process weakly tends to Sine₂','not finite-N exponential UI','arbitrary subGaussian','common-target injectivity','heated fourth-count UI plus heated weak Sine₂','No heated Sine₂ or fourth-count UI','no unconditional pair value']:self.assertIn(expected,row['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_RETROSPECTIVE_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2480','2480']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[166,0]);p=render['sources'][0];self.assertEqual(p['source_sha256'],'f2cadd8fdca6e792165a3aff375f9e8949450907221d4c0e390d790e58da1248')
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],[])
  x=json.loads((E/'companion_exact_extraction.json').read_text());raw=(ROOT/x['source']).read_bytes();self.assertEqual(sha(ROOT/x['source']),x['source_sha256']);self.assertEqual(x['start_byte'],13532);self.assertEqual(x['end_byte'],15873);self.assertEqual(raw[x['start_byte']:x['end_byte']],(ROOT/x['extracted_path']).read_bytes());self.assertEqual(x['extracted_sha256'],sha(ROOT/x['extracted_path']))
 def test_exact_adaptation_and_replays(self):
  x=json.loads((E/'verifier_adaptation.json').read_text());self.assertEqual(sha(ROOT/x['original']),x['original_sha256']);self.assertEqual(sha(ROOT/x['maintained']),x['maintained_sha256']);self.assertTrue(is_root_python_check(ROOT/x['maintained']))
  src=(ROOT/x['original']).read_text();changes=[c for c in x['changes'] if 'line' in c];guards=[c for c in x['changes'] if 'guard_after_line' in c];self.assertEqual(len(changes),6);self.assertEqual(len(guards),1);lines=src.splitlines(keepends=True)
  for c in sorted(changes,key=lambda c:c['line'],reverse=True):self.assertEqual(lines[c['line']-1],c['old']);lines[c['line']-1]=c['new']
  self.assertEqual(sum('ext+=2*cv' in c['old'] and 'ext+=2*cv' in c['new'] for c in changes),1);c=guards[0];lines=''.join(lines).splitlines(keepends=True);lines.insert(c['guard_after_line'],c['new']);self.assertEqual(''.join(lines),(ROOT/x['maintained']).read_text());self.assertFalse(any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse((ROOT/x['maintained']).read_text()))))
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertEqual(len(r),13);self.assertTrue(all(x['pass_expected'] for x in r));n=next(x for x in r if x['mode']=='positive-normal-retrospective');repeat=next(x for x in r if x['mode']=='positive-repeat-retrospective');old=next(x for x in r if x['mode']=='original-normal-retrospective');self.assertEqual(n['stdout'],repeat['stdout']);self.assertEqual(n['stdout'],old['stdout'])
  opt=[x for x in r if x['mode'] in {'opt-retrospective-'+k for k in ('O','OO','env1','env2')}];self.assertEqual(len(opt),4);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in opt))
  ind=next(x for x in r if x['mode']=='positive-normal-retrospective-independent');opti=next(x for x in r if x['mode']=='opt-retrospective-independent-OO');self.assertEqual(ind['stdout'],opti['stdout']);self.assertTrue(is_root_python_check(ROOT/ind['path']));self.assertEqual(sum(x['mode'].startswith('mutant-') and x['exit']!=0 for x in r),2)
  lean=[x for x in r if x['mode'].startswith('lean')];self.assertEqual(len(lean),2);self.assertTrue(all(x['exit']==0 and 'sorryAx' not in x['stdout'] and not x['stderr'] for x in lean));self.assertEqual(lean[0]['stdout'],'');self.assertEqual(lean[1]['stdout'].count('depends on axioms:')+lean[1]['stdout'].count('does not depend on any axioms'),7);self.assertEqual(hashlib.sha256((ROOT/lean[1]['path']).read_bytes()+lean[1]['exact_appended_probe'].encode()).hexdigest(),lean[1]['probe_input_sha256'])
 def test_metadata_and_anchor(self):
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_heat_cmv_gaussian_2477_2479.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_fixed_micro_retrospective_2480.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),187);self.assertEqual(list(map(p,a)),list(map(p,b)))
  prev,last=audit.GROTH_HEAT_CMV_GAUSSIAN_TEX,audit.GROTH_RETROSPECTIVE_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2477\nBGS-TRACE-2478\nBGS-TRACE-2479\n');y.write_text('BGS-TRACE-2480\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2480})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
