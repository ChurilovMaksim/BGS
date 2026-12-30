"""Exact staged source, scope, reversible presentation, replay and registry bindings."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/neumann_reviewed_frontier_2493_2498_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class ExactSources(unittest.TestCase):
 def test_assets_and_scope(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={f'BGS-TRACE-{i}' for i in range(2493,2499)};self.assertEqual(set(m['assets']),ids)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.NEUMANN_REVIEWED_FRONTIER_TEX]);self.assertIn({'BGS-TRACE-2493':'not evaluated','BGS-TRACE-2494':'no unmarked','BGS-TRACE-2495':'not the literal native map','BGS-TRACE-2496':'do not exclude','BGS-TRACE-2497':'not evaluated','BGS-TRACE-2498':'no operator-norm'}[cid],row['boundary']);self.assertEqual(row['external_dependencies'],['EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG','EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN','EXT-TRACY-WIDOM-1994-FINITE-HERMITE-PROJECTION'] if cid=='BGS-TRACE-2495' else [])
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for p,r in m['normalizations'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha(ROOT/p),r['maintained_sha256']);lines=raw.split(b'\n');
   for c in r['changes']:lines[c['line']-1]+=c['suffix'].encode('ascii')
   self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),r['checkpoint_sha256'])
  self.assertEqual(sha(ROOT/audit.NEUMANN_REVIEWED_FRONTIER_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2493','2494','2495','2495','2496','2497','2497','2498']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[203,0,3,282,0,99,0,13])
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*','['));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript','raw_html'])
 def test_replays_and_adaptations(self):
  a=json.loads((E/'verifier_adaptations.json').read_text())['adaptations'];self.assertEqual(len(a),7)
  for x in a:
   self.assertEqual(sha(ROOT/x['original']),x['original_sha256']);self.assertEqual(sha(ROOT/x['maintained']),x['maintained_sha256']);self.assertTrue(is_root_python_check(ROOT/x['maintained']));self.assertFalse(any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse((ROOT/x['maintained']).read_text()))))
   expected=ast.parse((ROOT/x['original']).read_text())
   class Explicit(ast.NodeTransformer):
    def visit_Assert(self,n):
     msg=n.msg if n.msg else ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
   for c in x['changes']:
    if c['kind']=='assert_AST_to_explicit_runtime_error':
     self.assertEqual(sum(isinstance(n,ast.Assert) for n in ast.walk(expected)),c['count']);expected=Explicit().visit(expected);ast.fix_missing_locations(expected)
    elif c['kind']=='optimizer_refusal':
     guard=ast.parse("if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n");expected.body=guard.body+expected.body
    elif c['kind']=='remove_redundant_sibling_json_write':
     node=ast.parse(c['original_line']).body[0];d=ast.dump(node,include_attributes=False);self.assertEqual(sum(ast.dump(t,include_attributes=False)==d for t in expected.body),1);expected.body=[t for t in expected.body if ast.dump(t,include_attributes=False)!=d];self.assertIn("Path(__file__).with_suffix('.json').write_text(",c['original_line'])
    else:self.fail('Unexpected adaptation')
   self.assertEqual(ast.dump(expected,include_attributes=False),ast.dump(ast.parse((ROOT/x['maintained']).read_text()),include_attributes=False))
  rr=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertTrue(all(x['status']=='PASS' for x in rr))
  for x in a:
   modes={r['mode']:r for r in rr if r['mode'].endswith(x['tag'])};self.assertEqual(modes['positive-normal-'+x['tag']]['stdout'],modes['positive-repeat-'+x['tag']]['stdout']);self.assertEqual(modes['positive-normal-'+x['tag']]['stdout'],modes['original-normal-'+x['tag']]['stdout'])
  self.assertEqual(sum(r['mode'].startswith('optimizer-refusal') for r in rr),28)
  ar=json.loads((E/'adverse_replay.json').read_text())['runs'];self.assertEqual(len(ar),7);self.assertTrue(all(x['exit']!=0 for x in ar))
 def test_metadata(self):
  old=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_forward_heat_2490_2492.json').read_text())['records'];new=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_reviewed_frontier_2493_2498.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),190);self.assertEqual(len(new),192);self.assertEqual(list(map(p,old)),list(map(p,new[:-2])));self.assertEqual([x['direct_claim_dependencies'] for x in new[-2:]],[['BGS-TRACE-2495']]*2);self.assertEqual([x['source_observations']['response_sha256'] for x in new[-2:]],['00176d826386a370d21b1f0f3bed610ff8922ed04feaeb64f9a287fd69b216a0','3188e323c9210cf5f73118c9232f718313454accf732716bb8919296ea6ff249'])
if __name__=='__main__':unittest.main()
