#!/usr/bin/env python3
"""Independent exact-source finite replay, with positive + -O/-OO negative guards on each canonical script."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse,ast,hashlib,json,os,subprocess,sys,time
if not __debug__:raise RuntimeError('Assertions required')
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=a.out.resolve();d.mkdir(exist_ok=True,parents=True);root=a.repo.resolve();m=json.loads((a.inputs/'frozen-1860-1863.json').read_text());env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',TZ='UTC',PYTHONHASHSEED='0');h=lambda b:hashlib.sha256(b).hexdigest();cases={v['dest']:v['file'] for r in m['claims'] for v in r['verifiers']};assert len(cases)==json.loads((a.inputs/'packet-config.json').read_text())['verifier_count']

def run(case):
 dest,src=case;raw=(a.inputs/'inputs'/src).read_bytes();assert h(raw)==m['sha256'][src];path=root/'computations/verification'/dest;body=path.read_bytes();assert body==subprocess.check_output(['git','-C',str(root),'show','HEAD:computations/verification/'+dest]);s=ast.parse(raw);t=ast.parse(body)
 def strip(t,maybe_doc=False):
  t.body=[v for v in t.body if not (isinstance(v,ast.If) and ast.unparse(v.test)=='not __debug__')];
  if maybe_doc and t.body and isinstance(t.body[0],ast.Expr) and isinstance(t.body[0].value,ast.Constant) and t.body[0].value.value=='Finite exact or numerical scoped verification, not the analytic theorem.': t.body=t.body[1:]
  return ast.dump(t,include_attributes=False)
 doc=ast.get_docstring(s);assert strip(s)==strip(t,doc is None),dest
 logs=[]
 for mode in ('normal','-O','-OO'):
  cmd=[sys.executable,'-B']+([] if mode=='normal' else [mode])+[str(path)]+(['--dense'] if dest=='dual_port_carrier_replay.py' else []);p=subprocess.run(cmd,cwd=root,env=env,capture_output=True,timeout=900);stdout=p.stdout;stderr=p.stderr;log=(d/(dest+'.'+mode.lstrip('-')+'.log'));log.write_bytes(stdout+stderr);ok=(p.returncode==0 and bool(stdout.strip())) if mode=='normal' else (p.returncode!=0 and (b'RuntimeError:' in stderr or b'SystemExit' in stderr) and (b'assert' in stderr.lower() or b'optim' in stderr.lower()) and not stdout.strip());logs.append(dict(mode=mode,returncode=p.returncode,output_sha256=h(stdout+stderr),pass_check=bool(ok)))
 print(('PASS' if all(x['pass_check'] for x in logs) else 'FAIL'),dest,flush=True);return dict(path='computations/verification/'+dest,source_sha256=h(raw),canonical_sha256=h(body),checks=logs)
with ThreadPoolExecutor(max_workers=2) as ex:res=list(ex.map(run,sorted(cases.items())))
report={'checked_commit':subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD']).decode().strip(),'checked_tree':subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD^{tree}']).decode().strip(),'base_for_overlay':m['base_commit'],'scope':'published exact finite/numerical diagnostic scripts, not analytic theorem or full repo CI', 'python':sys.version,'scripts':res,'passed':sum(v['pass_check'] for row in res for v in row['checks'])};(d/'finite-replay.json').write_text(json.dumps(report,indent=2)+'\n');print('passed',report['passed'],'of',3*len(cases));sys.exit(report['passed']!=3*len(cases))
