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
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.GROTH_RECOVERED_HILBERT_TEX])
   for rel,d in bind.items():self.assertEqual(sha(ROOT/rel),d)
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
