"""Exact recovered physical frontier source, finite replay and formal import bindings."""
import hashlib,json,tempfile,unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/grothendieck_recovered_hilbert_2387_2397_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class RecoveredHilbert(unittest.TestCase):
 def test_registered_source_and_execution_binding(self):
  manifest=json.loads((E/'MANIFEST.json').read_text());assets=manifest['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  self.assertEqual(set(assets),{f'BGS-TRACE-{k}' for k in range(2387,2398)})
  self.assertEqual(sha(ROOT/audit.GROTH_RECOVERED_HILBERT_TEX),manifest['chapter_sha256'])
  self.assertEqual(sha(E/'canonical_render.json'),manifest['canonical_render_sha256'])
  self.assertEqual(sha(E/'finite_replay.json'),manifest['finite_replay_sha256'])
  out=json.loads((E/'finite_replay.json').read_text())['rows'];self.assertEqual(len(out),165)
  self.assertTrue(all(x['pass_expected'] for x in out))
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines()
  # TRACE2390 has one exact numerically-stable evaluator successor. The old
  # manifest and replay are historical and remain byte-identical.
  successor=E/'2390/stability_successor_20261230/SUCCESSOR.json'
  fixed=json.loads(successor.read_text())
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_RECOVERED_HILBERT_TEX])
   for rel,d in bind.items():
    if rel=='computations/verification/verify_native_sharp_exterior_coupling_pin.py':
     self.assertEqual(cid,'BGS-TRACE-2390');self.assertEqual(d,'ca2c9768bda080d1a4ae1e9a318ead8dcc23211d8f0622c4d038533051d68658');self.assertEqual(fixed['historical_sha256'],d);self.assertEqual(sha(ROOT/fixed['original']),d);self.assertEqual(sha(ROOT/rel),'01de1be2c013766e0452243c9a1ec9f564ba9a8e2982ee38fa0e1b43202388d2')
    else:self.assertEqual(sha(ROOT/rel),d)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,bind)
   for p in row['verifiers']:
    self.assertTrue(is_root_python_check(ROOT/p))
    tests=[j for j in out if j['path']==p]
    self.assertEqual({j['mode'] for j in tests},{'normal','-O','-OO','env1','env2','import-optimized','mutant'})
    for j in tests:self.assertEqual(j['sha256'],bind[p]);self.assertEqual(j['exit']!=0,j['mode']!='normal')
   for p in row['formalization']:
    self.assertEqual(imports.count('import Bgs.'+Path(p).stem),1)
    tests=[j for j in out if j['path']==p]
    self.assertEqual(len(tests),1);self.assertEqual(tests[0]['mode'],'lean')
    self.assertTrue(tests[0]['exit']==0 and 'sorryAx' not in tests[0]['stdout'] and tests[0]['sha256']==bind[p])
  self.assertEqual(sum(j['stdout'].count('depends on axioms:') for j in out if j['mode']=='lean'),114)
 def test_exact_trace2390_numerical_stability_successor(self):
  directory=E/'2390/stability_successor_20261230';p=directory/'SUCCESSOR.json';s=json.loads(p.read_text());self.assertEqual(s['schema'],'bgs-exact-verifier-numerical-stability-successor-v1');self.assertEqual(s['claim'],'BGS-TRACE-2390');self.assertEqual(s['path'],'computations/verification/verify_native_sharp_exterior_coupling_pin.py');self.assertEqual(s['historical_sha256'],'ca2c9768bda080d1a4ae1e9a318ead8dcc23211d8f0622c4d038533051d68658');self.assertEqual(s['maintained_sha256'],'01de1be2c013766e0452243c9a1ec9f564ba9a8e2982ee38fa0e1b43202388d2')
  self.assertEqual(sha(ROOT/s['original']),s['historical_sha256']);self.assertEqual(sha(ROOT/s['path']),s['maintained_sha256']);self.assertEqual(sha(E/'MANIFEST.json'),s['historical_manifest_sha256']);self.assertEqual(sha(E/'finite_replay.json'),s['historical_finite_receipt_sha256'])
  old=(ROOT/s['original']).read_text();new=(ROOT/s['path']).read_text();r=s['byte_replacement'];i=r['start'];self.assertEqual(old[i:i+len(r['old'])],r['old']);self.assertEqual(old[:i]+r['new']+old[i+len(r['old']):],new);self.assertIn('la.eigvals',r['old']);self.assertIn('np.linalg.matrix_power',r['new']);self.assertIn('np.trace(P)/n',r['new']);self.assertEqual(old.count('assert abs(vf(0)-V0)<2e-12'),1);self.assertEqual(new.count('assert abs(vf(0)-V0)<2e-12'),1)
  for name,digest in s['files_sha256'].items():self.assertEqual(sha(directory/name),digest)
  for backend in ('default','HASWELL','ZEN3','SKYLAKEX'):
   self.assertEqual(sha(directory/f'stable-{backend}.json'),s['exact_output_sha256']);self.assertEqual(s['exact_output_sha256'],'d885fec091eaedde06feb6a445767afacd59207495761d60386230d0f4c0fd46');d=json.loads((directory/f'crosscheck-{backend}.json').read_text());self.assertEqual(len(d['rows']),15);self.assertLess(abs(d['zero_stable_error']),2e-12);self.assertLess(d['max_power_abs_error'],2e-12);self.assertLess(d['max_eig_abs_error'],5e-11)
  self.assertGreater(abs(json.loads((directory/'crosscheck-HASWELL.json').read_text())['zero_eigen_error']),2e-12)
  self.assertIn('exact bare pin = 60072000/2825761',(directory/'exact-clark-replay.log').read_text());guard=json.loads((directory/'guards.json').read_text());self.assertEqual(len(guard),7);self.assertTrue(all(x[1]!=0 for x in guard));failure=json.loads((directory/'official_failure_receipt.json').read_text());self.assertEqual((failure['passed'],failure['total']),(403,404));self.assertEqual(failure['artifact_sha256'],'110c531491cbfe6c88b079d9b679ccbdd4a96233506db90cd323aff4785738c2');self.assertEqual(sha(directory/'official_failed_invocation.log'),failure['failed_log_sha256'])
 def test_early_guard_preserves_every_original_byte(self):
  manifest=json.loads((E/'MANIFEST.json').read_text())
  guard=b"if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n"
  self.assertEqual(len(manifest['guard_changes']),13)
  for p,meta in manifest['guard_changes'].items():
   orig=ROOT/meta['original'];b=orig.read_bytes();off=meta['offset_bytes']
   self.assertEqual(sha(orig),meta['original_sha256'])
   self.assertEqual((ROOT/p).read_bytes(),b[:off]+guard+b[off:])
   self.assertEqual(sha(ROOT/p),meta['maintained_sha256'])
 def test_no_missing_or_duplicate_last_anchor(self):
  prev,last=audit.HILBERT_SIGNED_DEFECT_TEX,audit.GROTH_RECOVERED_HILBERT_TEX
  with tempfile.TemporaryDirectory() as d:
   rr=Path(d);a=rr/prev;b=rr/last;a.parent.mkdir(parents=True)
   a.write_text('BGS-TRACE-2386\n');b.write_text(' '.join(f'BGS-TRACE-{k}' for k in range(2387,2398))+'\n')
   al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}'
   master=rr/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n')
   self.assertEqual(audit.winding_w6_anchors(rr,prev,last),set(range(2387,2398)))
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(rr,prev,last)
if __name__=='__main__':unittest.main()
