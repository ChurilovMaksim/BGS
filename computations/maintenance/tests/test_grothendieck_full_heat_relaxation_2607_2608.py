"""Independent exact-source, adaptation and finite trust-boundary bindings."""
import ast,base64,hashlib,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; E=ROOT/'evidence/research/grothendieck_full_heat_relaxation_2607_2608_20261231'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
M=j(E/'MANIFEST.json');A=j(E/'verifier_adaptations.json')['adaptations'];CS={r['id']:r for r in j(ROOT/'record/claims.json')['claims']};pids={f'BGS-TRACE-{i}' for i in range(2607,2609)}
class Tests(unittest.TestCase):
 def test_source_closure(self):
  self.assertEqual(M['base_tree'],'e7cb1216a6076fedd780036578b03392e550044c');self.assertEqual(set(M['assets']),pids)
  for cid,a in M['assets'].items():
   c=CS[cid];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[])
   for name,h in a.items():self.assertEqual(sha(ROOT/name),h,name)
   for name in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(name,a)
   for name in c['evidence']:self.assertTrue((ROOT/name).is_file(),name)
   self.assertEqual(len(set(c['proof_dependencies'])),len(c['proof_dependencies']))
  self.assertEqual(CS['BGS-BGS-001']['state'],'open');self.assertEqual(CS['BGS-TRACE-005']['state'],'open');self.assertIn('No arbitrary joint rate',CS['BGS-TRACE-2607']['boundary']);self.assertIn('No complete ergodic decomposition preservation',CS['BGS-TRACE-2608']['boundary'])
  self.assertEqual(M['normalizations'],{})
 def test_original_and_adapted_programs(self):
  self.assertEqual(len(A),3)
  for x in A:
   p=ROOT/x['original'];s=p.read_text();self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),x['original_sha256']);self.assertEqual(x['maintained_sha256'],sha(ROOT/x['maintained']));b=ast.parse(s)
   for ch in x['changes']:
    k=ch['kind']
    if k=='assert_AST_to_explicit_runtime_error':
     self.assertEqual(sum(isinstance(n,ast.Assert) for n in ast.walk(b)),ch['count'])
     class Explicit(ast.NodeTransformer):
      def visit_Assert(self,n):
       msg=n.msg or ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
     b=Explicit().visit(b);ast.fix_missing_locations(b)
    elif k=='optimizer_refusal_preserved':self.assertIn('if not __debug__:',s)
    elif k=='optimizer_refusal':b.body=ast.parse("if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n").body+b.body
    else:self.fail(k)
   dest=ast.parse((ROOT/x['maintained']).read_text());self.assertFalse(any(isinstance(z,ast.Assert) for z in ast.walk(dest)));self.assertEqual(ast.dump(b),ast.dump(dest))
 def test_article_and_replays(self):
  z=j(E/'canonical_render.json');self.assertEqual(sha(ROOT/z['chapter']),z['chapter_sha256']);self.assertEqual(len(z['sources']),3);self.assertEqual({'BGS-TRACE-'+s['id'] for s in z['sources']},pids);self.assertEqual(sum(s['math_ast_count'] for s in z['sources']),8)
  for r in z['sources']:self.assertEqual(sha(ROOT/r['path']),r['source_sha256']);self.assertEqual(CS['BGS-TRACE-'+r['id']]['manuscript'],[z['chapter']])
  fr=j(E/'finite_replay.json')['runs'];self.assertEqual({r['claim'] for r in fr},pids);self.assertTrue(all(r['status']=='PASS' for r in fr));self.assertEqual(len(fr),24);self.assertEqual(sum(r['mode'].startswith('optimizer-refusal-') for r in fr),12);self.assertEqual(sum(r['mode']=='lean-warning-error' for r in fr),3)
  for x in A:
   hh=x['maintained_sha256'];ss=[z for z in fr if z['sha256']==hh and z['mode'].startswith('positive-')];orig=[z for z in fr if z['mode'].startswith('original-') and z['sha256']==x['original_sha256']];self.assertEqual(len(orig),1);self.assertEqual(len(ss),2);self.assertEqual(ss[0]['stdout'],ss[1]['stdout']);self.assertEqual(ss[0]['stdout'],orig[0]['stdout'])
  neg=j(E/'adverse_replay.json')['results'];self.assertEqual(len(neg),4);self.assertTrue(all(x['returncode'] and x['mutant_sha256']!=x['original_sha256'] for x in neg))
  pin=j(E/'originals/unit-heat-relaxation-1-replay_two_height_free_density_pin.json.txt');self.assertEqual(pin['counts']['root'],1341);self.assertEqual(pin['counts']['threshold'],1086);self.assertEqual(pin['counts']['adverse_low_only'],1455);self.assertEqual(pin['counts']['adverse_high_only'],4849)
  scale=j(E/'originals/arbitrary-heat-relaxation-1-replay_arbitrary_density_heat_scaling.json.txt');self.assertEqual(scale['scaling_cases'],140)
  density=j(E/'originals/arbitrary-heat-relaxation-1-replay_component_density_laplace_independent.json.txt');self.assertEqual(density['cases'],320);self.assertEqual(density['wrong_sign_rejections'],303);self.assertLess(density['max_correct_integration_error'],1e-12)
  strict=j(E/'strict-pdf.json');self.assertGreater(strict['page_count'],6558);self.assertTrue(strict['sources_unchanged']);self.assertEqual(strict['forbidden_warnings'],[])
 def test_external_contracts(self):
  old=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_grothendieck_affine_zero_intensity_2604_2606.json')['records'];new=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_grothendieck_heat_relaxation_2607_2608.json')['records'];trim=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),199);self.assertEqual(list(map(trim,old)),list(map(trim,new)));self.assertEqual(list(x['direct_claim_dependencies'] for x in old),list(x['direct_claim_dependencies'] for x in new))
if __name__=='__main__':unittest.main()
