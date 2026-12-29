"""Exact recovered source bindings, full chapter chain and reviewed new external contracts."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,unittest,copy
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
from hilbert_guard_migration import published_bytes
from wave2_integration_audit import check_external_epoch
E=ROOT/'evidence/research/hilbert_2235_2242_20261229';ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']
class HilbertNinth(unittest.TestCase):
 def test_exact_chain_and_negatives(self):
  names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX,audit.RARE_HISTORY_TEX,audit.TURNING_PRESSURE_TEX,audit.RECOVERED_STAGE11_TEX,audit.HILBERT_RESUMED_TEX,audit.HILBERT_THIRD_TEX,audit.HILBERT_FOURTH_TEX,audit.HILBERT_FIFTH_TEX,audit.HILBERT_SIXTH_TEX,audit.HILBERT_SEVENTH_TEX,audit.HILBERT_EIGHTH_TEX,audit.HILBERT_NINTH_TEX]
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
   for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161,2166,2171,2178,2184,2192,2200,2208,2217,2225,2234,2242]):p.write_text('BGS-TRACE-'+str(k)+'\n')
   links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names];master=root/'manuscript/BGS_unified.tex'
   def run():
    with patch.object(audit,'ROOT',root):audit.audit_recent_frontier({'BGS-TRACE-2242':{'state':'proved','manuscript':[names[-1]]}})
   master.write_text('\n'.join(links)+'\n');run()
   for changes in [links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(len(links))]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(len(links))]:
    master.write_text('\n'.join(changes)+'\n')
    with self.assertRaises(SystemExit):run()
   master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2242\n')
   with self.assertRaises(SystemExit):run()
 def test_assets_and_guard(self):
  rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']};imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines();seen=set()
  for k,g in ASSETS.items():
   for kind,assets in g.items():
    for a in assets:
     p=ROOT/a['path'];self.assertEqual(hashlib.sha256(published_bytes(ROOT,p)).hexdigest(),a['sha256'])
     if kind=='verifiers':
      self.assertTrue(is_root_python_check(p));self.assertNotIn(p,seen);seen.add(p)
      if a.get('carried_prior_canonical'):self.assertTrue(any(a['path'] in v['verifiers'] for j,v in rows.items() if j!=('BGS-TRACE-'+k)))
     if kind=='formalization':
      self.assertEqual(imports.count('import Bgs.'+p.stem),1)
      if a.get('carried_prior_canonical'):self.assertTrue(any(a['path'] in v['formalization'] for j,v in rows.items() if j!=('BGS-TRACE-'+k)))
     if 'original_path' in a:
      raw=(ROOT/a['original_path']).read_bytes();self.assertEqual(hashlib.sha256(raw).hexdigest(),a['original_sha256']);guard=b"if not __debug__:\n    raise RuntimeError('optimized Python prohibited')\n";self.assertEqual(published_bytes(ROOT,p).replace(guard,b'',1),raw)
   for kind in ['verifiers','formalization']:self.assertEqual([x['path'] for x in g[kind]],rows['BGS-TRACE-'+k][kind])
 def test_individual_new_external_pins(self):
  epoch=json.loads((ROOT/'record/claim_integration_epochs.json').read_text());pins=json.loads((E/'external_contract_pins.json').read_text());registry=json.loads((ROOT/'literature/external_dependencies.json').read_text());old=epoch['external_dependency_extension']['historical_registry'];store=ROOT/'record/external_epoch_amendments.json'
  check_external_epoch(ROOT,epoch)
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);target=root/old;target.parent.mkdir(parents=True);target.write_bytes((ROOT/old).read_bytes());(root/'literature').mkdir();(root/'record').mkdir();(root/'record/external_epoch_amendments.json').write_bytes(store.read_bytes());
   # Use live exact registry but omit live claim graph so historical scalar use fixture is not activated.
   # The admitted-source pin must reject every load-bearing field mutation before prior rows are compared.
   for eid in pins:
    for field in ('authors','title','identifier','pinned_version','locator','mapping','dependency_role','project_sources','source_url'):
     m=copy.deepcopy(registry);row=next(r for r in m['dependencies'] if r['id']==eid);row[field]=['unrelated'] if isinstance(row[field],list) else 'unrelated';(root/'literature/external_dependencies.json').write_text(json.dumps(m));
     with self.subTest(id=eid,field=field),self.assertRaisesRegex(RuntimeError,'newly admitted Hilbert analytic contract differs'):
      check_external_epoch(root,epoch)
if __name__=='__main__':unittest.main()
