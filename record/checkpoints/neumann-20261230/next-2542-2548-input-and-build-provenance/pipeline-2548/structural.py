from spec import *
import os,time,subprocess,concurrent.futures
Z=R/E;T=W/'pipeline-2548/structural-outputs';T.mkdir(exist_ok=True);old=json.load(open(R/'evidence/research/neumann_refereed_native_and_positive_heat_2526_2541_20261230/structural-gates.json'))['gates'];jobs=[(x['name'],x['command']) for x in old]+[('native_free_shift_2542_2548_assets',['python','computations/maintenance/tests/test_neumann_free_shift_2542_2548_sources.py'])];env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
def run(t):
 n,c=t;ts=time.monotonic();z=subprocess.run(c,cwd=R,capture_output=True,env=env);s=z.stdout+z.stderr;(T/(n+'.log')).write_bytes(s);print(n,z.returncode,round(time.monotonic()-ts,1),flush=True);return dict(name=n,command=c,exit=z.returncode,status='PASS' if z.returncode==0 else 'FAIL',output_sha256=hashlib.sha256(s).hexdigest(),output_tail=s.decode(errors='replace')[-1000:])
with concurrent.futures.ThreadPoolExecutor(5) as pool:a=list(pool.map(run,jobs))
(Z/'structural-gates.json').write_text(json.dumps(dict(gates=a,scope='Fresh complete 59 structural, deterministic, source, scope, registry, guard and discovery checks. Hosted CI and scientific proof review are separate.'),indent=2)+'\n');print('TOTAL',len(a),sum(x['exit']==0 for x in a),flush=True);assert len(a)==59 and all(x['exit']==0 for x in a)
