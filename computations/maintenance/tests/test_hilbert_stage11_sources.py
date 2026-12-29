"""Exact recovered source bindings, guard and full predecessor chapter chain."""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check
E=ROOT/'evidence/research/hilbert_2173_2178_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']
class RecoveredStage11(unittest.TestCase):
 def test_exact_chain_and_negatives(self):
  names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX,audit.RARE_HISTORY_TEX,audit.TURNING_PRESSURE_TEX,audit.RECOVERED_STAGE11_TEX]
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
   for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161,2166,2171,2178]):p.write_text('BGS-TRACE-'+str(k)+'\n')
   links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names];master=root/'manuscript/BGS_unified.tex'
   def run():
    with patch.object(audit,'ROOT',root):audit.audit_recent_frontier({'BGS-TRACE-2178':{'state':'proved','manuscript':[names[-1]]}})
   master.write_text('\n'.join(links)+'\n');run()
   for changes in [links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(len(links))]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(len(links))]:
    master.write_text('\n'.join(changes)+'\n')
    with self.assertRaises(SystemExit):run()
   master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2178\n')
   with self.assertRaises(SystemExit):run()
 def test_exact_source_and_active_dispatch(self):
  rows={r['id']:r for r in json.loads((ROOT/'record/claims.json').read_text())['claims']};imports=(ROOT/'formalization/Bgs.lean').read_text().splitlines();seen=set()
  for k,g in ASSETS.items():
   for kind,assets in g.items():
    for a in assets:
     p=ROOT/a['path'];self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),a['sha256'])
     if kind=='verifiers':self.assertTrue(is_root_python_check(p));self.assertNotIn(p,seen);seen.add(p)
     if kind=='formalization':self.assertEqual(imports.count('import Bgs.'+p.stem),1)
     if 'original_path' in a:self.assertEqual(hashlib.sha256((ROOT/a['original_path']).read_bytes()).hexdigest(),a['original_sha256'])
   for kind in ['verifiers','formalization']:self.assertEqual([x['path'] for x in g[kind]],rows['BGS-TRACE-'+k][kind])
 def test_exact_locked_input_negative(self):
  a=ASSETS['2177']['verifiers'][0];p=ROOT/a['path'];proofs=[ROOT/x['path'] for x in a['proof_bindings']]
  with tempfile.TemporaryDirectory() as d:
   bad=Path(d)/'different.md';bad.write_text('mutated input')
   for i in range(len(proofs)):
    files=proofs.copy();files[i]=bad
    r=subprocess.run([sys.executable,'-B',str(p),*map(str,files)],capture_output=True,text=True,cwd=d)
    self.assertNotEqual(r.returncode,0);self.assertIn('Invalid exact proof source: different.md',r.stderr)
if __name__=='__main__':unittest.main()
