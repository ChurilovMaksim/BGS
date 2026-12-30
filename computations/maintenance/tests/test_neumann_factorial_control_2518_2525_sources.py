"""Exact staged source, scope, reversible presentation, replay and registry bindings."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/neumann_factorial_diffusion_control_2518_2525_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class ExactSources(unittest.TestCase):
 def test_assets_and_scope(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={f'BGS-TRACE-{i}' for i in range(2518,2526)};self.assertEqual(set(m['assets']),ids)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.NEUMANN_FACTORIAL_CONTROL_TEX]);self.assertIn({'BGS-TRACE-2518': 'does not establish', 'BGS-TRACE-2519': 'no dimension-uniform', 'BGS-TRACE-2520': 'not a spacing law', 'BGS-TRACE-2521': 'do not identify', 'BGS-TRACE-2522': 'Neither identifies', 'BGS-TRACE-2523': 'No bounded-noise-time', 'BGS-TRACE-2524': 'does not identify', 'BGS-TRACE-2525': 'does not give'}[cid],row['boundary']);self.assertEqual(row['external_dependencies'],['EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION'] if cid=='BGS-TRACE-2524' else [])
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for p,r in m['normalizations'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha(ROOT/p),r['maintained_sha256']);lines=raw.split(b'\n');
   for c in r['changes']:lines[c['line']-1]+=c['suffix'].encode('ascii')
   self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),r['checkpoint_sha256'])
  self.assertEqual(sha(ROOT/audit.NEUMANN_FACTORIAL_CONTROL_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2518', '2519', '2520', '2521', '2522', '2523', '2524', '2525']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[0, 170, 215, 204, 152, 160, 148, 9])
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*','['));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256']);self.assertEqual(e['disabled_markup_extensions'],['superscript','subscript','raw_html'])
 def test_lossless_utf8_original_attachments(self):
  m=json.loads((E/'MANIFEST.json').read_text());archive=m['exact_utf8_attachment_archive'];self.assertEqual(set(archive),set(m['normalizations']))
  for p,original in archive.items():
   raw=original['original_utf8'].encode();self.assertEqual(hashlib.sha256(raw).hexdigest(),original['original_sha256']);self.assertEqual(original['original_sha256'],m['normalizations'][p]['checkpoint_sha256']);self.assertEqual(b'\n'.join(v.rstrip(b' \t') for v in raw.split(b'\n')),(ROOT/p).read_bytes())
 def test_replays_and_adaptations(self):
  a=json.loads((E/'verifier_adaptations.json').read_text())['adaptations'];self.assertEqual(len(a),8)
  for x in a:
   self.assertEqual(json.loads((E/'MANIFEST.json').read_text())['normalizations'].get(x['original'],{}).get('checkpoint_sha256',sha(ROOT/x['original'])),x['original_sha256']);self.assertEqual(sha(ROOT/x['maintained']),x['maintained_sha256']);self.assertTrue(is_root_python_check(ROOT/x['maintained']));self.assertFalse(any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse((ROOT/x['maintained']).read_text()))))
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
    elif c['kind']=='canonical_frozen_proof_locator':
     self.assertEqual(sha(ROOT/c['proof']),c['sha256']);old=ast.parse(c['before'],mode='eval').body;new=ast.parse(c['after'],mode='eval').body;self.assertEqual(sum(ast.dump(t)==ast.dump(old) for t in ast.walk(expected)),1)
     class Relocate(ast.NodeTransformer):
      def visit_Call(self,n):return new if ast.dump(n)==ast.dump(old) else self.generic_visit(n)
     expected=Relocate().visit(expected)
    else:self.fail('Unexpected adaptation')
   self.assertEqual(ast.dump(expected,include_attributes=False),ast.dump(ast.parse((ROOT/x['maintained']).read_text()),include_attributes=False))
  rr=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertTrue(all(x['status']=='PASS' for x in rr))
  for x in a:
   modes={r['mode']:r for r in rr if r['mode'].endswith(x['tag'])};self.assertEqual(modes['positive-normal-'+x['tag']]['stdout'],modes['positive-repeat-'+x['tag']]['stdout']);self.assertEqual(modes['positive-normal-'+x['tag']]['stdout'],modes['original-normal-'+x['tag']]['stdout'])
  self.assertEqual(sum(r['mode'].startswith('optimizer-refusal') for r in rr),32)
  ar=json.loads((E/'adverse_replay.json').read_text())['runs'];self.assertEqual(len(ar),8);self.assertTrue(all(x['exit']!=0 for x in ar))
 def test_metadata(self):
  old=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_thermal_noise_resonance_2513_2517.json').read_text())['records'];new=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_neumann_factorial_diffusion_control_2518_2525.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),197);self.assertEqual(len(new),198);self.assertEqual(list(map(p,old)),list(map(p,new[:197])));self.assertEqual(new[-1]['id'],'EXT-LIU-2026-COMMON-RANK-TWO-SCALAR-COMPRESSION');self.assertEqual(new[-1]['direct_claim_dependencies'],['BGS-TRACE-2524']);self.assertEqual(new[-1]['source_observations']['response_sha256'],'574807c50f6b5323216895eb2fbf8a9250259b146b28155a27fe63c269e770d6')
 def test_original_proof_hashes(self):
  exact={**{'native_true_quenched_factorial_hierarchy_and_equal_order_transfer.md': '507dd9de4ebad3535800c2d45df4b8596f6a90e4164e99284133cffd72cd403f', 'native_planck_phase_velocity_noise_diffusion_and_exact_channel.md': '0dbb27fc8a79ecf40a0f2eb0b5f45ea10cdde1153d75daf8c25c6688c5fff548', 'native_exponential_deep_resonance_law_and_harmonic_strip_angular_transfer.md': '4541c409c462553e4abcca9dc83366cc738d1dce0a4827074e07a3010368b068', 'native_full_signed_planck_contact_trace_flat_diagonal_and_logn_clock.md': 'cbf0103ee11aaf9c47481a121a5f48badf6a20fa37de6145222df2d83269e14d', 'native_exterior_w6_heated_prefix_compensation.md': 'd5097b5dbd810d5d07570baef07162854b35d7054405464e4488bfa429c1a3bb', 'native_four_mode_polynomial_control_gap_and_global_heat_mixing.md': '6c87cabca2747fa47f1f31776f902813c7ab7a7fda343bb7ceb07b5d469d33b7', 'native_critical_planck_rank_linear_splitting_and_nonlinear_cluster_crowding.md': '0e062f5b5cb66289ec45433dbbd5010d1128af1637dcc22f4ce5619fe62bb6fb', 'native_microscopic_planck_aperture_affine_return_budget.md': '055ff251844bdde2c1be515a8baf9007ccdfd4162036b0681986a6a991049729'}};m=json.loads((E/'MANIFEST.json').read_text())
  for n,s in exact.items():
   f='mathematics/fixed-map/'+n;self.assertEqual(m['normalizations'].get(f,{}).get('checkpoint_sha256',sha(ROOT/f)),s)
if __name__=='__main__':unittest.main()
