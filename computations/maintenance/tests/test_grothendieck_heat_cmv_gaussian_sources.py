"""Exact independently reviewed heat, deterministic CMV terminal and Gaussian mark sources."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_heat_cmv_gaussian_2477_2479_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class HeatCMVGaussian(unittest.TestCase):
 def test_exact_assets_scopes_and_anchors(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={f'BGS-TRACE-{i}' for i in (2477,2478,2479)};self.assertEqual(set(m['assets']),ids);self.assertEqual(len(m['normalizations']),1)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_HEAT_CMV_GAUSSIAN_TEX])
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for path,digest in [('packets/heat-manifest.json','4a1b98703489685694f637418ad4cf1071a21b1ce9e9cfa7863e9a220dd9c495'),('audits/heat_final_exact_binding.md','053643fe757ed433c8c6d880933310eb4ed9bb5874df6a47e8f824f9a8b1d6e8'),('packets/cmv-manifest.json','721ad3c18694fa821e32e1b817eea36f2820c251056bf02808f4a189f830aaa7'),('audits/cmv-final_source_reattestation.md','f5f3ce917b60c1634071fd333bc024f89663e0442b0d224861b4f836044dca10'),('packets/gaussian-manifest.json','ad347c0dd3cae2ddbd43a89e0189432c0a5f3580cf5828fbdf9060ef5e6b3435'),('audits/audit_gaussian_relative.md','3eac4b26a8b7f82b15d496d3a816213fbd66080ae7c4504d11b4d400e4f28a8f')]:self.assertEqual(sha(E/path),digest)
  self.assertEqual(rows['BGS-TRACE-2477']['external_dependencies'],[]);self.assertEqual(rows['BGS-TRACE-2478']['external_dependencies'],['EXT-VV-2009-CAROUSEL-TERMINAL']);self.assertEqual(rows['BGS-TRACE-2479']['external_dependencies'],[])
  for cid,phrases in [('2477',('no count UI','PDE alone','actual J2 or BGS closure')),('2478',('native coefficient cap','native required profile','No pair UI')),('2479',('rank K eventually','no estimate of actual marked long cross-echo','no native same-level pair limit'))]:
   for text in phrases:self.assertIn(text,rows['BGS-TRACE-'+cid]['boundary'])
  self.assertEqual(sha(ROOT/audit.GROTH_HEAT_CMV_GAUSSIAN_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256']);self.assertEqual(sha(E/'verifier_adaptations.json'),m['verifier_adaptations_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2477','2478','2479']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[0,216,0])
  for p,original,it in zip(render['sources'],['df0ce1ee76d66ce226aa3b909ed5b3874cdab5ad692d6534001c568f572081a4','6458afa95f763c2c02367f161531971bd7fb38029b24d61888ba1b6868b07952','751d94876f99a5f2d421701659cd1f9fad9c39b139d8d371370693b869764274'],[[],[],['Gaussian']]):
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*'));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript']);self.assertEqual(e['intended_italic_text'],it)
   if p['path'] in m['normalizations']:
    n=m['normalizations'][p['path']];self.assertEqual(n['maintained_sha256'],p['source_sha256']);lines=raw.split(b'\n')
    for change in n['changes']:lines[change['line']-1]+=change['suffix'].encode('ascii')
    raw=b'\n'.join(lines)
   self.assertEqual(hashlib.sha256(raw).hexdigest(),original)
 def test_verifier_adaptation_exact(self):
  rows=json.loads((E/'verifier_adaptations.json').read_text())['adaptations'];self.assertEqual({x['kind'] for x in rows},{'explicit','exact','sibling'});self.assertEqual(len(rows),5)
  for r in rows:
   p=ROOT/r['original'];q=ROOT/r['maintained'];self.assertEqual(sha(p),r['original_sha256']);self.assertEqual(sha(q),r['maintained_sha256']);self.assertTrue(is_root_python_check(q));src=p.read_text()
   if r['kind']=='exact':self.assertEqual(r['changes'],[]);self.assertEqual(src,q.read_text());continue
   if r['kind']=='sibling':
    self.assertEqual(len(r['changes']),1);c=r['changes'][0];self.assertEqual(src.count(c['old']),1);self.assertEqual(src.replace(c['old'],c['new']),q.read_text());continue
   changes=[c for c in r['changes'] if 'line' in c];guards=[c for c in r['changes'] if 'guard_after_line' in c];self.assertEqual(len(guards),1);self.assertEqual(len(changes),3 if r['tag']=='heat' else 5);lines=src.splitlines(keepends=True)
   for c in sorted(changes,key=lambda c:c['line'],reverse=True):self.assertEqual(lines[c['line']-1],c['old']);lines[c['line']-1]=c['new']
   c=guards[0];lines=''.join(lines).splitlines(keepends=True);lines.insert(c['guard_after_line'],c['new']);self.assertEqual(''.join(lines),q.read_text());self.assertFalse(any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse(q.read_text()))))
 def test_exact_replays_and_new_source_contract(self):
  r=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertTrue(all(x['pass_expected'] for x in r));ll=[x for x in r if x['mode'].startswith('lean')];self.assertEqual(len(ll),4);self.assertEqual([x['stdout'].count('depends on axioms:')+x['stdout'].count('does not depend on any axioms') for x in ll],[0,7,8,9]);self.assertTrue(all(x['exit']==0 and 'sorryAx' not in x['stdout'] and not x['stderr'] for x in ll));probe=next(x for x in ll if x['mode']=='lean-axiom-probe');self.assertEqual(hashlib.sha256((ROOT/probe['path']).read_bytes()+probe['exact_appended_probe'].encode()).hexdigest(),probe['probe_input_sha256'])
  for tag in ('heat','heat-independent','cmv','cmv-independent','gaussian'):
   n=next(x for x in r if x['mode']=='positive-normal-'+tag);self.assertEqual(n['exit'],0)
   opt=[x for x in r if x['mode'] in {'opt-'+tag+'-'+x for x in ('O','OO','env1','env2')}]
   if tag.endswith('independent'):self.assertEqual(len(opt),1);self.assertTrue(all(x['exit']==0 and x['stdout']==n['stdout'] for x in opt))
   else:
    repeat=next(x for x in r if x['mode']=='positive-repeat-'+tag);self.assertEqual(n['stdout'],repeat['stdout']);self.assertEqual(len(opt),4)
    old=next(x for x in r if x['mode']=='original-normal-'+tag);self.assertEqual(old['stdout'],n['stdout']);self.assertTrue(all(x['exit']!=0 and 'RuntimeError:' in x['stderr'] for x in opt))
   if tag!='gaussian':self.assertEqual(sum(x['mode']=='mutant-'+tag and x['exit']!=0 for x in r),1)
  self.assertEqual(sum(x['mode'].startswith('adverse-') and x['exit']!=0 for x in r),25)
  a=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_native_signed_coproduct_2476.json').read_text())['records'];b=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_heat_cmv_gaussian_2477_2479.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(a),186);self.assertEqual(len(b),187);self.assertEqual(list(map(p,a)),list(map(p,b[:-1])));self.assertEqual(b[-1]['id'],'EXT-VV-2009-CAROUSEL-TERMINAL');self.assertEqual(b[-1]['source_observations']['response_sha256'],'ff579d77105e7f551cab7a35eebcef60e8a265be95cb97ca147d5da8a4d245c9');self.assertEqual(b[-1]['direct_claim_dependencies'],['BGS-TRACE-2478'])
  prev,last=audit.GROTH_SIGNED_COPRODUCT_TEX,audit.GROTH_HEAT_CMV_GAUSSIAN_TEX
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);x=root/prev;y=root/last;x.parent.mkdir(parents=True);x.write_text('BGS-TRACE-2476\n');y.write_text('BGS-TRACE-2477\nBGS-TRACE-2478\nBGS-TRACE-2479\n');al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}';master=root/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n');self.assertEqual(audit.winding_w6_anchors(root,prev,last),{2477,2478,2479})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(root,prev,last)
if __name__=='__main__':unittest.main()
