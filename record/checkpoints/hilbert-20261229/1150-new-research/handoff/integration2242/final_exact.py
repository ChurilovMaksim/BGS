from pathlib import Path
import hashlib,subprocess,json
h=lambda b:hashlib.sha256(b).hexdigest();g=lambda *a:subprocess.check_output(['git',*a]);H=Path('/workspace/shared/hilbert/dec29/handoff')
L='77631c091b12ac4955705a7239bf1f146132f3fc';R='af2f60f18859fb27b5636db4de7ab32e44445b10';P='ca749e98bac9c19ffa940b350e2c62f39de18b16';main='2f1a41217ee7909469028b35c7749d225d13de2a';T='d7849f65fa7382df15f46342970d608337c523f3';pre='c5745b3675101d61e606dfdb380d1beab6d36c99'
r=lambda x:g('rev-parse',x).decode().strip();assert r(L+'^{tree}')==r(R+'^{tree}')==T and r(R+'^')==P and r(L+'^'+'^{tree}')==r(P+'^{tree}')==pre
assert subprocess.run(['git','merge-base','--is-ancestor',main,R]).returncode==0
d='evidence/research/hilbert_2235_2242_20261229/';blob=lambda p,c=R:g('show',c+':'+p);js=lambda p,c=R:json.loads(blob(p,c));extra=sorted(g('diff','--name-only',P,R).decode().splitlines());assert extra==[d+'strict-pdf-local-runtime.md',d+'strict-pdf.json']
s=js(d+'strict-pdf.json');assert s['status']=='PASS' and not s['forbidden_warnings'] and len(s['passes'])==3 and len(s['source_sha256'])==143 and s['sources_unchanged'] and s['page_count']==4976
assert all(h(blob(path))==sha for path,sha in s['source_sha256'].items())
folder=Path('/workspace/scratch/dc3084d96c94/bgs-pdf-hilbert-reconciled-2242');pdf=folder/'BGS_unified.pdf';assert pdf.stat().st_size==s['pdf_bytes']==29632706 and h(pdf.read_bytes())==s['pdf_sha256']=='0c36a1aafc8a245756127bed5a96f79f4ad0760d24d6d6cb22a36fe86fc5251d'
assert any(x.startswith('Pages:') and int(x.split(':')[1])==4976 for x in subprocess.check_output(['pdfinfo',pdf]).decode().splitlines())
for z in s['passes']:assert z['returncode']==0 and (folder/z['log']).is_file() and h((folder/z['log']).read_bytes())==z['sha256']
assert h((folder/'BGS_unified.log').read_bytes())==s['latex_log_sha256']
assets=js(d+'MANIFEST.json')['assets']; total=0
for row in assets.values():
 for vv in row.values():
  for x in vv:
   assert h(blob(x['path']))==x['sha256']
   if 'original_path'in x: assert h(blob(x['original_path']))==x['original_sha256']
   total+=1
assert total==74
claims=js('record/claims.json')['claims']; base=js('record/claims.json',main)['claims'];assert claims[:len(base)]==base and len(base)==2046 and len(claims)==2179
extern=js('literature/external_dependencies.json')['dependencies']; assert len(extern)==173
f=js(d+'finite_replay.json')['runs'];assert len(f)==24 and all(x['pass_'] and h(blob(x['path']))==x['sha256'] for x in f)
st=js(d+'structural-gates.json');assert len(st)==19 and all(x['returncode']==0 for x in st)
pins={'integration2242/preflight.json':'3d730a3a031d88073f1e3847aad0ae106e7325ee21c43fb360541564aa3075ec','FINAL-RECONCILED-2234.json':'717bcbfb141d438c19702efd82a78408bc1f99ad867bdc80e47ddd8434dbeb07'}
assert r(R+'^^')=='1283c9c5cfb00e5a12ad931ddc56632df608008f'
previous=js('record/claims.json',R+'^^')['claims'];assert len(previous)==2171 and claims[:2171]==previous
for name,v in pins.items():assert h((H/name).read_bytes())==v
assert h(blob('record/audits/trace2217_priority_and_independent_mechanism_20261229.md'))=='8d824d09dddb3c83ffebcee11e2d974a4f59592cc8f8b8fa61d833ebbcd0baca' and js('record/errata.json')['entries'][-1]['id']=='ERR-144'
o=dict(remote_commit=R,local_commit=L,identical_tree=T,remote_scientific_parent=P,verified_presentation_tree=pre,real_main_ancestor=main,old_main_rows_preserved=len(base),total_claims=len(claims),external_contracts=len(extern),latest_assets_exact=total,finite_replay_hashes_and_pass=len(f),independent_integration_and_merger_receipts=pins,structural_gates=len(st),receipt_only_delta=extra,physical_pdf_sha256=s['pdf_sha256'],physical_pdf_bytes=s['pdf_bytes'],pdfinfo_pages=4976,tex_input_blobs=143,build_pass_logs=3,final_log_sha256=s['latex_log_sha256'],scope='Exact fetched remote tree, immutable primary local PDF, three logs and reconciled scientific source hashes. Not hosted CI, branch protection, or independent proof of the BGS conjecture.')
out=H/'FINAL-RECONCILED-2242.json';out.write_text(json.dumps(o,indent=2)+'\n');print(h(out.read_bytes()))
