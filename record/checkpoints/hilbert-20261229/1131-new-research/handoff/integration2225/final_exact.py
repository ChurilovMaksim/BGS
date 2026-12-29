from pathlib import Path
import hashlib,subprocess,json
h=lambda b:hashlib.sha256(b).hexdigest();g=lambda *a:subprocess.check_output(['git',*a]);H=Path('/workspace/shared/hilbert/dec29/handoff')
L='966e2b9e0087f841a31f9e8fb34c1defd62a79e0';R='9cb78f5cbe08e8639cb1d40db5069323791ef9fb';P='e27a40f22f042030fbdb4b81adf27f9669fb8952';main='2f1a41217ee7909469028b35c7749d225d13de2a';T='a31ec70018daf831faae9ee81582d86484adeb41';pre='9fce49d2ab8f78ff58d01be4d081239167feceb9'
r=lambda x:g('rev-parse',x).decode().strip();assert r(L+'^{tree}')==r(R+'^{tree}')==T and r(R+'^')==P and r(L+'^'+'^{tree}')==r(P+'^{tree}')==pre
assert subprocess.run(['git','merge-base','--is-ancestor',main,R]).returncode==0
d='evidence/research/hilbert_2218_2225_20261229/';blob=lambda p,c=R:g('show',c+':'+p);js=lambda p,c=R:json.loads(blob(p,c));extra=sorted(g('diff','--name-only',P,R).decode().splitlines());assert extra==[d+'strict-pdf-local-runtime.md',d+'strict-pdf.json']
s=js(d+'strict-pdf.json');assert s['status']=='PASS' and not s['forbidden_warnings'] and len(s['passes'])==3 and len(s['source_sha256'])==141 and s['sources_unchanged'] and s['page_count']==4923
assert all(h(blob(path))==sha for path,sha in s['source_sha256'].items())
folder=Path('../bgs-pdf-hilbert-reconciled-2225');pdf=folder/'BGS_unified.pdf';assert pdf.stat().st_size==s['pdf_bytes']==29298943 and h(pdf.read_bytes())==s['pdf_sha256']=='94192bac386b8ddef38a8e857687d2962a433fb045e0e829443b24993d6cb6bd'
assert any(x.startswith('Pages:') and int(x.split(':')[1])==4923 for x in subprocess.check_output(['pdfinfo',pdf]).decode().splitlines())
for z in s['passes']:assert z['returncode']==0 and (folder/z['log']).is_file() and h((folder/z['log']).read_bytes())==z['sha256']
assert h((folder/'BGS_unified.log').read_bytes())==s['latex_log_sha256']
assets=js(d+'MANIFEST.json')['assets']; total=0
for row in assets.values():
 for vv in row.values():
  for x in vv:
   assert h(blob(x['path']))==x['sha256']
   if 'original_path'in x: assert h(blob(x['original_path']))==x['original_sha256']
   total+=1
assert total==67
claims=js('record/claims.json')['claims']; base=js('record/claims.json',main)['claims'];assert claims[:len(base)]==base and len(base)==2046 and len(claims)==2162
extern=js('literature/external_dependencies.json')['dependencies']; assert len(extern)==172
f=js(d+'finite_replay.json')['runs'];assert len(f)==24 and all(x['pass_'] and h(blob(x['path']))==x['sha256'] for x in f)
st=js(d+'structural-gates.json');assert len(st)==18 and all(x['returncode']==0 for x in st)
pins={'integration2225/preflight.json':'8dfaf4c3ab83b581d45531ea7dcc3674af10e73ba8608910538d4a7a6f9a909f','FINAL-RECONCILED-2217.json':'9f1849e91ac7b015aaa29baadfab8b5313637b45f6373d2072b2251798558b40'}
assert r(R+'^^')=='ef3198c7c882763b33c06a78a22dfc7053dc3992'
previous=js('record/claims.json',R+'^^')['claims'];assert len(previous)==2154 and claims[:2154]==previous
for name,v in pins.items():assert h((H/name).read_bytes())==v
o=dict(remote_commit=R,local_commit=L,identical_tree=T,remote_scientific_parent=P,verified_presentation_tree=pre,real_main_ancestor=main,old_main_rows_preserved=len(base),total_claims=len(claims),external_contracts=len(extern),latest_assets_exact=total,finite_replay_hashes_and_pass=len(f),independent_integration_and_merger_receipts=pins,structural_gates=len(st),receipt_only_delta=extra,physical_pdf_sha256=s['pdf_sha256'],physical_pdf_bytes=s['pdf_bytes'],pdfinfo_pages=4923,tex_input_blobs=141,build_pass_logs=3,final_log_sha256=s['latex_log_sha256'],scope='Exact fetched remote tree, immutable primary local PDF, three logs and reconciled scientific source hashes. Not hosted CI, branch protection, or independent proof of the BGS conjecture.')
out=H/'FINAL-RECONCILED-2225.json';out.write_text(json.dumps(o,indent=2)+'\n');print(h(out.read_bytes()))
