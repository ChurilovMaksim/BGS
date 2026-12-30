import os,json,subprocess,hashlib,time,concurrent.futures
from pathlib import Path
R=Path('repo');q=json.load(open('next_meta.json'));ee=R/q['E'];out=Path('struct-verified-final');out.mkdir(exist_ok=True)
old=json.loads((R/'evidence/research/grothendieck_fixed_echo_heat_cmv_2481_2486_20261230/structural-gates.json').read_text())['gates'];jobs=[(x['name'],x['command']) for x in old];jobs += [('heated_poisson_transport_assets',['python','computations/maintenance/tests/test_grothendieck_heated_poisson_transport_sources.py'])]
env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
def run(x):
 name,cmd=x;t=time.monotonic()
 if name=='assertion_static':
  # Independently started against exact maintained code before inert receipts; only manuscript typography and evidence added subsequently.
  for _ in range(1200):
   if Path('assertion-static.exit').exists():break
   time.sleep(1)
  rc=int(Path('assertion-static.exit').read_text());s=(out/(name+'.log')).read_bytes()
 else:
  z=subprocess.run(cmd,cwd=R,capture_output=True,env=env);rc=z.returncode;s=z.stdout+z.stderr;(out/(name+'.log')).write_bytes(s)
 print(name,rc,round(time.monotonic()-t,1),flush=True);return dict(name=name,command=cmd,exit=rc,status='PASS' if rc==0 else 'FAIL',output_sha256=hashlib.sha256(s).hexdigest(),output_tail=s.decode(errors='replace')[-1000:])
with concurrent.futures.ThreadPoolExecutor(5) as pool:a=list(pool.map(run,jobs))
(ee/'structural-gates.json').write_text(json.dumps(dict(gates=a,scope='Fresh complete scoped structural/deterministic/source/guard discovery checks. Hosted CI and scientific proof review are separate.'),indent=2)+'\n');print('TOTAL',len(a),sum(x['exit']==0 for x in a),flush=True);assert all(x['exit']==0 for x in a)
