"""Nonmodifying diagnosis of every assembled source, with each failure retained; no registry admission."""
from spec import *
import subprocess,sys,os
E0={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0'};Z=R/E;A=json.loads((Z/'verifier_adaptations.json').read_bytes())['adaptations'];out=[]
for x in A:
 orig=W/x['checkpoint_path'];can=R/x['maintained'];assert sha(orig)==x['original_sha256'] and sha(can)==x['maintained_sha256'];rr=[];s=[]
 for mode,f,flag,opt,expected in [('original',orig,[],'0',0),('maintained',can,[],'0',0),('repeat',can,[],'0',0),('optimizer-O',can,['-O'],'0',1),('optimizer-OO',can,['-OO'],'0',1),('optimizer-env1',can,[],'1',1),('optimizer-env2',can,[],'2',1)]:
  z=subprocess.run([sys.executable,*flag,str(f)],cwd=R,env={**E0,'PYTHONOPTIMIZE':opt},capture_output=True,timeout=420)
  ok=(z.returncode==0 if expected==0 else z.returncode!=0 and (b'RuntimeError:' in z.stderr or b'AssertionError:' in z.stderr))
  if expected==0:s.append(hashlib.sha256(z.stdout).hexdigest())
  rr.append(dict(mode=mode,exit=z.returncode,status='PASS' if ok else 'FAIL',stdout_sha256=hashlib.sha256(z.stdout).hexdigest(),stderr_sha256=hashlib.sha256(z.stderr).hexdigest(),diagnostic=z.stderr.decode().splitlines()[-1].replace(str(R),'<repository>').replace(str(W),'<workspace>')[:500] if not ok and z.stderr else None))
 assert sha(orig)==x['original_sha256'] and sha(can)==x['maintained_sha256'];rec=dict(claim=x['tag'].split('-')[0],source=x['original_sha256'],canonical=x['maintained_sha256'],observed_stdout_exact=len(set(s))==1,rows=rr)
 rec['status']='PASS' if rec['observed_stdout_exact'] and all(z['status']=='PASS' for z in rr) else 'FAIL';out.append(rec);print(rec['claim'],rec['status'],flush=True)
d=dict(scope='Read-only exact maintained portability: failures remain failures and block promotion. Not a complete integrated packet pass and no CI change.',rows=out);Path('maintained_portability_diagnostics.json').write_text(json.dumps(d,indent=2)+'\n');print({z['claim']:z['status'] for z in out})
if any(z['status']!='PASS' for z in out):sys.exit(1)
