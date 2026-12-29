from pathlib import Path
import hashlib,subprocess,json
h=lambda b:hashlib.sha256(b).hexdigest();g=lambda *a:subprocess.check_output(['git',*a]);H=Path('/workspace/shared/hilbert/dec29/handoff')
L='b9e224366d9499c32efbd76280d571a5089549ee';R='1283c9c5cfb00e5a12ad931ddc56632df608008f';P='79de69e14168a9402b0d742545d9ad10b086de61';main='2f1a41217ee7909469028b35c7749d225d13de2a';T='7185903224e7974241e067acc78e9a7b7a44fc11';pre='ada1e58ba45b85338837b1f399bb0cef3db171ea'
r=lambda x:g('rev-parse',x).decode().strip();assert r(L+'^{tree}')==r(R+'^{tree}')==T and r(R+'^')==P and r(L+'^'+'^{tree}')==r(P+'^{tree}')==pre
assert subprocess.run(['git','merge-base','--is-ancestor',main,R]).returncode==0
d='evidence/research/hilbert_2226_2234_20261229/';blob=lambda p,c=R:g('show',c+':'+p);js=lambda p,c=R:json.loads(blob(p,c));extra=sorted(g('diff','--name-only',P,R).decode().splitlines());assert extra==[d+'strict-pdf-local-runtime.md',d+'strict-pdf.json']
s=js(d+'strict-pdf.json');assert s['status']=='PASS' and not s['forbidden_warnings'] and len(s['passes'])==3 and len(s['source_sha256'])==142 and s['sources_unchanged'] and s['page_count']==4949
assert all(h(blob(path))==sha for path,sha in s['source_sha256'].items())
folder=Path('/workspace/scratch/dc3084d96c94/bgs-pdf-hilbert-reconciled-2234');pdf=folder/'BGS_unified.pdf';assert pdf.stat().st_size==s['pdf_bytes']==29464250 and h(pdf.read_bytes())==s['pdf_sha256']=='f30ebfff2d9464f6b4a0d046223c11bde06a768c3825eaf755ae01e94a956a34'
assert any(x.startswith('Pages:') and int(x.split(':')[1])==4949 for x in subprocess.check_output(['pdfinfo',pdf]).decode().splitlines())
for z in s['passes']:assert z['returncode']==0 and (folder/z['log']).is_file() and h((folder/z['log']).read_bytes())==z['sha256']
assert h((folder/'BGS_unified.log').read_bytes())==s['latex_log_sha256']
assets=js(d+'MANIFEST.json')['assets']; total=0
for row in assets.values():
 for vv in row.values():
  for x in vv:
   assert h(blob(x['path']))==x['sha256']
   if 'original_path'in x: assert h(blob(x['original_path']))==x['original_sha256']
   total+=1
assert total==80
claims=js('record/claims.json')['claims']; base=js('record/claims.json',main)['claims'];assert claims[:len(base)]==base and len(base)==2046 and len(claims)==2171
extern=js('literature/external_dependencies.json')['dependencies']; assert len(extern)==173
f=js(d+'finite_replay.json')['runs'];assert len(f)==27 and all(x['pass_'] and h(blob(x['path']))==x['sha256'] for x in f)
st=js(d+'structural-gates.json');assert len(st)==18 and all(x['returncode']==0 for x in st)
pins={'integration2234/preflight.json':'49348f7b3ad514cf9fbdfb8413832845e084700073a073caf0e4becc25e81dcf','FINAL-RECONCILED-2225.json':'da229fcef8c2ad247d43e7c0971ade4f2f4883394022474793d73e83d1e84158'}
assert r(R+'^^')=='9cb78f5cbe08e8639cb1d40db5069323791ef9fb'
previous=js('record/claims.json',R+'^^')['claims'];assert len(previous)==2162 and claims[:2162]==previous
for name,v in pins.items():assert h((H/name).read_bytes())==v
o=dict(remote_commit=R,local_commit=L,identical_tree=T,remote_scientific_parent=P,verified_presentation_tree=pre,real_main_ancestor=main,old_main_rows_preserved=len(base),total_claims=len(claims),external_contracts=len(extern),latest_assets_exact=total,finite_replay_hashes_and_pass=len(f),independent_integration_and_merger_receipts=pins,structural_gates=len(st),receipt_only_delta=extra,physical_pdf_sha256=s['pdf_sha256'],physical_pdf_bytes=s['pdf_bytes'],pdfinfo_pages=4949,tex_input_blobs=142,build_pass_logs=3,final_log_sha256=s['latex_log_sha256'],scope='Exact fetched remote tree, immutable primary local PDF, three logs and reconciled scientific source hashes. Not hosted CI, branch protection, or independent proof of the BGS conjecture.')
out=H/'FINAL-RECONCILED-2234.json';out.write_text(json.dumps(o,indent=2)+'\n');print(h(out.read_bytes()))
