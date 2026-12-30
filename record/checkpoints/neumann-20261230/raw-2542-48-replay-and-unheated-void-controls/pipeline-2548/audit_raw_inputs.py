"""Read-only replay of original project artifacts. It does not repair or certify any registry candidate."""
from spec import *
import subprocess,os,sys
env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0'};env['LEAN_PATH']=':'.join(str(p) for p in (W/'lean-deps/.lake/packages').glob('*/.lake/build/lib/lean'));rows=[]
for c in claims:
 for kind,files_ in [('original',c['checks']),('bounded-lean',c['lean'])]:
  for p in files_:
   x=sha(p);assert x==c['assets'][str(p)]
   cmd=[sys.executable,str(p)] if kind=='original' else [str(W/'toolchain/lean-4.33.1-linux/bin/lean'),'-j1',str(p)]
   z=subprocess.run(cmd,cwd=p.parent,capture_output=True,env=env,timeout=420)
   rows.append(dict(claim=c['n'],program=p.name,sha256=x,kind=kind,exit=z.returncode,stdout_sha256=hashlib.sha256(z.stdout).hexdigest(),stderr_sha256=hashlib.sha256(z.stderr).hexdigest()))
   assert z.returncode==0 and sha(p)==x,(p,z.stderr.decode()[-800:])
   if kind=='bounded-lean':assert not z.stderr and b'sorryAx' not in z.stdout and b'warning:' not in z.stdout
 print(c['n'], 'raw source byte identities, original finite and bounded Lean',flush=True)
d=dict(status='PASS',scope='Raw originals only. No registry or maintained-path verification; separate known adaptations blocked.',rows=rows);Path('raw_replay_receipt.json').write_text(json.dumps(d,indent=2)+'\n');print(len(rows),'unchanged original runs',flush=True)
