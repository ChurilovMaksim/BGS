"""Independent exact-source, adaptation and finite trust-boundary bindings."""
import ast,base64,hashlib,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; E=ROOT/'evidence/research/grothendieck_affine_proper_zero_intensity_2604_2606_20261231'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
M=j(E/'MANIFEST.json');A=j(E/'verifier_adaptations.json')['adaptations'];CS={r['id']:r for r in j(ROOT/'record/claims.json')['claims']};pids={f'BGS-TRACE-{i}' for i in range(2604,2607)}
class Tests(unittest.TestCase):
 def test_source_closure(self):
  self.assertEqual(M['base_tree'],'d82ee6277ffb804c2bbdfd04725bc9186d164280');self.assertEqual(set(M['assets']),pids)
  for cid,a in M['assets'].items():
   c=CS[cid];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[])
   for name,h in a.items():self.assertEqual(sha(ROOT/name),h,name)
   for name in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(name,a)
   for name in c['evidence']:self.assertTrue((ROOT/name).is_file(),name)
   self.assertEqual(len(set(c['proof_dependencies'])),len(c['proof_dependencies']))
  self.assertEqual(CS['BGS-BGS-001']['state'],'open');self.assertEqual(CS['BGS-TRACE-005']['state'],'open');self.assertIn('genuine half-period and full-period remain',CS['BGS-TRACE-2604']['boundary']);self.assertIn('no general converse from absence of a defect',CS['BGS-TRACE-2605']['boundary']);self.assertIn('no claim of component',CS['BGS-TRACE-2606']['boundary'].lower())
  self.assertEqual(len(M['normalizations']),1)
  for k,o in M['normalizations'].items():
   b=base64.b64decode((E/'originals'/(Path(k).name+'.original-base64.txt')).read_bytes());self.assertEqual(hashlib.sha256(b).hexdigest(),o['checkpoint_sha256']);self.assertEqual(b.count(b'\r'),1);self.assertEqual(b.count(b'{\rm between}'),1);pl=b.replace(b'{\rm between}',b'{\\rm between}');self.assertEqual(pl,(ROOT/k).read_bytes());self.assertEqual(sha(ROOT/k),o['maintained_sha256'])
  a=M['audit_whitespace_originals'];self.assertEqual(sha(ROOT/a['path']),a['sha256']);originals=j(ROOT/a['path']);self.assertEqual(len(originals),2)
  for name,o in originals.items():
   b=base64.b64decode(o['original_base64']);self.assertEqual(hashlib.sha256(b).hexdigest(),o['original_sha256']);pl=b'\n'.join(l.rstrip(b' \t') for l in b.split(b'\n')).rstrip(b'\n')+b'\n';self.assertEqual(pl,(ROOT/name).read_bytes());self.assertEqual(sha(ROOT/name),o['maintained_sha256'])
 def test_original_and_adapted_programs(self):
  self.assertEqual(len(A),4)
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
  z=j(E/'canonical_render.json');self.assertEqual(sha(ROOT/z['chapter']),z['chapter_sha256']);self.assertEqual(len(z['sources']),6);self.assertEqual({'BGS-TRACE-'+s['id'] for s in z['sources']},pids);self.assertEqual(sum(s['math_ast_count'] for s in z['sources']),418)
  for r in z['sources']:self.assertEqual(sha(ROOT/r['path']),r['source_sha256']);self.assertEqual(CS['BGS-TRACE-'+r['id']]['manuscript'],[z['chapter']])
  fr=j(E/'finite_replay.json')['runs'];self.assertEqual({r['claim'] for r in fr},pids);self.assertTrue(all(r['status']=='PASS' for r in fr));self.assertEqual(len(fr),32);self.assertEqual(sum(r['mode'].startswith('optimizer-refusal-') for r in fr),16);self.assertEqual(sum(r['mode']=='lean-warning-error' for r in fr),3)
  for x in A:
   hh=x['maintained_sha256'];ss=[z for z in fr if z['sha256']==hh and z['mode'].startswith('positive-')];orig=[z for z in fr if z['mode'].startswith('original-') and z['sha256']==x['original_sha256']];self.assertEqual(len(orig),1);self.assertEqual(len(ss),2);self.assertEqual(ss[0]['stdout'],ss[1]['stdout']);self.assertEqual(ss[0]['stdout'],orig[0]['stdout'])
  neg=j(E/'adverse_replay.json')['results'];self.assertEqual(len(neg),5);self.assertTrue(all(x['returncode'] and x['mutant_sha256']!=x['original_sha256'] for x in neg));broad=j(E/'originals/affine-proper-1-independent_broad_affine_replay.log.txt');self.assertEqual(broad['affine_cases'],480);self.assertEqual(broad['wrong_missing_reference_carry_detected'],240);self.assertEqual(broad['row_column_cases'],48);self.assertEqual(broad['impulse_stack_cases'],72);forward=j(E/'originals/forward-intensity-1-forward_intensity_replay.log.txt');self.assertEqual(forward['convex_entropy_cases'],144);self.assertLess(forward['maximum_normalized_entropy_error'],1e-12);self.assertEqual(forward['finite_gaussian_scaling_cases'],100)
  strict=j(E/'strict-pdf.json');self.assertGreater(strict['page_count'],6545);self.assertTrue(strict['sources_unchanged']);self.assertEqual(strict['forbidden_warnings'],[])
 def test_external_contracts(self):
  old=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_grothendieck_pointwise_memory_2600_2603.json')['records'];new=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_grothendieck_affine_zero_intensity_2604_2606.json')['records'];trim=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),199);self.assertEqual(list(map(trim,old)),list(map(trim,new)));self.assertEqual(list(x['direct_claim_dependencies'] for x in old),list(x['direct_claim_dependencies'] for x in new))
if __name__=='__main__':unittest.main()
