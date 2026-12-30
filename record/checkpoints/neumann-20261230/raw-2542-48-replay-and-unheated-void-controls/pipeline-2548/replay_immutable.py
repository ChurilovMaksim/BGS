"""Fresh immutable-source run for all seven programs and bounded Lean kernels.
Deliberately contains no source mutations. Adverse tests are a separate ledger.
"""
from spec import *
import subprocess,os,sys,ast,tempfile
Z=R/E;A=json.loads((Z/'verifier_adaptations.json').read_bytes())['adaptations'];env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0'};env['LEAN_PATH']=':'.join(str(p) for p in (W/'lean-deps/.lake/packages').glob('*/.lake/build/lib/lean'));rows=[]
def go(cmd,p,n,mode,args=None,env_=env):
 z=subprocess.run(cmd,cwd=R,capture_output=True,env=env_,input=args,timeout=900);a=dict(claim='BGS-TRACE-'+str(n),mode=mode,source_name=p.name,source_sha256=sha(p),exit=z.returncode,stdout=z.stdout.decode(),stderr=z.stderr.decode().replace(str(W),'<workspace>'));return z,a
def success(z,a):assert z.returncode==0,(a['mode'],a['source_name'],a['stderr'][-900:]);a['status']='PASS';rows.append(a)
for c in claims:
 n=c['n']
 for x in [a for a in A if a['tag'].startswith(str(n)+'-')]:
  pf=W/x['checkpoint_path'];f=R/x['maintained'];assert sha(pf)==x['original_sha256'] and sha(f)==x['maintained_sha256'];outs=[]
  for mode,p in [('original',pf),('maintained',f),('maintained-repeat',f)]:
   z,a=go([sys.executable,str(p)],p,n,mode);success(z,a);outs.append(z.stdout)
  assert len(set(outs))==1,(n, x['tag']);assert sha(pf)==x['original_sha256'] and sha(f)==x['maintained_sha256']
  for tag,flag,value in [('O',['-O'],'0'),('OO',['-OO'],'0'),('env1',[],'1'),('env2',[],'2')]:
   z,a=go([sys.executable,*flag,str(f)],f,n,'optimizer-refusal-'+tag,env_={**env,'PYTHONOPTIMIZE':value});assert z.returncode!=0 and (b'RuntimeError:' in z.stderr or b'AssertionError:' in z.stderr),(f,tag);a['status']='PASS';rows.append(a)
 for orig in c['lean']:
  p=R/'formalization/Bgs'/orig.name;assert sha(p)==sha(orig);s=p.read_text();ns=re.search(r'^namespace (\S+)',s,re.M)[1];exp={ns+'.'+v for v in re.findall(r'^(?:theorem|lemma)\s+([^\s(:]+)',s,re.M)};l=str(W/'toolchain/lean-4.33.1-linux/bin/lean');z,a=go([l,'-j1',str(p)],p,n,'lean');assert not z.stderr and b'warning:' not in z.stdout and b'sorryAx' not in z.stdout;success(z,a);read=lambda x:set(re.findall(r"^'([^']+)' (?:depends on axioms:|does not depend on any axioms)",x.decode(),re.M));seen=read(z.stdout);assert seen<=exp
  if seen!=exp:
   probe=s+''.join('#print axioms '+q+'\n' for q in sorted(exp-seen));z,a=go([l,'-j1','--stdin'],p,n,'lean-axiom-probe',args=probe.encode());assert not z.stderr and b'warning:' not in z.stdout and b'sorryAx' not in z.stdout and read(z.stdout)==exp;a['appended_probe_sha256']=hashlib.sha256(probe.encode()).hexdigest();a['declarations']=sorted(exp);success(z,a)
 print(n,'immutable positives/guards/Lean pass',flush=True)
(Z/'finite_replay.json').write_text(json.dumps(dict(scope='Fresh unaltered author and repeated maintained executions, four optimizer refusals, bounded Lean axioms. Scientific negative controls are tracked separately.',runs=rows),ensure_ascii=False,indent=2)+'\n');print('TOTAL',len(rows),flush=True)
