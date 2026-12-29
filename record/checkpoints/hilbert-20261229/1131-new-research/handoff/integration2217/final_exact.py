from pathlib import Path
import hashlib,subprocess,json
h=lambda b:hashlib.sha256(b).hexdigest();g=lambda *a:subprocess.check_output(['git',*a]);H=Path('/workspace/shared/hilbert/dec29/handoff')
L='d07e4783aebf245200d358c61449b7156ffa808f';R='ef3198c7c882763b33c06a78a22dfc7053dc3992';P='d3c87f85925f0394d69df35eb623a6381b095e16';main='2f1a41217ee7909469028b35c7749d225d13de2a';T='defce8b8d76eaab888a58025141b80a969909f75';pre='79446d86552fa267e9498da6257c91da67026c02'
r=lambda x:g('rev-parse',x).decode().strip();assert r(L+'^{tree}')==r(R+'^{tree}')==T and r(R+'^')==P and r(L+'^'+'^{tree}')==r(P+'^{tree}')==pre
assert subprocess.run(['git','merge-base','--is-ancestor',main,R]).returncode==0
d='evidence/research/hilbert_2209_2217_20261229/';blob=lambda p,c=R:g('show',c+':'+p);js=lambda p,c=R:json.loads(blob(p,c));extra=sorted(g('diff','--name-only',P,R).decode().splitlines());assert extra==[d+'strict-pdf-local-runtime.md',d+'strict-pdf.json']
s=js(d+'strict-pdf.json');assert s['status']=='PASS' and not s['forbidden_warnings'] and len(s['passes'])==3 and len(s['source_sha256'])==140 and s['sources_unchanged'] and s['page_count']==4897
assert all(h(blob(path))==sha for path,sha in s['source_sha256'].items())
folder=Path('../bgs-pdf-hilbert-reconciled-2217-layout');pdf=folder/'BGS_unified.pdf';assert pdf.stat().st_size==s['pdf_bytes']==29135603 and h(pdf.read_bytes())==s['pdf_sha256']=='760b387fedce0cb2dae896ab6bf1f47d4a8c3f1802151636a3112ead1a3a56ac'
assert any(x.startswith('Pages:') and int(x.split(':')[1])==4897 for x in subprocess.check_output(['pdfinfo',pdf]).decode().splitlines())
for z in s['passes']:assert z['returncode']==0 and (folder/z['log']).is_file() and h((folder/z['log']).read_bytes())==z['sha256']
assert h((folder/'BGS_unified.log').read_bytes())==s['latex_log_sha256']
assets=js(d+'MANIFEST.json')['assets']; total=0
for row in assets.values():
 for vv in row.values():
  for x in vv:
   assert h(blob(x['path']))==x['sha256']
   if 'original_path'in x: assert h(blob(x['original_path']))==x['original_sha256']
   total+=1
assert total==100
claims=js('record/claims.json')['claims']; base=js('record/claims.json',main)['claims'];assert claims[:len(base)]==base and len(base)==2046 and len(claims)==2154
extern=js('literature/external_dependencies.json')['dependencies']; assert len(extern)==170
f=js(d+'finite_replay.json')['runs'];assert len(f)==33 and all(x['pass_'] and h(blob(x['path']))==x['sha256'] for x in f)
st=js(d+'structural-gates.json');assert len(st)==18 and all(x['returncode']==0 for x in st)
pins={'integration2217/preflight.json':'2f19b9debdc301f840221c7d1d0775f9f40701759296cc86d41acfddcc705880','integration2217/presentation-exact-remote.json':'5c29f23e44d077a3f882c10678c9d70ec003c8572d05a7622f8416b6f1ff9ba3','reconcile/union_provenance.json':'afde27de7dedf331f19d2edbbe7e98de4ac4e296ba5f543b27bbbeb4867e0a09'}
for name,v in pins.items():assert h((H/name).read_bytes())==v
o=dict(remote_commit=R,local_commit=L,identical_tree=T,remote_scientific_parent=P,verified_presentation_tree=pre,real_main_ancestor=main,old_main_rows_preserved=len(base),total_claims=len(claims),external_contracts=len(extern),latest_assets_exact=total,finite_replay_hashes_and_pass=len(f),independent_integration_and_merger_receipts=pins,structural_gates=len(st),receipt_only_delta=extra,physical_pdf_sha256=s['pdf_sha256'],physical_pdf_bytes=s['pdf_bytes'],pdfinfo_pages=4897,tex_input_blobs=140,build_pass_logs=3,final_log_sha256=s['latex_log_sha256'],scope='Exact fetched remote tree, immutable primary local PDF, three logs and reconciled scientific source hashes. Not hosted CI, branch protection, or independent proof of the BGS conjecture.')
out=H/'FINAL-RECONCILED-2217.json';out.write_text(json.dumps(o,indent=2)+'\n');print(h(out.read_bytes()))
