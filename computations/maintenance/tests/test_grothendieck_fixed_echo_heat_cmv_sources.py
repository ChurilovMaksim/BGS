"""Exact staged source, scope, reversible presentation, replay and registry bindings."""
import ast,hashlib,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_fixed_echo_heat_cmv_2481_2486_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class ExactSources(unittest.TestCase):
 def test_assets_and_scope(self):
  m=json.loads((E/'MANIFEST.json').read_text());ids={f'BGS-TRACE-{i}' for i in range(2481,2487)};self.assertEqual(set(m['assets']),ids)
  rows={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for cid in ids:
   row=rows[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_FIXED_ECHO_HEAT_TEX]);self.assertIn('J2',row['boundary']);
   for p,digest in m['assets'][cid].items():self.assertEqual(sha(ROOT/p),digest)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,m['assets'][cid])
  for p,r in m['normalizations'].items():
   raw=(ROOT/p).read_bytes();self.assertEqual(sha(ROOT/p),r['maintained_sha256']);lines=raw.split(b'\n');
   for c in r['changes']:lines[c['line']-1]+=c['suffix'].encode('ascii')
   self.assertEqual(hashlib.sha256(b'\n'.join(lines)).hexdigest(),r['checkpoint_sha256'])
  self.assertEqual(sha(ROOT/audit.GROTH_FIXED_ECHO_HEAT_TEX),m['chapter_sha256']);self.assertEqual(sha(E/'canonical_render.json'),m['canonical_render_sha256']);self.assertEqual(sha(E/'finite_replay.json'),m['finite_replay_sha256'])
  render=json.loads((E/'canonical_render.json').read_text());self.assertEqual([x['id'] for x in render['sources']],['2481','2481','2482','2483','2483','2484','2485','2486']);self.assertEqual([x['math_ast_count'] for x in render['sources']],[0,0,20,346,182,0,0,207])
  for p in render['sources']:
   raw=(ROOT/p['path']).read_bytes();self.assertEqual(sha(ROOT/p['path']),p['source_sha256']);e=p['presentation_escaping'];self.assertEqual(e['source_sha256'],sha(ROOT/p['path']));new=list(raw.decode())
   for offset in reversed(e['inserted_escape_original_unicode_offsets']):self.assertIn(new[offset],('_','*','['));new.insert(offset,'\\')
   self.assertEqual(hashlib.sha256(''.join(new).encode()).hexdigest(),e['presentation_sha256'])
 def test_replays_and_adaptations(self):
  a=json.loads((E/'verifier_adaptations.json').read_text())['adaptations'];self.assertEqual(len(a),8)
  for x in a:
   self.assertEqual(sha(ROOT/x['original']),x['original_sha256']);self.assertEqual(sha(ROOT/x['maintained']),x['maintained_sha256']);self.assertTrue(is_root_python_check(ROOT/x['maintained']));self.assertFalse(any(isinstance(n,ast.Assert) for n in ast.walk(ast.parse((ROOT/x['maintained']).read_text()))))
   original=(ROOT/x['original']).read_text();expected=ast.parse(original)
   class Explicit(ast.NodeTransformer):
    def visit_Assert(self,n):
     msg=n.msg if n.msg else ast.Constant('original finite predicate failed at line '+str(n.lineno));return ast.copy_location(ast.If(test=ast.UnaryOp(op=ast.Not(),operand=n.test),body=[ast.Raise(exc=ast.Call(func=ast.Name(id='RuntimeError',ctx=ast.Load()),args=[msg],keywords=[]))],orelse=[]),n)
   for c in x['changes']:
    if c['kind']=='assert_AST_to_explicit_runtime_error':
     self.assertEqual(sum(isinstance(n,ast.Assert) for n in ast.walk(expected)),c['count']);expected=Explicit().visit(expected);ast.fix_missing_locations(expected)
    elif c['kind']=='optimizer_refusal':
     guard=ast.parse("if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n");expected.body=guard.body+expected.body
    elif c['kind']=='canonical_same_directory_import':
     old=ast.parse(c['old'],mode='eval').body;new=ast.parse(c['new'],mode='eval').body
     class RelocateImport(ast.NodeTransformer):
      def visit_Call(self,n):
       if ast.dump(n,include_attributes=False)==ast.dump(old,include_attributes=False):return ast.copy_location(new,n)
       return self.generic_visit(n)
     self.assertEqual(sum(ast.dump(t,include_attributes=False)==ast.dump(old,include_attributes=False) for t in ast.walk(expected)),1);expected=RelocateImport().visit(expected)
    else:self.fail('Unexpected adaptation')
   self.assertEqual(ast.dump(expected,include_attributes=False),ast.dump(ast.parse((ROOT/x['maintained']).read_text()),include_attributes=False))
  rr=json.loads((E/'finite_replay.json').read_text())['runs'];self.assertTrue(all(x['status']=='PASS' for x in rr))
  for x in a:
   modes={r['mode']:r for r in rr if r['mode'].endswith(x['tag'])};self.assertEqual(modes['positive-normal-'+x['tag']]['stdout'],modes['positive-repeat-'+x['tag']]['stdout']);self.assertEqual(modes['positive-normal-'+x['tag']]['stdout'],modes['original-normal-'+x['tag']]['stdout'])
  self.assertEqual(sum(r['mode'].startswith('optimizer-refusal') for r in rr),32)
  ar=json.loads((E/'adverse_replay.json').read_text())['runs'];self.assertEqual(len(ar),41);self.assertEqual(sum('case' in x for x in ar),35);self.assertEqual(sum(x.get('mode')=='actual_scientific_predicate_false_control' for x in ar),6);self.assertTrue(all(x['exit']!=0 for x in ar))
 def test_metadata(self):
  old=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_fixed_micro_retrospective_2480.json').read_text())['records'];new=json.loads((ROOT/'evidence/source_metadata/registry_metadata_20261230_grothendieck_fixed_echo_heat_cmv_2481_2486.json').read_text())['records'];p=lambda x:{k:v for k,v in x.items() if k not in ('direct_claim_dependencies','transitive_claim_dependencies')};self.assertEqual(len(old),187);self.assertEqual(len(new),189);self.assertEqual(list(map(p,old)),list(map(p,new[:len(old)])))
if __name__=='__main__':unittest.main()
