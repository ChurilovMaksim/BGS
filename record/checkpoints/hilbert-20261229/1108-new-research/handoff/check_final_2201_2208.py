from pathlib import Path
import json,subprocess,hashlib
g=lambda *a:subprocess.check_output(['git',*a]); h=lambda x:hashlib.sha256(x).hexdigest(); L='5331eca78a957847eb4ce64567bb910a0fae6715';R='a49b28d16818bf8181c29a383126daa0d7007a81';D='evidence/research/hilbert_2201_2208_20261229/';H=Path('/workspace/shared/hilbert/dec29/handoff');tree=g('rev-parse',L+'^{tree}').decode().strip();assert g('rev-parse',R+'^{tree}').decode().strip()==tree
def blob(p):return g('show',R+':'+p)
def j(f):return json.loads(blob(D+f))
a=j('strict-pdf.json'); assert a['status']=='PASS' and len(a['source_sha256'])==139 and a['page_count']==4856 and a['sources_unchanged'] and len(a['passes'])==3
assert all(h(blob(p))==v for p,v in a['source_sha256'].items())
pdf=Path('../bgs-pdf-hilbert-stage15/BGS_unified.pdf');assert h(pdf.read_bytes())==a['pdf_sha256'] and pdf.stat().st_size==a['pdf_bytes']; assert any(x.split(':')[1].strip()=='4856' for x in subprocess.check_output(['pdfinfo',pdf]).decode().splitlines() if x.startswith('Pages:'))
m=j('MANIFEST.json');r=0
for row in m['assets'].values():
 for kind,v in row.items():
  for x in v:
   assert h(blob(x['path']))==x['sha256']
   if 'original_path'in x: assert h(blob(x['original_path']))==x['original_sha256']
   r+=1
f=j('finite_replay.json')['runs']; assert len(f)==28 and all(i['pass_'] and h(blob(i['path']))==i['sha256'] for i in f)
s=j('structural-gates.json');assert len(s)==13 and all(i['returncode']==0 for i in s)
p=json.loads((H/'integration2208/preflight.json').read_bytes()); out={'remote_commit':R,'local_review_commit':L,'identical_tree':tree,'parent_proof_tree':g('rev-parse',L+'^1^{tree}').decode().strip(),'final_committed_changes':g('diff','--name-only',L+'^',L).decode().splitlines(),'verified_original_manifold_assets':r,'preserved_claims':p['preserved_claims'],'total_claims':p['current_claims'],'cycle_free_reachable_nodes':p['eight_dependency_closure_size'],'external_description_rows':167,'new_direct_indirect_impact':p['added_direct_and_transitive_impact_count'],'finite_and_lean_runs':len(f),'structural_gates':len(s),'strict_build_passes':3,'pdf_inputs':139,'page_count':4856,'pdf_sha256':a['pdf_sha256'],'pdf_bytes':a['pdf_bytes'],'scope':'local and remote Git tree equivalence, byte-exact receipt and primary strict PDF; not hosted PR CI/approval.'};(H/'FINAL-RECOVERY-2201-2208.json').write_text(json.dumps(out,indent=2)+'\n');print(h((H/'FINAL-RECOVERY-2201-2208.json').read_bytes()))
