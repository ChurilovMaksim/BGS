"""Authenticated proof, finite-kernel and exact chapter integration controls."""
from pathlib import Path
import hashlib,json,sys,tempfile,unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/dirac_2336_2339_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class DiracScalarResearch(unittest.TestCase):
 def test_assets_and_claim_links(self):
  rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']}
  imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines(); seen=set()
  for cid,assets in ASSETS.items():
   r=rows[cid]; self.assertEqual(r['state'],'proved')
   for p,digest in assets.items():
    f=ROOT/p;self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(),digest)
   for p in r['proof_dependencies']+[r['source']]+r['verifiers']+r['formalization']:
    self.assertIn(p,assets)
   for p in r['verifiers']:
    self.assertTrue(is_root_python_check(ROOT/p));self.assertNotIn(p,seen);seen.add(p)
   for p in r['formalization']:
    self.assertEqual(imports.count('import Bgs.'+Path(p).stem),1)
   self.assertEqual(r['manuscript'],[audit.DIRAC_SCALAR_TEX])
   self.assertIn('FINITE KERNELS ONLY IN LEAN',r['ledger_status'])
 def test_full_chain_and_adverse_inputs(self):
  names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX,audit.RARE_HISTORY_TEX,audit.TURNING_PRESSURE_TEX,audit.RECOVERED_STAGE11_TEX,audit.HILBERT_RESUMED_TEX,audit.HILBERT_THIRD_TEX,audit.HILBERT_FOURTH_TEX,audit.HILBERT_FIFTH_TEX,audit.HILBERT_SIXTH_TEX,audit.HILBERT_SEVENTH_TEX,audit.HILBERT_EIGHTH_TEX,audit.HILBERT_NINTH_TEX,audit.DIRAC_RESUMED_TEX,audit.DIRAC_SECOND_TEX,audit.DIRAC_THIRD_TEX,audit.DIRAC_FOURTH_TEX,audit.DIRAC_FIFTH_TEX,audit.DIRAC_SIXTH_TEX,audit.DIRAC_SEVENTH_TEX,audit.DIRAC_EIGHTH_TEX,audit.VOID_PROFILE_TEX,audit.RECOVERED_DIRAC_SINGLE_TEX,audit.DIRAC_LATE_TEX,audit.DIRAC_NIGHT_TEX,audit.DIRAC_COMPENSATION_TEX,audit.DIRAC_GLOBAL_TEX,audit.DIRAC_CRITICAL_TEX,audit.DIRAC_ORDER_ONE_TEX,audit.DIRAC_MARK_TEX,audit.DIRAC_AUTOMATON_TEX,audit.DIRAC_FULL_PAIR_TEX,audit.DIRAC_LOSSLESS_TEX,audit.DIRAC_SCALAR_TEX]
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
   for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161,2166,2171,2178,2184,2192,2200,2208,2217,2225,2234,2242,2247,2253,2258,2263,2268,2273,2278,2283,2287,2288,2292,2297,2301,2306,2309,2313,2316,2321,2328,2335,2342]):p.write_text('BGS-TRACE-'+str(k)+'\n')
   links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names];master=root/'manuscript/BGS_unified.tex'
   def run():
    with patch.object(audit,'ROOT',root):audit.audit_recent_frontier({'BGS-TRACE-2342':{'state':'proved','manuscript':[names[-1]]}})
   master.write_text('\n'.join(links)+'\n');run()
   for bad in [links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(len(links))]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(len(links))]:
    master.write_text('\n'.join(bad)+'\n')
    with self.assertRaises(SystemExit):run()
   master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2342\n')
   with self.assertRaises(SystemExit):run()

 def test_preserved_replay_and_chapter(self):
  manifest=json.loads((E/'MANIFEST.json').read_text())
  chapter=ROOT/audit.DIRAC_SCALAR_TEX
  self.assertEqual(hashlib.sha256(chapter.read_bytes()).hexdigest(),manifest['chapter_sha256'])
  rows=json.loads((E/'finite_replay.json').read_text())['rows']
  paths={Path(p).name:ROOT/p for a in ASSETS.values() for p in a}
  for r in rows:
   self.assertEqual(hashlib.sha256(paths[r['source']].read_bytes()).hexdigest(),r['sha256'])
   self.assertEqual(r['exit'],1 if r['kind']=='guard' else 0)

if __name__=='__main__':unittest.main()
