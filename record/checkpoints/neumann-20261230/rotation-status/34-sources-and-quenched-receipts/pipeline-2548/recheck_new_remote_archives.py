from pathlib import Path
import urllib.request,hashlib,tarfile,gzip,io,json,subprocess,tempfile,os
T=Path(__file__).parent;R=T.parent/'integration-2548'
sets=[('5ad7c8de71071ac7c7148b19f6ef771480d5761b','reproducible-2548',['staged-diff-2542-2548']),('c4f5fa2e7f89c6ddc81e1de40a93f8ba861d3a2b','independent-native-and-heat-packages',['birthday-and-native-displacements','later-native-and-mesoscopic-sources','author-portability-evidence-only'])];out=[];sh=lambda b:hashlib.sha256(b).hexdigest()
for c,d,labels in sets:
 for l in labels:
  b='https://raw.githubusercontent.com/ChurilovMaksim/BGS/'+c+'/record/checkpoints/neumann-20261230/rotation-status/'+d+'/originals-'+l
  m=json.load(urllib.request.urlopen(b+'-archive.json',timeout=50));g=urllib.request.urlopen(b+'.tar.gz',timeout=50).read();assert m['bytes']==len(g) and m['archive_sha256']==sh(g) and m['git_blob']==hashlib.sha1(b'blob '+str(len(g)).encode()+b'\0'+g).hexdigest()
  if 'actual_git_apply_tree' in m:
   with tempfile.TemporaryDirectory() as td:
    e={**os.environ,'GIT_INDEX_FILE':td+'/idx'};git=lambda *a,**kw:subprocess.check_output(['git',*a],cwd=R,env=e,**kw);git('read-tree',m['base']);git('apply','--cached','--binary','-',input=gzip.decompress(g));assert git('write-tree').decode().strip()==m['tree']=='bbd4ab294e50c9991b57d0c32f6b4c86fdfde648'
   extra={'exact_applied_tree':m['tree']}
  else:
   with tarfile.open(fileobj=io.BytesIO(g),mode='r:gz') as t:
    k=t.extractfile('RAW-INPUT-INDEX.json').read();assert sh(k)==m['raw_index_sha256'];a=json.loads(k)['hashes'];assert sorted(t.getnames())==sorted(list(a)+['RAW-INPUT-INDEX.json']) and all(sh(t.extractfile(k).read())==v for k,v in a.items());extra={'individual_source_hashes_checked':len(a)}
  out.append(dict(remote_commit=c,label=l,downloaded_bytes=len(g),sha256=sh(g),**extra));print(out[-1],flush=True)
(T/'remote-2548-latest-verification.json').write_text(json.dumps(out,indent=2)+'\n')
