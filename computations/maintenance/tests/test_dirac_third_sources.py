"""Authenticated proof, finite-kernel and exact chapter integration controls."""
from pathlib import Path
import hashlib,json,sys,tempfile,unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/dirac_2254_2258_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class DiracThird(unittest.TestCase):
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
   self.assertEqual(r['manuscript'],[audit.DIRAC_THIRD_TEX])
   self.assertIn('FINITE KERNELS ONLY IN LEAN',r['ledger_status'])
 def test_full_chain_and_adverse_inputs(self):
  names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX,audit.RARE_HISTORY_TEX,audit.TURNING_PRESSURE_TEX,audit.RECOVERED_STAGE11_TEX,audit.HILBERT_RESUMED_TEX,audit.HILBERT_THIRD_TEX,audit.HILBERT_FOURTH_TEX,audit.HILBERT_FIFTH_TEX,audit.HILBERT_SIXTH_TEX,audit.HILBERT_SEVENTH_TEX,audit.HILBERT_EIGHTH_TEX,audit.HILBERT_NINTH_TEX,audit.DIRAC_RESUMED_TEX,audit.DIRAC_SECOND_TEX,audit.DIRAC_THIRD_TEX]
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
   for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161,2166,2171,2178,2184,2192,2200,2208,2217,2225,2234,2242,2247,2253,2258]):p.write_text('BGS-TRACE-'+str(k)+'\n')
   links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names];master=root/'manuscript/BGS_unified.tex'
   def run():
    with patch.object(audit,'ROOT',root):audit.audit_recent_frontier({'BGS-TRACE-2258':{'state':'proved','manuscript':[names[-1]]}})
   master.write_text('\n'.join(links)+'\n');run()
   for bad in [links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(len(links))]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(len(links))]:
    master.write_text('\n'.join(bad)+'\n')
    with self.assertRaises(SystemExit):run()
   master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2258\n')
   with self.assertRaises(SystemExit):run()

 def test_exact_external_contracts(self):
  import copy
  from wave2_integration_audit import check_external_epoch
  ep=json.loads((ROOT/'record/claim_integration_epochs.json').read_text())
  reg=json.loads((ROOT/'literature/external_dependencies.json').read_text())
  pins=json.loads((E/'external_contract_pins.json').read_text())
  check_external_epoch(ROOT,ep)
  with tempfile.TemporaryDirectory() as d:
   r=Path(d);old=ep['external_dependency_extension']['historical_registry']
   t=r/old;t.parent.mkdir(parents=True,exist_ok=True);t.write_bytes((ROOT/old).read_bytes())
   (r/'literature').mkdir();(r/'record').mkdir()
   (r/'record/external_epoch_amendments.json').write_bytes((ROOT/'record/external_epoch_amendments.json').read_bytes())
   for eid in pins:
    for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
     m=copy.deepcopy(reg);row=next(x for x in m['dependencies'] if x['id']==eid)
     row[field]=['unrelated'] if isinstance(row[field],list) else 'unrelated'
     (r/'literature/external_dependencies.json').write_text(json.dumps(m))
     with self.subTest(id=eid,field=field),self.assertRaisesRegex(RuntimeError,'newly admitted Dirac analytic contract differs'):
      check_external_epoch(r,ep)

if __name__=='__main__':unittest.main()
