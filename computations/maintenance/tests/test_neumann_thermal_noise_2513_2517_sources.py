"""Exact staged source, scope, reversible presentation, replay and registry bindings."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/neumann_thermal_noise_resonance_2513_2517_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class ExactSources(unittest.TestCase):
 def test_assets_and_scope(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={f'BGS-TRACE-{i}' for i in range(2513,2518)};self.assertEqual(set(m['assets']),ids)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.NEUMANN_THERMAL_NOISE_TEX]);self.assertIn({'BGS-TRACE-2513': 'No uniformity', 'BGS-TRACE-2514': 'No extrapolation', 'BGS-TRACE-2515': 'not a result about iid', 'BGS-TRACE-2516': 'do not imply', 'BGS-TRACE-2517': 'Neither a particular'}[cid],row['boundary']);self.assertEqual(row['external_dependencies'],[])
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for p,r in m['normalizations'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha(ROOT/p),r['maintained_sha256']);lines=raw.split(b'\n');
   for c in r['changes']:lines[c['line']-1]+=c['suffix'].encode('ascii')
   self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),r['checkpoint_sha256'])
  self.assertEqual(sha(ROOT/audit.NEUMANN_THERMAL_NOISE_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2513', '2514', '2515', '2515', '2516', '2517']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[126, 134, 0, 0, 215, 103])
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
  old=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_native_resonance_dyson_resolvent_2508_2512.json').read_text())['records'];new=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_thermal_noise_resonance_2513_2517.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),197);self.assertEqual(len(new),197);self.assertEqual(list(map(p,old)),list(map(p,new)));self.assertEqual([x['direct_claim_dependencies'] for x in old],[x['direct_claim_dependencies'] for x in new])
 def test_original_proof_hashes(self):
  exact={'native_all_thermal_code_operator_spectrum_and_squeezing.md': '5e7df217f4bcf419c3ef30f1897d18844938046e56419b74b62dda3a92aeb358', 'native_uniform_heat_paths_clock_excess_through32.md': '1079590d1a1ef5a23e01c660ff30161addb853ffb87559c692d0c75a33d06c5b', 'native_colored_planck_uniform_noncentral_regularizer.md': 'b977e43ef0ce1200bdda80013995a5262f5ddab7dbf6eae9bd55b7e9e41eeb93', 'native_colored_time_pinching_marked_resonance_obstruction.md': '1865a2aab7f5fdfdc07493a45e5064bf3d6aeee6672843ed93aee832aa5660ff', 'native_quantitative_resonance_depth_and_angular_window.md': '02d7d669c353b2df6a17c9e55a1ebfb64e7ddb21787bbfa6f5a5c712b1ae6afa', 'native_centered_planck_full_late_law_and_small_ball.md': '0742fb8d14cd7357bcb9872d4835904ef1c45b2e25151dc55cd0701b0f02c8d6'};m=json.loads((E/'MANIFEST.json').read_text())
  for n,s in exact.items():
   f='mathematics/fixed-map/'+n;self.assertEqual(m['normalizations'].get(f,{}).get('checkpoint_sha256',sha(ROOT/f)),s)
if __name__=='__main__':unittest.main()
