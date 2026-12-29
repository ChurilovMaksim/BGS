"""Exact asset and independent replay binding for the scoped 30 December packet."""
import hashlib,json,tempfile,unittest,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/hilbert_physical_fusion_2356_2365_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class CriticalPhysicalFusion(unittest.TestCase):
 def test_registered_source_and_execution_binding(self):
  manifest=json.loads((E/'MANIFEST.json').read_text())
  assets=manifest['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  self.assertEqual(set(assets),{f'BGS-TRACE-{k}' for k in range(2356,2366)})
  self.assertEqual(sha(ROOT/audit.HILBERT_PHYSICAL_FUSION_TEX),manifest['chapter_sha256'])
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines()
  output=json.loads((E/'independent_integration_replay.json').read_text())['rows']
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.HILBERT_PHYSICAL_FUSION_TEX])
   for rel,d in bind.items():self.assertEqual(sha(ROOT/rel),d)
   proof,=row['proof_dependencies'];self.assertTrue(any(bind[proof] in (ROOT/p).read_text() for p in bind if '/audits/' in p and p.endswith('.md')))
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
  prev,last=audit.HILBERT_UNMEASURED_TEX,audit.HILBERT_PHYSICAL_FUSION_TEX
  with tempfile.TemporaryDirectory() as d:
   rr=Path(d);a=rr/prev;b=rr/last;a.parent.mkdir(parents=True)
   a.write_text('BGS-TRACE-2355\n');b.write_text(' '.join(f'BGS-TRACE-{k}' for k in range(2356,2366))+'\n')
   al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}'
   master=rr/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n')
   self.assertEqual(audit.winding_w6_anchors(rr,prev,last),set(range(2356,2366)))
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(rr,prev,last)
if __name__=='__main__':unittest.main()
