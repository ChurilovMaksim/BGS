"""Exact source bindings, verifier adaptation and local finite-evidence boundary."""
import ast,hashlib,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
E=ROOT/'evidence/research/grothendieck_fermionic_pauli_saturation_2621_20261231'
CID='BGS-TRACE-2621'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def sha_b(b):return hashlib.sha256(b).hexdigest()
M=j(E/'MANIFEST.json');A=j(E/'verifier_adaptations.json');CS={r['id']:r for r in j(ROOT/'record/claims.json')['claims']}
class Tests(unittest.TestCase):
 def test_source_closure(self):
  self.assertEqual(M['base_commit'],'b33463127a5ade92979ec8a485197d3137ad1352')
  self.assertEqual(M['base_tree'],'708bba9f9bebcdacde810f481b303ad5a14b711a')
  a=M['assets'][CID];c=CS[CID];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[]);self.assertEqual(c['dependencies'],[])
  for name,h in a.items():self.assertEqual(sha(ROOT/name),h,name)
  for name in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(name,a)
  for name in c['evidence']:self.assertTrue((ROOT/name).is_file(),name)
  self.assertEqual(CS['BGS-BGS-001']['state'],'open');self.assertEqual(CS['BGS-TRACE-005']['state'],'open');self.assertIn('No construction for the frozen BGS spectral law',c['boundary'])
 def test_verifier_adapter(self):
  bs=[(ROOT/x).read_text() for x in A['originals']];self.assertEqual([sha_b(x.encode()) for x in bs],A['original_sha256'])
  self.assertEqual(bs[1].count(A['removed_import']),1);s=bs[1].replace(A['removed_import'],'');rn=A['tv_rng_namespace_rename'];s,n=re.subn(r'\b'+rn['old']+r'\b',rn['new'],s);self.assertEqual(n,rn['count'])
  combined=bs[0]+'\n'+s+'\n'+bs[2];self.assertEqual(sha_b(combined.encode()),A['combined_sha256']);t=ast.parse(combined);self.assertEqual(sum(isinstance(x,ast.Assert) for x in ast.walk(t)),A['assert_count'])
  class Explicit(ast.NodeTransformer):
   def visit_Assert(self,n):
    msg=n.msg or ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
  t=Explicit().visit(t);ast.fix_missing_locations(t);t.body=ast.parse("if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n").body+t.body
  maintained=ROOT/A['maintained'];self.assertEqual(sha(maintained),A['maintained_sha256']);self.assertEqual(ast.dump(ast.parse(maintained.read_text())),ast.dump(t));self.assertFalse(any(isinstance(x,ast.Assert) for x in ast.walk(t)))
 def test_article_and_replays(self):
  z=j(E/'canonical_render.json');self.assertEqual(sha(ROOT/z['chapter']),z['chapter_sha256']);self.assertEqual(len(z['sources']),2)
  for r in z['sources']:self.assertEqual(sha(ROOT/r['path']),r['source_sha256']);self.assertEqual(CS['BGS-TRACE-'+r['id']]['manuscript'],[z['chapter']])
  fr=j(E/'finite_replay.json')['runs'];self.assertTrue(all(r['status']=='PASS' for r in fr));self.assertEqual(len(fr),12);self.assertEqual(sum(r['mode'].startswith('optimizer-refusal-') for r in fr),4)
  rr={r['mode']:r for r in fr};self.assertEqual(rr['positive-normal']['stdout'],rr['positive-repeat']['stdout']);self.assertEqual(rr['positive-normal']['stdout'],rr['original-tv-and-pauli']['stdout']+rr['original-exact-fisher']['stdout'])
  self.assertEqual(sum(r['stdout'].count('depends on axioms:') for r in fr if r['mode']=='lean-warning-error'),13)
  neg=j(E/'adverse_replay.json')['results'];self.assertEqual(len(neg),2);self.assertTrue(all(x['returncode'] and x['mutant_sha256']!=x['original_sha256'] for x in neg))
  strict=j(E/'strict-pdf.json');self.assertGreater(strict['page_count'],6600);self.assertTrue(strict['sources_unchanged']);self.assertEqual(strict['forbidden_warnings'],[])

if __name__=='__main__':unittest.main()
