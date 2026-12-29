from pathlib import Path
import json,subprocess,hashlib
g=lambda *a:subprocess.check_output(['git',*a]); h=lambda x:hashlib.sha256(x).hexdigest(); L='1edc30b3401b726b222b4d856b0d20f3f8a560c2';R='0995043a37d5e39f6a55410df6e79d3d121fa52f';D='evidence/research/hilbert_2173_2178_20261229/';H=Path('/workspace/shared/hilbert/dec29/handoff');tree=g('rev-parse',L+'^{tree}').decode().strip();assert g('rev-parse',R+'^{tree}').decode().strip()==tree
def blob(p):return g('show',R+':'+p)
def j(f):return json.loads(blob(D+f))
a=j('strict-pdf.json'); assert a['status']=='PASS' and len(a['source_sha256'])==135 and a['page_count']==4746 and a['sources_unchanged'] and len(a['passes'])==3
assert all(h(blob(p))==v for p,v in a['source_sha256'].items())
pdf=Path('../bgs-pdf-hilbert-stage11d/BGS_unified.pdf');assert h(pdf.read_bytes())==a['pdf_sha256'] and pdf.stat().st_size==a['pdf_bytes']; assert any(x.split(':')[1].strip()=='4746' for x in subprocess.check_output(['pdfinfo',pdf]).decode().splitlines() if x.startswith('Pages:'))
m=j('MANIFEST.json');r=0
for row in m['assets'].values():
 for kind,v in row.items():
  for x in v:
   assert h(blob(x['path']))==x['sha256']
   if 'original_path'in x: assert h(blob(x['original_path']))==x['original_sha256']
   r+=1
f=j('finite_replay.json')['runs']; assert len(f)==33 and all(i['pass_'] and h(blob(i['path']))==i['sha256'] for i in f)
s=j('structural-gates.json');assert len(s)==19 and all(i['returncode']==0 for i in s)
p=json.loads((H/'integration_stage11_preflight.json').read_bytes()); out={'remote_commit':R,'local_review_commit':L,'identical_tree':tree,'parent_proof_tree':g('rev-parse',L+'^1^{tree}').decode().strip(),'final_committed_changes':g('diff','--name-only',L+'^',L).decode().splitlines(),'verified_original_manifold_assets':r,'preserved_claims':p['registry_rows_preserved'],'total_claims':p['registry_total'],'cycle_free_reachable_nodes':p['six_dependency_closure_size'],'external_description_rows':155,'new_direct_indirect_impact':[1,349],'finite_and_lean_runs':len(f),'structural_gates':len(s),'strict_build_passes':3,'pdf_inputs':135,'page_count':4746,'pdf_sha256':a['pdf_sha256'],'pdf_bytes':a['pdf_bytes'],'scope':'local and remote Git tree equivalence, byte-exact receipt and primary strict PDF; not hosted PR CI/approval.'};(H/'FINAL-RECOVERY-2173-2178.json').write_text(json.dumps(out,indent=2)+'\n');print(h((H/'FINAL-RECOVERY-2173-2178.json').read_bytes()))
