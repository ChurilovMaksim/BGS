import json,os,subprocess,sys,hashlib,ast,tempfile
from pathlib import Path
R=Path('repo').resolve();q=json.load(open('next_meta.json'));out=R/q['E'];rows=[];env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONOPTIMIZE='0')
for tag,src,name in [('fixed-echo','../inverse-global/coherent-cross-echo/guards.json','verify_native_fixed_difference_echo.py'),('mask','../inverse-global/coherent-mask-deletion/guards.json','verify_native_coherent_mask_deletion.py')]:
 path=R/'computations/verification'/name
 for c in json.load(open(src)):
  r=subprocess.run([sys.executable,*c['opt'],str(path),'--adverse',c['adverse']],cwd=R,env={**env,**c['env']},capture_output=True,timeout=60);s=(r.stdout+r.stderr).decode();assert r.returncode==c['exit'] and c['verified_exact_diagnostic'] in s and 'adverse unexpectedly survived' not in s,(tag,c,s);rows.append(dict(tag=tag,case=c,diagnostic_verified=True,exit=r.returncode,source_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
for a in q['adaptations']:
 if a['kind'] not in ['explicit','guarded']:continue
 src=R/a['maintained'];tree=ast.parse(src.read_text());chosen=None
 # Mutate one actual scientific predicate in the maintained verifier, not guard or input validation.
 for n in ast.walk(tree):
  if isinstance(n,ast.If) and isinstance(n.test,ast.UnaryOp) and isinstance(n.test.op,ast.Not) and isinstance(n.body[0],ast.Raise) and isinstance(n.body[0].exc,ast.Call) and getattr(n.body[0].exc.func,'id','')=='RuntimeError' and not (isinstance(n.test.operand,ast.Name) and n.test.operand.id=='__debug__'):
   chosen=n;break
 if chosen is None:
  for n in ast.walk(tree):
   if isinstance(n,ast.Call) and getattr(n.func,'id','')=='require' and n.args:
    chosen=n;break
 assert chosen is not None,src
 if isinstance(chosen,ast.If):chosen.test.operand=ast.Constant(False)
 else:chosen.args[0]=ast.Constant(False)
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/src.name;mutant=ast.unparse(tree)+'\n';p.write_text(mutant);r=subprocess.run([sys.executable,str(p)],cwd=R,env=env,capture_output=True,timeout=90);s=(r.stdout+r.stderr).decode();assert r.returncode!=0 and 'RuntimeError:' in s,(a['tag'],s);rows.append(dict(tag=a['tag'],mode='actual_scientific_predicate_false_control',source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),mutant_sha256=hashlib.sha256(mutant.encode()).hexdigest(),line=chosen.lineno,exit=r.returncode,stderr=s.replace(str(d),'<isolated-test>')))
(out/'adverse_replay.json').write_text(json.dumps(dict(scope='Fresh exact manifest-bound countercontrols on maintained code; for other checks one actual scientific predicate forced false, no analytic inference.',runs=rows),indent=2)+'\n');print('PASS',len(rows))
