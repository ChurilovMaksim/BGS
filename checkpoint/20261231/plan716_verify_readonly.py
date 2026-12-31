import sys, pathlib, hashlib, subprocess, json, types
R=pathlib.Path('int-resume31/repo').resolve();sys.path.insert(0,str(R/'computations/maintenance'));import verify_workspace as v
raw=subprocess.check_output(['git','-C',str(R),'ls-files','-s','-z']);tree={};count=0
for line in raw.split(b'\0'):
 if not line:continue
 meta,path=line.split(b'\t',1);mode,sha,stage=meta.split();assert stage==b'0';p=R/path.decode();data=p.read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest().encode()==sha,path
 d=tree;parts=path.split(b'/')
 for name in parts[:-1]:d=d.setdefault(name,{})
 d[parts[-1]]=(mode,bytes.fromhex(sha.decode()));count+=1
def htree(t):
 parts=[]
 for name,vv in sorted(t.items(),key=lambda kv:kv[0]+(b'/' if isinstance(kv[1],dict) else b'')):
  mode,h=(b'40000',htree(vv)) if isinstance(vv,dict) else vv;parts.append(mode+b' '+name+b'\0'+h)
 data=b''.join(parts);return hashlib.sha1(b'tree '+str(len(data)).encode()+b'\0'+data).digest()
assert htree(tree).hex()=='708bba9f9bebcdacde810f481b303ad5a14b711a';print('EXACT_TREE',count,htree(tree).hex())
manifest=v.source_manifest();assert len(manifest)==count
s=pathlib.Path(v.__file__).read_text();start=s.index('    resonance_certificate=');end=s.index('    if args.plan_only:',start);src='if True:\n'+s[start:end];g=v.__dict__.copy();g.update(args=types.SimpleNamespace(only=[],build=pathlib.Path('/tmp/read-only-plan-build'),logs=pathlib.Path('/tmp/read-only-plan-logs')),certificate_directory=pathlib.Path('/tmp/read-only-plan-logs/certificates-fixed'),parser=types.SimpleNamespace(error=lambda m:(_ for _ in ()).throw(RuntimeError(m))));exec(compile(src,'memory-only-plan-block','exec'),g);p=g['complete_plan'];digest=g['complete_plan_sha256'];counts=[sum(v.owner(row['name'],8,row['producer'])==i for row in p)for i in range(8)];print(json.dumps(dict(scope='plan-only not verification; exact local index and file bytes independently reconstructed to remote #716 Git tree',tree=htree(tree).hex(),source_files=count,source_manifest_sha256=v.manifest_digest(manifest),complete_plan_sha256=digest,invocations=len(p),shard_counts=counts)))
