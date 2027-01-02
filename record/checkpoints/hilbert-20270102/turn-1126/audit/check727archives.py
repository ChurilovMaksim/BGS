import os,hashlib,subprocess as S,json,zipfile,sys
from pathlib import Path
out=Path('/workspace/shared/hilbert0102/audit');base=out.parent/'base'
head='b1e640c50b35d218154aa710634bd3cab2eb4d07'
def git(*a):return S.check_output(['git','-C',str(base),*a])
tree=git('ls-tree','-r','-z',head).split(b'\0'); mp={x.split(b'\t')[1].decode():x.split(b'\t')[0].split()[2] for x in tree if x}
def sha(data):return hashlib.sha256(data).hexdigest()
z=zipfile.ZipFile(out/'727-manuscript.zip'); c=zipfile.ZipFile(out/'727-computation.zip')
m=json.loads(z.read('build_manifest.json'));csv=json.loads(c.read('checks/_explicit_replay_receipt.json'))
print('replay',[(k,type(v).__name__,len(v) if isinstance(v,(dict,list)) else str(v)[:70]) for k,v in csv.items()][:25],flush=True)
d={}
for n,h in m['source_sha256'].items():
 f=base/n; blob=mp[n];raw=f.read_bytes() if f.exists() else b''
 if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=blob.decode():
  raw=git('cat-file','blob',blob.decode())
 if sha(raw)!=h: raise ValueError(n)
 d[n]=h
pdf=sha(z.read('BGS_unified.pdf'));assert pdf==m['pdf_sha256']
if z.testzip() is not None or c.testzip() is not None: raise ValueError('bad archive member')
receipts={n:{'sha256':sha(c.read(n)),'bytes':len(c.read(n))} for n in c.namelist() if '/_' in n and n.endswith('receipt.json') and n.count('/')<=2}
vals={'head':head,'tree':git('rev-parse',head+'^{tree}').decode().strip(),'github_reported_artifact_digests':{'manuscript':'36c518dfc67acca8e3bc342fc68a94b9c6a1fe35b4e66671dfbd06c28fdeda92','computation':'546ad20baebe3fdff3fedfcd9672f5f4f076026aef8c1a4d5e359111869f4fff'},'actual_archive_digests':{n:sha((out/f'727-{n}.zip').read_bytes()) for n in ('manuscript','computation')},'manuscript':{'manifest_sha256':sha(z.read('build_manifest.json')),'status':m['status'],'pdf_sha256':pdf,'pages':m['page_count'],'pdf_bytes':m['pdf_bytes'],'verified_against_exact_head':len(d),'all_source_sha256':d},'computation':{'archive_entries':len(c.infolist()),'selected_top_receipts':receipts,'foreground_explicit_replay_status':csv.get('status')},'note':'Both ZIP archives passed all-member integrity checks. Verification of constituents is not an independent proof of all existing scientific theorems.'}
if vals['actual_archive_digests']!=vals['github_reported_artifact_digests']:raise ValueError('archive digest')
(out/'727-artifact-integrity.json').write_text(json.dumps(vals,sort_keys=True,indent=2)+'\n')
print('verified',len(d),'PDF',pdf,'computation file entries',len(c.infolist()),'top receipts',len(receipts))

