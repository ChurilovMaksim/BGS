from spec import *
import subprocess,tempfile,os,ast,sys
env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0'};Z=R/E;m=json.load(open(Z/'MANIFEST.json'));ad=json.load(open(Z/'verifier_adaptations.json'))['adaptations'];runs=[];adverse=[];indeps=[];L=W/'toolchain/lean-4.33.1-linux/bin/lean';env['LEAN_PATH']=':'.join(str(p) for p in (W/'lean-deps/.lake/packages').glob('*/.lake/build/lib/lean'));h=lambda b:hashlib.sha256(b).hexdigest()
def run(cmd,e=env,stdin=None):return subprocess.run(cmd,cwd=R,env=e,input=stdin,capture_output=True,timeout=900)
def rec(n,mode,p,z):
 return dict(claim='BGS-TRACE-'+str(n),mode=mode,source_name=p.name,source_sha256=sha(p),exit=z.returncode,status='PASS',stdout=z.stdout.decode(errors='replace'),stderr=z.stderr.decode(errors='replace').replace(str(W),'<workspace>'))
for row in claims:
 n=row['n']
 for x in [a for a in ad if a['tag'].startswith(str(n)+'-')]:
  f=R/x['maintained'];pf=W/x['checkpoint_path'];assert sha(pf)==x['original_sha256'];outs=[]
  for mode,p in [('maintained',f),('maintained-repeat',f),('original',pf)]:
   z=run([sys.executable,str(p)]);assert z.returncode==0,(x['tag'],mode,z.stderr[-800:]);outs.append(z.stdout);runs.append(rec(n,mode,p,z))
  assert len(set(outs))==1,(n,outs)
  for tag,flag,value in [('O',['-O'],'0'),('OO',['-OO'],'0'),('env1',[],'1'),('env2',[],'2')]:
   z=run([sys.executable,*flag,str(f)],{**env,'PYTHONOPTIMIZE':value});assert z.returncode!=0 and (b'RuntimeError:' in z.stderr or b'AssertionError:' in z.stderr),(f,tag);runs.append(rec(n,'optimizer-refusal-'+tag,f,z))
  # Fail an actual scientific bool operand, not I/O or startup: choose a semantic assertion call in the same file.
  a=ast.parse(f.read_text());chosen=None
  for c in ast.walk(a):
   if isinstance(c,ast.Call) and getattr(c.func,'id','') in ('require','req','check','need','ck','demand','ok','C') and c.args and not (isinstance(c.args[0],ast.Name) and c.args[0].id=='__debug__'):
    fun=next((x for x in ast.walk(a) if isinstance(x,ast.FunctionDef) and x.name==c.func.id),None)
    if fun is None:continue
    nd=next((v for v in ast.walk(fun) if isinstance(v,ast.If) and isinstance(v.test,ast.UnaryOp) and isinstance(v.test.op,ast.Not) and isinstance(v.body[0],ast.Raise)),None)
    if nd is None:continue
    val=nd.test.operand
    if isinstance(val,ast.Call) and getattr(val.func,'id','')=='bool' and len(val.args)==1:val=val.args[0]
    if not isinstance(val,ast.Name):continue
    idx=[x.arg for x in fun.args.args].index(val.id);c.args[idx]=ast.Constant(False);chosen=c;break
  if chosen is None:
   for c in ast.walk(a):
    if isinstance(c,ast.If) and isinstance(c.body[0],ast.Raise) and isinstance(c.body[0].exc,ast.Call) and getattr(c.body[0].exc.func,'id','')=='RuntimeError' and not any(isinstance(v,ast.Name) and v.id=='__debug__' for v in ast.walk(c.test)) and 'hexdigest' not in ast.unparse(c.test):
     c.test=ast.Constant(True);chosen=c;break
  assert chosen is not None,f
  with tempfile.TemporaryDirectory() as td:
   temp=Path(td);mut=temp/x['maintained'];mut.parent.mkdir(parents=True,exist_ok=True);mut.write_text(ast.unparse(a)+'\n')
   for c in x['changes']:
    if c['kind']=='canonical_frozen_proof_locator':
     p=temp/c['proof'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((R/c['proof']).read_bytes())
   z=run([sys.executable,str(mut)]);assert z.returncode!=0 and any(l in z.stderr for l in (b'RuntimeError:',b'ArithmeticError:',b'AssertionError:')),(f,z.stderr[-600:]);rr=rec(n,'scientific-predicate-mutant',f,z);rr.update(mutant_sha256=sha(mut),line=chosen.lineno,stderr=rr['stderr'].replace(td,'<mutant>'));adverse.append(rr)
  print('fresh original, maintained repeat and four optimizer refusals; scientific mutant rejected',n,x['tag'],flush=True)
 for lp in row['lean']:
  pf=R/'formalization/Bgs'/lp.name;assert sha(pf)==sha(lp);s=pf.read_text();ns=re.search(r'^namespace (\S+)',s,re.M)[1];names={ns+'.'+n for n in re.findall(r'^(?:theorem|lemma)\s+([^\s(:]+)',s,re.M)};expected=set(names);p=run([str(L),'-j1',str(pf)]);assert p.returncode==0 and not p.stderr and b'warning:' not in p.stdout and b'sorryAx' not in p.stdout,(pf,p.stdout[-600:],p.stderr[-600:]);runs.append(rec(n,'lean',pf,p));read=lambda v:set(re.findall(r"^'([^']+)' (?:depends on axioms:|does not depend on any axioms)",v.decode(),re.M));seen=read(p.stdout);assert seen<=expected;(assertion:=len(seen))
  if seen!=expected:
   missing=sorted(expected-seen);probe=''.join('#print axioms '+q+'\n' for q in missing);p=run([str(L),'-j1','--stdin'],stdin=s.encode()+probe.encode());assert p.returncode==0 and read(p.stdout)==expected and not p.stderr and b'warning:' not in p.stdout and b'sorryAx' not in p.stdout,lp;rr=rec(n,'lean-axiom-probe',pf,p);rr.update(declarations=sorted(expected),appended_probe_sha256=h((s+probe).encode()));runs.append(rr)
  print('bounded Lean',n,len(names),flush=True)
 (Z/('fresh-replay-'+str(n)+'.json')).write_text(json.dumps([q for q in runs if q['claim']=='BGS-TRACE-'+str(n)],ensure_ascii=False,indent=2)+'\n')
(Z/'finite_replay.json').write_text(json.dumps(dict(scope='Fresh original/repeated maintained numerical runs, four optimizer refusals and bounded Lean only; not a formalization of the full analytic theorem.',runs=runs),ensure_ascii=False,indent=2)+'\n')
(Z/'adverse_replay.json').write_text(json.dumps(dict(scope='False mathematical-predicate mutant for every maintained finite program.',runs=adverse),ensure_ascii=False,indent=2)+'\n')
print('TOTAL',len(runs),'adverse',len(adverse),flush=True)
