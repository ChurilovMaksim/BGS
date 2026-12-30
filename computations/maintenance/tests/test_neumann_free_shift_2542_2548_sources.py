"""Bindings and fail-closed scope controls for the exact recovered native/heat package."""
import ast,hashlib,json,re,unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; E=ROOT/'evidence/research/neumann_free_shift_and_density_2542_2548_20261230'
def j(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
M=j(E/'MANIFEST.json');A=j(E/'verifier_adaptations.json')['adaptations'];CS={r['id']:r for r in j(ROOT/'record/claims.json')['claims']};pids={f'BGS-TRACE-{i}' for i in range(2542,2549)}
class Tests(unittest.TestCase):
 def test_source_closure(self):
  self.assertEqual(M['base_tree'],'3f838e55f1b382008fe20bd017cf5f5366472ea3');self.assertEqual(set(M['assets']),pids)
  for cid,a in M['assets'].items():
   c=CS[cid];self.assertEqual(c['state'],'proved');self.assertEqual(c['external_dependencies'],[])
   for name,h in a.items():self.assertEqual(sha(ROOT/name),h,name)
   for name in c['proof_dependencies']+c['verifiers']+c['formalization']+[c['source']]:self.assertIn(name,a)
   for name in c['evidence']:self.assertTrue((ROOT/name).is_file(),name)
   self.assertEqual(len(set(c['proof_dependencies'])),len(c['proof_dependencies']))
  self.assertEqual(CS['BGS-BGS-001']['state'],'open');self.assertEqual(CS['BGS-TRACE-005']['state'],'open');self.assertIn('positive',CS['BGS-TRACE-2548']['boundary']);self.assertIn('not necessarily at its endpoint',CS['BGS-TRACE-2543']['boundary']);self.assertIn('not a guarantee at a single date',CS['BGS-TRACE-2547']['boundary']);self.assertIn('same-index spectator',CS['BGS-TRACE-2544']['boundary'])
  self.assertEqual(set(M['normalizations']),set(M['exact_utf8_attachment_archive']))
  for k,o in M['exact_utf8_attachment_archive'].items():
   b=o['original_utf8'].encode();self.assertEqual(hashlib.sha256(b).hexdigest(),M['normalizations'][k]['checkpoint_sha256']);pl=b'\n'.join(l.rstrip(b' \t') for l in b.split(b'\n'));pl=pl.rstrip(b'\n')+b'\n' if pl.endswith(b'\n\n') else pl;self.assertEqual(pl,(ROOT/k).read_bytes())
 def test_original_and_adapted_programs(self):
  self.assertEqual(len(A),7)
  for x in A:
   p=ROOT/x['original'];s=M['exact_utf8_attachment_archive'].get(x['original'],{}).get('original_utf8',p.read_text());self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),x['original_sha256']);b=ast.parse(s);self.assertEqual(x['maintained_sha256'],sha(ROOT/x['maintained']))
   for ch in x['changes']:
    k=ch['kind']
    if k=='assert_AST_to_explicit_runtime_error':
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
  z=j(E/'canonical_render.json');self.assertEqual(sha(ROOT/z['chapter']),z['chapter_sha256']);self.assertEqual(len(z['sources']),7);self.assertEqual({s['id'] for s in z['sources']},pids);self.assertEqual(sum(s['inline_count']+s['display_count'] for s in z['sources']),1307)
  for r in z['sources']:
   self.assertEqual(sha(ROOT/r['path']),r['source_sha256']);self.assertEqual(CS[r['id']]['manuscript'],[z['chapter']])
   t=(ROOT/r['path']).read_text();pairs=[(s.startswith(r'\['),s[2:-2]) for s in re.findall(r'\\\[.*?\\\]|\\\(.*?\\\)',t,flags=re.S)];self.assertEqual(hashlib.sha256(json.dumps(pairs,ensure_ascii=False).encode()).hexdigest(),r['ordered_math_sha256'])
  fr=j(E/'finite_replay.json')['runs'];self.assertEqual({r['claim'] for r in fr},pids);self.assertTrue(all(r['status']=='PASS' for r in fr));self.assertEqual(sum(r['mode'].startswith('optimizer-refusal-') for r in fr),28);self.assertEqual(sum(r['mode']=='lean' for r in fr),7)
  for x in A:
   cc='BGS-TRACE-'+x['tag'].split('-')[0];hh=x['maintained_sha256'];ss={z['mode']:z['stdout'] for z in fr if z['claim']==cc and z['source_sha256']==hh};orig=[z for z in fr if z['mode']=='original' and z['claim']==cc and z['source_sha256']==x['original_sha256']];self.assertEqual(len(orig),1);self.assertEqual(ss['maintained'],ss['maintained-repeat']);self.assertEqual(ss['maintained'],orig[0]['stdout'])
  neg=j(E/'adverse_replay.json')['runs'];self.assertEqual(len(neg),7);self.assertTrue(all(x['exit'] and x['mutant_sha256']!=x['source_sha256'] for x in neg));a=j(E/'review_receipts.json')['rows'];self.assertEqual({v['id'] for v in a},pids)
  for v in a:self.assertTrue(v['signed_source_reviews'] and v['independent_runs']);self.assertTrue(all(x['status']=='PASS' and x['exit']==0 for x in v['independent_runs']))
 def test_external_contracts(self):
  old=j(ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_recovered_2526_2541.json')['records'];new=j(ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_free_shift_2542_2548.json')['records'];trim=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),198);self.assertEqual(list(map(trim,old)),list(map(trim,new)));self.assertEqual(list(x['direct_claim_dependencies'] for x in old[:-1]),list(x['direct_claim_dependencies'] for x in new[:-1]));self.assertEqual(new[-1]['direct_claim_dependencies'],['BGS-TRACE-2524','BGS-TRACE-2533']);self.assertEqual(CS['BGS-FLOW-014']['external_dependencies'],['EXT-KLZF-2022']);self.assertIn('BGS-FLOW-014',CS['BGS-TRACE-2548']['dependencies'])
if __name__=='__main__':unittest.main()
