import os,json,subprocess,hashlib,sys,tempfile,re,concurrent.futures
from pathlib import Path
R=Path('repo').resolve();q=json.load(open('next_meta.json'));out=R/q['E'];base=Path('..').resolve();lean=base/'verify-new/tools/lean-4.33.1-linux/bin/lean';packages=base/'verify-new/lean-baseline/.lake/packages'
from config import CONFIG
env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0','LEAN_PATH':':'.join(str(p) for p in sorted(packages.glob('*/.lake/build/lib/lean')))}
sha=lambda b:hashlib.sha256(b).hexdigest();runs=[]
def run(cid,path,mode,cmd,e=env,ok=True,diag=None,stdin=None):
 z=subprocess.run(cmd,cwd=R,capture_output=True,env=e,timeout=1200,input=stdin);s=z.stdout.decode(errors='replace');t=z.stderr.decode(errors='replace');passed=(z.returncode==0 if ok else z.returncode!=0 and (diag is None or diag in t or diag in s));
 if mode.startswith('lean'):passed=passed and 'sorryAx' not in s and not t and 'warning:' not in s
 if not passed:print(cid,mode,'FAIL',z.returncode,s[-700:],t[-700:],flush=True);raise RuntimeError('failed '+mode)
 rec=dict(claim=cid,path=path,sha256=sha((R/path).read_bytes()),mode=mode,exit=z.returncode,status='PASS',stdout=s,stderr=t.replace(str(R),'<repo>').replace(str(base),'<scratch>'));print(cid,mode,'PASS',flush=True);return rec
def check(item):
 num,tag,title,packets,audits,deps,bound=item;cid='BGS-TRACE-'+str(num);result=[]
 p=next(x for x in q['parts'] if x['id']==str(num) and 'verifiers' in x)
 for x in q['adaptations']:
  if not x['maintained'].endswith(tuple(p['verifiers'])):continue
  path=x['maintained'];argv=[sys.executable,path];short=x['tag'];n=run(cid,path,'positive-normal-'+short,argv);nr=run(cid,path,'positive-repeat-'+short,argv);assert n['stdout']==nr['stdout'];result.extend([n,nr]);orig=next((directory,c) for directory,_,_,checks,_ in packets for c in checks if x['original'].endswith('-'+c+'.txt'));raw=base/orig[0]/orig[1];assert sha(raw.read_bytes())==x['original_sha256'];o=run(cid,x['original'],'original-normal-'+short,[sys.executable,str(raw)]);assert o['stdout']==n['stdout'];result.append(o)
  for label,opt,ee in [('O',['-O'],env),('OO',['-OO'],env),('env1',[],{**env,'PYTHONOPTIMIZE':'1'}),('env2',[],{**env,'PYTHONOPTIMIZE':'2'})]:result.append(run(cid,path,'optimizer-refusal-'+short+'-'+label,[sys.executable,*opt,path],ee,ok=False,diag='RuntimeError:'))
 for li in p['lean_info']:
  lp=li['path'];count=li['decl_count'];r=run(cid,lp,'lean',[str(lean),'-j1',lp]);result.append(r)
  if r['stdout'].count('depends on axioms:')+r['stdout'].count('does not depend on any axioms')!=count:
   source=(R/lp).read_bytes();names=re.findall(r'^theorem ([A-Za-z_]+)',source.decode(),re.M);assert len(names)==count;probe=''.join('#print axioms '+li['namespace']+x+'\n' for x in names);r=run(cid,lp,'lean-axiom-probe',[str(lean),'-j1','--stdin'],stdin=source+probe.encode());r.update(exact_appended_probe=probe,probe_sha256=sha(source+probe.encode()));result.append(r)
  assert r['stdout'].count('depends on axioms:')+r['stdout'].count('does not depend on any axioms')==count,(lp,count,r['stdout'])
 (out/f'fresh-replay-{num}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');return result
# sequential compiler execution to avoid prior transient contention
for item in CONFIG:runs.extend(check(item))
(out/'finite_replay.json').write_text(json.dumps(dict(scope='Fresh maintained and original numerical replay, repeated bytes and exact optimizer refusal, actual bounded Lean checks. No analytic proof inferred. Original source-specific runs use same environment for exact equality.',runs=runs),indent=2,ensure_ascii=False)+'\n');print('finite replays',len(runs),'Lean declarations',sum(k[1] for item in CONFIG for p in item[3] for k in p[4]),flush=True)
