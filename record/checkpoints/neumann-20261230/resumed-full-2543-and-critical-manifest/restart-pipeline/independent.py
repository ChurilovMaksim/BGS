from spec import *
import subprocess,os,sys,ast
env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0'};Z=R/E;record=[];pool={}
for r in claims:
 n=r['n'];hashes={v for p,v in r['assets'].items() if str(p).endswith('.py') and Path(p) not in r['checks']}
 assets=[]
 for p,v in r['assets'].items():
  p=Path(p)
  if p.suffix=='.md' and p not in r['proofs'] and ('audit' in p.name.lower() or 'independent' in p.parts):assets.append(dict(path=str(p.relative_to(W)),sha256=v))
 assert assets,(n,'no separately signed analytic evidence')
 audit=[]
 for v in hashes:
  # Select original workspace location whenever a byte-identical complete independent script is bundled by an author.
  candidates=[Path(p) for p,h in r['assets'].items() if h==v and p.endswith('.py')]
  for root in ('frontier','root-audit','signed_giant62','spectral62','operator-external-audits'):
   candidates+=list(p for p in (W/root).glob('*.py') if sha(p)==v)
  candidates=sorted(set(candidates),key=lambda p:(len(p.relative_to(W).parts),str(p)))
  if v not in pool:
   last=None
   for p in candidates:
    assert sha(p)==v;z=subprocess.run([sys.executable,str(p)],cwd=W,capture_output=True,env=env,timeout=300)
    if z.returncode==0:break
    last=z.stderr.decode()[-320:]
    if b'FileNotFoundError:' not in z.stderr:raise RuntimeError((n,str(p),last))
   else:raise RuntimeError((n,v,candidates,last))
   pool[v]=dict(program=str(p.relative_to(W)),sha256=v,exit=z.returncode,status='PASS',stdout=z.stdout.decode(),stderr=z.stderr.decode().replace(str(W),'<workspace>'))
  audit.append(pool[v]);print('independent source/finite replay',n,pool[v]['program'],flush=True)
 assert audit,(n,'no independently executed other program')
 record.append(dict(id='BGS-TRACE-'+str(n),scope=r['boundary'],signed_source_reviews=assets,original_proof_sha256=[sha(x) for x in r['proofs']],independent_runs=audit))
(Z/'review_receipts.json').write_text(json.dumps(dict(scope='Reviewed frozen source versions; actual independently authored finite replay; not full mechanical proof or original BGS selection.',rows=record),ensure_ascii=False,indent=2)+'\n');print('TOTAL independent distinct',len(pool),flush=True)
