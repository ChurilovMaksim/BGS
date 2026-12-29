"""Authenticated proof, finite-kernel and exact chapter integration controls."""
from pathlib import Path
import hashlib,json,sys,tempfile,unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'computations/maintenance'),str(ROOT/'computations/verification')]
import scientific_registry_audit as audit
from verify_workspace import is_root_python_check

E=ROOT/'evidence/research/grothendieck_2284_2287_20261229'
ASSETS=json.loads((E/'MANIFEST.json').read_text())['assets']

class RecoveredVoidProfiles(unittest.TestCase):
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
   self.assertEqual(r['manuscript'],[audit.VOID_PROFILE_TEX])
   self.assertIn('FINITE KERNELS ONLY IN LEAN',r['ledger_status'])
 def test_full_chain_and_adverse_inputs(self):
  names=[audit.FRONTIER_TEX,audit.WINDING_W6_TEX,audit.ITINERARY_W6_TEX,audit.CURVATURE_W6_TEX,audit.CHARGE_ENTROPY_TEX,audit.CHARGE_ACTIVATION_TEX,audit.SWITCHING_TEX,audit.RARE_HISTORY_TEX,audit.TURNING_PRESSURE_TEX,audit.RECOVERED_STAGE11_TEX,audit.HILBERT_RESUMED_TEX,audit.HILBERT_THIRD_TEX,audit.HILBERT_FOURTH_TEX,audit.HILBERT_FIFTH_TEX,audit.HILBERT_SIXTH_TEX,audit.HILBERT_SEVENTH_TEX,audit.HILBERT_EIGHTH_TEX,audit.HILBERT_NINTH_TEX,audit.DIRAC_RESUMED_TEX,audit.DIRAC_SECOND_TEX,audit.DIRAC_THIRD_TEX,audit.DIRAC_FOURTH_TEX,audit.DIRAC_FIFTH_TEX,audit.DIRAC_SIXTH_TEX,audit.DIRAC_SEVENTH_TEX,audit.DIRAC_EIGHTH_TEX,audit.VOID_PROFILE_TEX]
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);paths=[root/n for n in names];paths[0].parent.mkdir(parents=True)
   for p,k in zip(paths,[2134,2137,2142,2147,2152,2157,2161,2166,2171,2178,2184,2192,2200,2208,2217,2225,2234,2242,2247,2253,2258,2263,2268,2273,2278,2283,2287]):p.write_text('BGS-TRACE-'+str(k)+'\n')
   links=[r'\input{'+n.removeprefix('manuscript/')+'}' for n in names];master=root/'manuscript/BGS_unified.tex'
   def run():
    with patch.object(audit,'ROOT',root):audit.audit_recent_frontier({'BGS-TRACE-2287':{'state':'proved','manuscript':[names[-1]]}})
   master.write_text('\n'.join(links)+'\n');run()
   for bad in [links[::-1],links+[links[-1]]]+[links[:i]+links[i+1:] for i in range(len(links))]+[links[:i]+['%'+links[i]]+links[i+1:] for i in range(len(links))]:
    master.write_text('\n'.join(bad)+'\n')
    with self.assertRaises(SystemExit):run()
   master.write_text('\n'.join(links)+'\n');paths[-1].write_text('% BGS-TRACE-2287\n')
   with self.assertRaises(SystemExit):run()

 def test_full_render_and_source_boundaries(self):
  p=json.loads((E/'canonical_render.json').read_text());six=p['sources'];chapter=(ROOT/p['chapter']).read_bytes()
  self.assertEqual(hashlib.sha256(chapter).hexdigest(),p['chapter_sha256']);self.assertEqual(len(six),6)
  for v in six:
   self.assertEqual(v['source_sha256'],hashlib.sha256((ROOT/v['path']).read_bytes()).hexdigest());self.assertGreater(v['math_ast_count'],30)
   original=(ROOT/v['path']).read_bytes()
   if 'checkpoint_sha256' in v:
    self.assertEqual(v['path'],'mathematics/fixed-map/native_bragg_actual_signed_requirement_note.md');self.assertEqual(original.count(b'r_m.$$\n'),1)
    original=original.replace(b'r_m.$$\n',b'r_m.$$ \n');self.assertEqual(hashlib.sha256(original).hexdigest(),v['checkpoint_sha256']);self.assertEqual(v['checkpoint_sha256'],'16aa6cebc2f9aa581048d62c1200ac27802dc60a0c26338f223b27dfac991e74')
   self.assertIn(hashlib.sha256(original).hexdigest().encode(),chapter)
   start=next(i for i,line in enumerate(chapter.splitlines(keepends=True)) if ('% exact source '+hashlib.sha256(original).hexdigest()).encode() in line)
   lines=chapter.splitlines(keepends=True);i=start+2;end=next(k for k in range(i,len(lines)) if lines[k].startswith(b'% exact source ') or lines[k].startswith(b'\\endgroup'))
   body=b''.join(lines[i:end]).rstrip(b'\n');self.assertEqual(hashlib.sha256(body+b'\n').hexdigest(),v['render_sha256'])
  for g in json.loads((E/'finite_replay.json').read_text())['runs']:
   self.assertTrue(g['pass_expected']);self.assertEqual(hashlib.sha256((ROOT/g['path']).read_bytes()).hexdigest(),g['sha256'])
   if g['mode']=='lean':self.assertNotIn('sorryAx',g['stdout']);self.assertIn('depends on axioms:',g['stdout'])
 def test_external_contract_digest_rejects_context_mutation(self):
  import copy
  from wave2_integration_audit import check_external_epoch
  from test_external_epoch_preservation import ExternalEpochPreservation
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);fixture=ExternalEpochPreservation();epoch,registry,_=fixture.fixture(root)
   key='EXT-SOSHNIKOV-2000-FINITE-CUE-KERNEL'
   for field in ('authors','title','identifier','locator','pinned_version','dependency_role','mapping','source_url','project_sources'):
    altered=copy.deepcopy(registry);new=next(x for x in altered['dependencies'] if x['id']==key);new[field]=['changed'] if isinstance(new[field],list) else 'changed';fixture.save(root,altered)
    with self.assertRaisesRegex(RuntimeError,'finite CUE projection contract differs'):check_external_epoch(root,epoch)

if __name__=='__main__':unittest.main()
