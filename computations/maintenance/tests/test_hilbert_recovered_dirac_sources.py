"""Authenticated recovery after Dirac's last checkpoint; new finite files are not old receipts."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/hilbert_recovered_dirac_2343_2345_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class RecoveredDirac(unittest.TestCase):
 def test_original_git_and_sha_bytes(self):
  initial=json.loads((E/'original_source_bindings.json').read_text())
  self.assertEqual(len(initial['files']),22);self.assertEqual(initial['commit'],'74d023c2af8e12ba8010a6c82811df138d34eb22')
  names=set()
  for f in initial['files']:
   self.assertNotIn(f['relative'],names);names.add(f['relative'])
   b=(E/'originals'/f['relative']).read_bytes()
   self.assertEqual(sha(E/'originals'/f['relative']),f['sha256']); self.assertEqual(len(b),f['bytes'])
   self.assertEqual(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),f['git_blob'])
 def test_current_claims_and_checks(self):
  manifest=json.loads((E/'MANIFEST.json').read_text());assets=manifest['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  self.assertEqual(set(assets),{f'BGS-TRACE-{k}' for k in (2343,2344,2345)})
  self.assertEqual(sha(ROOT/audit.HILBERT_RECOVERED_TEX),manifest['chapter_sha256'])
  self.assertEqual(sha(E/'original_source_bindings.json'),manifest['original_checkpoint_manifest'])
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines();output=json.loads((E/'finite_replay.json').read_text())['rows']
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.HILBERT_RECOVERED_TEX])
   for rel,d in bind.items():self.assertEqual(sha(ROOT/rel),d)
   for p in row['proof_dependencies']+[row['source']]+row['verifiers']+row['formalization']:self.assertIn(p,bind)
   for p in row['verifiers']:
    self.assertTrue(is_root_python_check(ROOT/p))
    tests=[j for j in output if j['source']==Path(p).name]
    self.assertEqual(len(tests),4);self.assertEqual(sum(j['kind']=='guard' for j in tests),3)
    for j in tests:self.assertEqual(j['sha256'],bind[p]);self.assertEqual(j['exit'],int(j['kind']=='guard'))
   for p in row['formalization']:
    self.assertEqual(imports.count('import Bgs.'+Path(p).stem),1)
    tests=[j for j in output if j['source']==Path(p).name]
    self.assertEqual({j['kind'] for j in tests},{'compiled','axiom_check_on_exact_source_plus_prints'})
    self.assertTrue(all(j['exit']==0 and 'sorryAx' not in j['stdout'] and j['sha256']==bind[p] for j in tests))
 def test_no_missing_or_duplicate_last_anchor(self):
  prev=audit.DIRAC_SCALAR_TEX;last=audit.HILBERT_RECOVERED_TEX
  with tempfile.TemporaryDirectory() as d:
   rr=Path(d);a=rr/prev;b=rr/last;a.parent.mkdir(parents=True)
   a.write_text('BGS-TRACE-2342\n');b.write_text('BGS-TRACE-2343 BGS-TRACE-2344 BGS-TRACE-2345\n')
   al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}'
   master=rr/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n')
   self.assertEqual(audit.winding_w6_anchors(rr,prev,last),{2343,2344,2345})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(rr,prev,last)
if __name__=='__main__':unittest.main()
