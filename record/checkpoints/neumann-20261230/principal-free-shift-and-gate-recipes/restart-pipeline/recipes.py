from spec import *
import subprocess,tempfile
T=Path(__file__).parent/'objects';T.mkdir(exist_ok=True)
def git(*a,check=True):return subprocess.run(['git',*a],cwd=R,capture_output=True,check=check)
paths=sorted(set(git('diff','--name-only','HEAD').stdout.decode().splitlines()+git('ls-files','--others','--exclude-standard').stdout.decode().splitlines()));idx=[]
for p in paths:
 e=git('rev-parse','--verify','HEAD:'+p,check=False);basepath=p if e.returncode==0 else None
 if p=='evidence/source_metadata/registry_metadata_20261230_neumann_recovered_2526_2541.json':basepath='evidence/source_metadata/registry_metadata_20261230_neumann_factorial_diffusion_control_2518_2525.json'
 data=(R/p).read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest();r=dict(path=p,sha=blob,n=len(data))
 if basepath is not None:
  base=git('show','HEAD:'+basepath).stdout;prior=git('rev-parse','HEAD:'+basepath).stdout.decode().strip()
  with tempfile.NamedTemporaryFile() as x:
   x.write(base);x.flush();dr=subprocess.run(['git','diff','--no-index','--unified=0','--no-color',x.name,str(R/p)],capture_output=True);assert dr.returncode in(0,1)
  diff=dr.stdout.split(b'\n');hunks=[];i=0
  while i<len(diff):
   line=diff[i];i+=1
   if not line.startswith(b'@@'):continue
   m=re.match(rb'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',line);s=int(m[1]);oc=int(m[2] or 1);nc=int(m[4] or 1);old=[];new=[]
   while len(new)<nc or len(old)<oc:
    x=diff[i];i+=1
    if x.startswith(b'+'):new.append(x[1:]+b'\n')
    elif x.startswith(b'-'):old.append(x[1:]+b'\n')
    else: raise ValueError([p,x])
   if i<len(diff) and diff[i].startswith(b'\\ No newline'):raise ValueError(p)
   hunks.append([s-1 if oc else s,oc,[x.decode() for x in new]])
  bl=[s+b'\n' for s in base.split(b'\n')[:-1]]+([base.split(b'\n')[-1]] if not base.endswith(b'\n') else [])
  for s,d,n in reversed(hunks):bl[s:s+d]=[x.encode() for x in n]
  assert b''.join(bl)==data,p
  r.update(base=prior,hunks=hunks)
 else:r['content']=data.decode()
 fp=T/(blob+'.json');fp.write_text(json.dumps(r,ensure_ascii=False));idx.append({k:r[k] for k in ('path','sha','n')}|dict(recipe_size=fp.stat().st_size))
(Path(__file__).parent/'object-index.json').write_text(json.dumps(idx));print('files',len(idx),'largest_recipe',max(i['recipe_size'] for i in idx),'larger than 60k',sum(i['n']>60000 for i in idx))
