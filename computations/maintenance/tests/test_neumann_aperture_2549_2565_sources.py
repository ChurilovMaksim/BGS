"""Bindings and fail-closed scope controls for the exact recovered native/heat package."""
import ast,hashlib,json,re,unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; E=ROOT/'evidence/research/neumann_aperture_rigidity_and_native_primitive_2549_2565_20261231'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
M=j(E/'MANIFEST.json');A=j(E/'verifier_adaptations.json')['adaptations'];CS={r['id']:r for r in j(ROOT/'record/claims.json')['claims']};pids={f'BGS-TRACE-{i}' for i in range(2549,2566)}
class Tests(unittest.TestCase):
 def test_source_closure(self):
  self.assertEqual(M['base_tree'],'bbd4ab294e50c9991b57d0c32f6b4c86fdfde648');self.assertEqual(set(M['assets']),pids)
  for cid,a in M['assets'].items():
   c=CS[cid];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[])
   for name,h in a.items():self.assertEqual(sha(ROOT/name),h,name)
   for name in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(name,a)
   for name in c['evidence']:self.assertTrue((ROOT/name).is_file(),name)
   self.assertEqual(len(set(c['proof_dependencies'])),len(c['proof_dependencies']))
  self.assertEqual(CS['BGS-BGS-001']['state'],'open');self.assertEqual(CS['BGS-TRACE-005']['state'],'open');self.assertIn('iterated order',CS['BGS-TRACE-2550']['boundary']);self.assertIn('integrable shear',CS['BGS-TRACE-2554']['boundary']);self.assertIn('levels 34 through 45',CS['BGS-TRACE-2562']['boundary']);self.assertIn('fixed symplectic dimension',CS['BGS-TRACE-2564']['boundary'])
  self.assertEqual(set(M['normalizations']),set(M['exact_utf8_attachment_archive']))
  for k,o in M['exact_utf8_attachment_archive'].items():
   b=o['original_utf8'].encode();self.assertEqual(hashlib.sha256(b).hexdigest(),M['normalizations'][k]['checkpoint_sha256']);pl=b'\n'.join(l.rstrip(b' \t') for l in b.split(b'\n'));pl=pl.rstrip(b'\n')+b'\n' if pl.endswith(b'\n\n') else pl;self.assertEqual(pl,(ROOT/k).read_bytes())
 def test_original_and_adapted_programs(self):
  self.assertEqual(len(A),17)
  for x in A:
   p=ROOT/x['original'];s=M['exact_utf8_attachment_archive'].get(x['original'],{}).get('original_utf8',p.read_text());self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),x['original_sha256']);b=ast.parse(s);self.assertEqual(x['maintained_sha256'],sha(ROOT/x['maintained']))
   for ch in x['changes']:
    k=ch['kind']
    if k=='owner_exact_proof_resolver':
     import difflib
     owner=(ROOT/ch['portable']).read_bytes();self.assertEqual(sha(ROOT/ch['portable']),ch['sha256']);self.assertIn(ch['sha256'],{'588dc8607d81e43d2e56fc5d3d17d2f2451ded9c68c33f3f79ff00e432e68162','776b4f5f4bc13aebb82f1fba20913c2052d198768e2fed96e1f643936a52298d','dbcd6d20668413e44bba02557e3c75409a2790eb4ec0f5c1d2ce517568a760d5'});self.assertEqual(sha(ROOT/ch['receipt']),ch['receipt_sha256']);self.assertEqual(sha(ROOT/ch['proof']),ch['proof_sha256']);self.assertIn(ch['proof_sha256'],s);self.assertIn(ch['proof_sha256'],owner.decode());self.assertEqual(ch['original_sha256'],x['original_sha256'])
     ops=[list(q) for q in difflib.SequenceMatcher(a=s.splitlines(keepends=True),b=owner.decode().splitlines(keepends=True),autojunk=False).get_opcodes() if q[0]!='equal'];self.assertEqual(ch['opcodes'],ops);self.assertTrue(all(j<23 and l<33 for _,i,j,k,l in ops));b=ast.parse(owner)
    elif k=='assert_AST_to_explicit_runtime_error':
     self.assertEqual(sum(isinstance(n,ast.Assert) for n in ast.walk(b)),ch['count'])
     class Explicit(ast.NodeTransformer):
      def visit_Assert(self,n):
       msg=n.msg or ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
     b=Explicit().visit(b);ast.fix_missing_locations(b)
    elif k=='optimizer_refusal':b.body=ast.parse("if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n").body+b.body
    elif k=='remove_redundant_sibling_json_write':
     node=ast.dump(ast.parse(ch['original_line']).body[0]);self.assertEqual(sum(ast.dump(z)==node for z in b.body),1);self.assertIn("with_suffix('.json').write_text(",ch['original_line']);b.body=[z for z in b.body if ast.dump(z)!=node]
    elif k=='canonical_frozen_proof_locator':
     self.assertEqual(sha(ROOT/ch['proof']),ch['sha256']);old=ast.dump(ast.parse(ch['before'],mode='eval').body);new=ast.parse(ch['after'],mode='eval').body
     self.assertEqual(sum(ast.dump(z)==old for z in ast.walk(b)),1)
     class Move(ast.NodeTransformer):
      def visit_Call(self,z):return new if ast.dump(z)==old else self.generic_visit(z)
     b=Move().visit(b)
    elif k=='canonical_frozen_binary_path':
     self.assertIn(ch['sha256'],{'7be9738ebcf15d141f7aaf4fe1e2fb9a736755ec3c779a9ea5d8d90f944c3ce8','ab222a076cecfe282120334c1c44cd0ed246901a3367a308ffa1d062f97e7843'});self.assertEqual(sha(ROOT/ch['proof']),ch['sha256']);old=ast.dump(ast.parse(ch['before'],mode='eval').body);new=ast.parse(ch['after'],mode='eval').body;self.assertEqual(sum(ast.dump(z)==old for z in ast.walk(b)),1)
     class MoveBin(ast.NodeTransformer):
      def visit_BinOp(self,z):return new if ast.dump(z)==old else self.generic_visit(z)
     b=MoveBin().visit(b)
    else:self.fail(k)
   dest=ast.parse((ROOT/x['maintained']).read_text());self.assertFalse(any(isinstance(z,ast.Assert) for z in ast.walk(dest)));self.assertEqual(ast.dump(b),ast.dump(dest))
 def test_article_and_replays(self):
  z=j(E/'canonical_render.json');self.assertEqual(sha(ROOT/z['chapter']),z['chapter_sha256']);self.assertEqual(len(z['sources']),17);self.assertEqual({s['id'] for s in z['sources']},pids);self.assertEqual(sum(s['inline_count']+s['display_count'] for s in z['sources']),2446)
  for r in z['sources']:
   self.assertEqual(sha(ROOT/r['path']),r['source_sha256']);self.assertEqual(CS[r['id']]['manuscript'],[z['chapter']])
   t=(ROOT/r['path']).read_text();pairs=[(s.startswith(r'\['),s[2:-2]) for s in re.findall(r'\\\[.*?\\\]|\\\(.*?\\\)',t,flags=re.S)];self.assertEqual(hashlib.sha256(json.dumps(pairs,ensure_ascii=False).encode()).hexdigest(),r['ordered_math_sha256'])
  fr=j(E/'finite_replay.json')['runs'];self.assertEqual({r['claim'] for r in fr},pids);self.assertTrue(all(r['status']=='PASS' for r in fr));self.assertEqual(sum(r['mode'].startswith('optimizer-refusal-') for r in fr),68);self.assertEqual(sum(r['mode']=='lean' for r in fr),17)
  for x in A:
   cc='BGS-TRACE-'+x['tag'].split('-')[0];hh=x['maintained_sha256'];ss={z['mode']:z['stdout'] for z in fr if z['claim']==cc and z['source_sha256']==hh};orig=[z for z in fr if z['mode']=='original' and z['claim']==cc and z['source_sha256']==x['original_sha256']];self.assertEqual(len(orig),1);self.assertEqual(ss['maintained'],ss['maintained-repeat']);self.assertEqual(ss['maintained'],orig[0]['stdout'])
  neg=j(E/'adverse_replay.json')['runs'];self.assertEqual(len(neg),17);self.assertTrue(all(x['exit'] and x['mutant_sha256']!=x['source_sha256'] for x in neg));a=j(E/'review_receipts.json')['rows'];self.assertEqual({v['id'] for v in a},pids)
  for v in a:self.assertTrue(v['signed_source_reviews'] and v['independent_runs']);self.assertTrue(all(x['status']=='PASS' and x['exit']==0 for x in v['independent_runs']))
 def test_external_contracts(self):
  old=j(ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_free_shift_2542_2548.json')['records'];new=j(ROOT/'evidence/source_metadata/registry_metadata_20261231_neumann_aperture_2549_2565.json')['records'];trim=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),198);self.assertEqual(list(map(trim,old)),list(map(trim,new)));self.assertEqual(list(x['direct_claim_dependencies'] for x in old[:-1]),list(x['direct_claim_dependencies'] for x in new[:-1]));self.assertEqual(new[-1]['direct_claim_dependencies'],['BGS-TRACE-2524','BGS-TRACE-2533']);self.assertEqual(CS['BGS-FLOW-014']['external_dependencies'],['EXT-KLZF-2022']);self.assertIn('BGS-FLOW-014',CS['BGS-TRACE-2550']['dependencies'])
if __name__=='__main__':unittest.main()
