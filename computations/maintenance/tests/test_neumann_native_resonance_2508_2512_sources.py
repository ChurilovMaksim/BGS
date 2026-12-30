"""Exact staged source, scope, reversible presentation, replay and registry bindings."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/neumann_native_resonance_dyson_resolvent_2508_2512_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class ExactSources(unittest.TestCase):
 def test_assets_and_scope(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={f'BGS-TRACE-{i}' for i in range(2508,2513)};self.assertEqual(set(m['assets']),ids)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.NEUMANN_DYSON_RESONANCE_TEX]);self.assertIn({'BGS-TRACE-2508':'not the unitary','BGS-TRACE-2509':'not statements along the unbounded tower','BGS-TRACE-2510':'No identification','BGS-TRACE-2511':'does not imply','BGS-TRACE-2512':'No uniformity'}[cid],row['boundary']);self.assertEqual(row['external_dependencies'],['EXT-LYONS-2014-DPP-DOMINATION', 'EXT-LINDVALL-1999-STRASSEN-ORDER-COUPLING', 'EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE', 'EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE', 'EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL'] if cid=='BGS-TRACE-2510' else [])
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for p,r in m['normalizations'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha(ROOT/p),r['maintained_sha256']);lines=raw.split(b'\n');
   for c in r['changes']:lines[c['line']-1]+=c['suffix'].encode('ascii')
   self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),r['checkpoint_sha256'])
  self.assertEqual(sha(ROOT/audit.NEUMANN_DYSON_RESONANCE_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2508','2509','2510','2510','2511','2512']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[259,141,73,97,0,0])
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*','['));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript','raw_html'])
 def test_replays_and_adaptations(self):
  a=json.loads((E/'verifier_adaptations.json').read_text())['adaptations'];self.assertEqual(len(a),5)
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
  self.assertEqual(sum(r['mode'].startswith('optimizer-refusal') for r in rr),20)
  ar=json.loads((E/'adverse_replay.json').read_text())['runs'];self.assertEqual(len(ar),5);self.assertTrue(all(x['exit']!=0 for x in ar))
 def test_metadata(self):
  old=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_native_perturbation_and_heat_frontier_2499_2507.json').read_text())['records'];new=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_native_resonance_dyson_resolvent_2508_2512.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),192);self.assertEqual(len(new),197);self.assertEqual(list(map(p,old)),list(map(p,new[:192])))
  extras=new[192:];self.assertEqual([x['id'] for x in extras],['EXT-LYONS-2014-DPP-DOMINATION', 'EXT-LINDVALL-1999-STRASSEN-ORDER-COUPLING', 'EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE', 'EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE', 'EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL'])
  observed={'EXT-LYONS-2014-DPP-DOMINATION': '476170f885edfe9b067101125299cee80b22a9e739d082d5d7e871bb6728dea7', 'EXT-BORODIN-RAINS-2005-EYNARD-MEHTA-FINITE': '0d2b2c947192c11482dc45edd913a761da26aea0fbbb341547b1e60ba7cf13d3', 'EXT-BORODIN-2009-EYNARD-MEHTA-MEASURE': '1db6c8baf8af6fb6811b593f2f47bea491187e51da406e6f2bd313937829d89f', 'EXT-KATORI-TANEMURA-2009-EXTENDED-SINE-KERNEL': '5a15724dad8d23826cd17b4317b65481c4d8ba6c64e7fdd40e693331ff4694ff'}
  for x in extras:
   self.assertEqual(x['direct_claim_dependencies'],['BGS-TRACE-2510']);o=x['source_observations'];self.assertEqual(o['locator'],x['accepted_registry_fields']['locator'])
   if x['id'] in observed:self.assertEqual(o['response_sha256'],observed[x['id']])
   else:self.assertEqual(o['primary_pages_reviewed'],[52,53]);self.assertNotIn('response_sha256',o)
if __name__=='__main__':unittest.main()
