"""Lock analytic scope, independent exact receipts, non-vacuous Lean and new physical chapter anchors."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/verification'),str(ROOT/'computations/maintenance')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/hilbert_grand_balanced_2346_2347_20261230'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
class GrandBalanced(unittest.TestCase):
 def test_no_scope_inflation_or_loss_of_independent_binding(self):
  claims={x['id']:x for x in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  for n,milestone,historical in ((2346,'1023','determinant'),(2347,'089','square')):
   row=claims[f'BGS-TRACE-{n}']
   self.assertIn(f'BGS-TRACE-{milestone}',row['dependencies'])
   self.assertIn('unmeasured',row['boundary'].lower())
   self.assertIn(historical,(E/'provenance_scope_and_priority.md').read_text().lower())
   proof,=row['proof_dependencies']
   auditfile,=[x for x in row['evidence'] if '/audits/' in x and x.endswith('.md')]
   self.assertIn(sha(ROOT/proof),(ROOT/auditfile).read_text())
 def test_current_claims_and_checks(self):
  manifest=json.loads((E/'MANIFEST.json').read_text());assets=manifest['assets'];r={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  self.assertEqual(set(assets),{f'BGS-TRACE-{k}' for k in (2346,2347)})
  self.assertEqual(sha(ROOT/audit.HILBERT_GRAND_TEX),manifest['chapter_sha256'])
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines();output=json.loads((E/'finite_replay.json').read_text())['rows']
  for cid,bind in assets.items():
   row=r[cid];self.assertEqual(row['state'],'proved');self.assertEqual(row['manuscript'],[audit.HILBERT_GRAND_TEX])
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
  prev=audit.HILBERT_RECOVERED_TEX;last=audit.HILBERT_GRAND_TEX
  with tempfile.TemporaryDirectory() as d:
   rr=Path(d);a=rr/prev;b=rr/last;a.parent.mkdir(parents=True)
   a.write_text('BGS-TRACE-2345\n');b.write_text('BGS-TRACE-2346 BGS-TRACE-2347\n')
   al=r'\input{'+prev.removeprefix('manuscript/')+'}';bl=r'\input{'+last.removeprefix('manuscript/')+'}'
   master=rr/'manuscript/BGS_unified.tex';master.write_text(al+'\n'+bl+'\n')
   self.assertEqual(audit.winding_w6_anchors(rr,prev,last),{2346,2347})
   for source in (al+'\n%'+bl,bl+'\n'+al,al+'\n'+bl+'\n'+bl):
    master.write_text(source)
    with self.assertRaises(SystemExit):audit.winding_w6_anchors(rr,prev,last)
if __name__=='__main__':unittest.main()
