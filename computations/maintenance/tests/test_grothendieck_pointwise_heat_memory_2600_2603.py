"""Independent exact-source, adaptation and finite trust-boundary bindings."""
import ast,base64,hashlib,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; E=ROOT/'evidence/research/grothendieck_pointwise_heat_and_memory_cut_2600_2603_20261231'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
M=j(E/'MANIFEST.json');A=j(E/'verifier_adaptations.json')['adaptations'];CS={r['id']:r for r in j(ROOT/'record/claims.json')['claims']};pids={f'BGS-TRACE-{i}' for i in range(2600,2604)}
class Tests(unittest.TestCase):
 def test_source_closure(self):
  self.assertEqual(M['base_tree'],'a0651bbd58b6bd341ae08411223c9a884c1b9721');self.assertEqual(set(M['assets']),pids)
  for cid,a in M['assets'].items():
   c=CS[cid];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[])
   for name,h in a.items():self.assertEqual(sha(ROOT/name),h,name)
   for name in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(name,a)
   for name in c['evidence']:self.assertTrue((ROOT/name).is_file(),name)
   self.assertEqual(len(set(c['proof_dependencies'])),len(c['proof_dependencies']))
  self.assertEqual(CS['BGS-BGS-001']['state'],'open');self.assertEqual(CS['BGS-TRACE-005']['state'],'open');self.assertIn('intensity-preserving',CS['BGS-TRACE-2600']['boundary']);self.assertIn('Scalar proxy',CS['BGS-TRACE-2601']['boundary']);self.assertIn('No conclusion for almost-simple',CS['BGS-TRACE-2602']['boundary']);self.assertIn('Near-simple giant cycles',CS['BGS-TRACE-2603']['boundary'])
  for k,o in M['normalizations'].items():
   b=(E/'originals'/(Path(k).name+'.txt')).read_bytes();self.assertEqual(hashlib.sha256(b).hexdigest(),o['checkpoint_sha256']);pl=b'\n'.join(l.rstrip(b' \t') for l in b.split(b'\n'));self.assertEqual(pl,(ROOT/k).read_bytes())
  a=M['audit_whitespace_originals'];self.assertEqual(sha(ROOT/a['path']),a['sha256']);originals=j(ROOT/a['path']);self.assertEqual(len(originals),7)
  for name,o in originals.items():
   b=base64.b64decode(o['original_base64']);self.assertEqual(hashlib.sha256(b).hexdigest(),o['original_sha256']);pl=b'\n'.join(l.rstrip(b' \t') for l in b.split(b'\n'));pl=pl.rstrip(b'\n')+b'\n' if o.get('normalization')=='remove blank final line' else pl;self.assertEqual(pl,(ROOT/name).read_bytes());self.assertEqual(sha(ROOT/name),o['maintained_sha256'])
 def test_original_and_adapted_programs(self):
  self.assertEqual(len(A),7)
  for x in A:
   p=ROOT/x['original'];arch=j(ROOT/M['audit_whitespace_originals']['path']);s=base64.b64decode(arch[x['original']]['original_base64']).decode() if x['original'] in arch else p.read_text();self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),x['original_sha256']);self.assertEqual(x['maintained_sha256'],sha(ROOT/x['maintained']))
   if x['maintained'].endswith('.lean'):
    self.assertEqual(s.replace('(hm : k ≤ m)','(_hm : k ≤ m)').rstrip('\n')+'\n',(ROOT/x['maintained']).read_text());continue
   for ch in x['changes']:
    if ch['kind']=='inline_exact_original_helper_prefix':
     helper=(E/'originals/pointwise-heat-1-replay.py.txt').read_text().split('Q=4096;')[0];self.assertEqual(hashlib.sha256(helper.encode()).hexdigest(),ch['sha256']);old="exec((Path(__file__).parent/'replay.py').read_text().split('Q=4096;')[0])";self.assertEqual(s.count(old),1);s=s.replace(old,helper.rstrip())
   b=ast.parse(s)
   for ch in x['changes']:
    k=ch['kind']
    if k=='inline_exact_original_helper_prefix':continue
    if k=='assert_AST_to_explicit_runtime_error':
     self.assertEqual(sum(isinstance(n,ast.Assert) for n in ast.walk(b)),ch['count'])
     class Explicit(ast.NodeTransformer):
      def visit_Assert(self,n):
       msg=n.msg or ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
     b=Explicit().visit(b);ast.fix_missing_locations(b)
    elif k=='optimizer_refusal':b.body=ast.parse("if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n").body+b.body
    else:self.fail(k)
   dest=ast.parse((ROOT/x['maintained']).read_text());self.assertFalse(any(isinstance(z,ast.Assert) for z in ast.walk(dest)));self.assertEqual(ast.dump(b),ast.dump(dest))
 def test_article_and_replays(self):
  z=j(E/'canonical_render.json');self.assertEqual(sha(ROOT/z['chapter']),z['chapter_sha256']);self.assertEqual(len(z['sources']),6);self.assertEqual({'BGS-TRACE-'+s['id'] for s in z['sources']},pids);self.assertEqual(sum(s['math_ast_count'] for s in z['sources']),228)
  for r in z['sources']:self.assertEqual(sha(ROOT/r['path']),r['source_sha256']);self.assertEqual(CS['BGS-TRACE-'+r['id']]['manuscript'],[z['chapter']])
  fr=j(E/'finite_replay.json')['runs'];self.assertEqual({r['claim'] for r in fr},pids);self.assertTrue(all(r['status']=='PASS' for r in fr));self.assertEqual(len(fr),56);self.assertEqual(sum(r['mode'].startswith('optimizer-refusal-') for r in fr),28);self.assertEqual(sum(r['mode']=='lean-warning-error' for r in fr),5)
  for x in A:
   if not x['maintained'].endswith('.py'):continue
   hh=x['maintained_sha256'];ss=[z for z in fr if z['sha256']==hh and z['mode'].startswith('positive-')];orig=[z for z in fr if z['mode'].startswith('original-') and z['sha256']==x['original_sha256']];self.assertEqual(len(orig),1);self.assertEqual(len(ss),2);self.assertEqual(ss[0]['stdout'],ss[1]['stdout']);self.assertEqual(ss[0]['stdout'],orig[0]['stdout'])
  neg=j(E/'adverse_replay.json')['results'];self.assertEqual(len(neg),6);self.assertTrue(all(x['returncode'] and x['mutant_sha256']!=x['original_sha256'] for x in neg));ind=j(E/'reviews/independent_pointwise_jacobian.log');self.assertEqual(ind['pointwise_nodes'],306);self.assertLess(ind['max_derivative_error'],2e-6);self.assertGreater(ind['max_wrong_denominator_error'],.1)
  strict=j(E/'strict-pdf.json');self.assertEqual(strict['page_count'],6545);self.assertTrue(strict['sources_unchanged']);self.assertEqual(strict['forbidden_warnings'],[])
 def test_external_contracts(self):
  old=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_dirac_signed_geometry_2585_2599.json')['records'];new=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_grothendieck_pointwise_memory_2600_2603.json')['records'];trim=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),199);self.assertEqual(list(map(trim,old)),list(map(trim,new)));self.assertEqual(list(x['direct_claim_dependencies'] for x in old),list(x['direct_claim_dependencies'] for x in new))
if __name__=='__main__':unittest.main()
