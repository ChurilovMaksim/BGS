"""Inject real mistakes into isolated temporary replicas of candidate formula implementations only. Preserve every author check expression. Never alter original proof, checker, threshold, assertions, CI, or workflow."""
from pathlib import Path
import ast,copy,hashlib,json,tempfile,os,subprocess,sys,concurrent.futures
R=Path(sys.argv[1]).resolve();E=R/'evidence/research/neumann_aperture_rigidity_and_native_primitive_2549_2565_20261231';A=json.loads((E/'verifier_adaptations.json').read_bytes())['adaptations'];pf={v['id']:v for v in json.loads((E/'proof_sources.json').read_bytes())}
F={2549:('adj','realadj','drop complex conjugation from the candidate endpoint adjoint'),2550:('H','twice','double the candidate Herglotz integral at the saddle'),2551:('adj','twice','double the candidate integer adjugate'),2552:('det','revs','reverse candidate winding orientation in the determinant'),2553:('adj','realadj','replace adjoint by plain transpose in the candidate covariance'),2554:('W','twice','misnormalize a metaplectic Weyl representative'),2555:('powlow','twice','double the candidate lower exponential polynomial'),2556:('measure','weights','double only the physical spectral weights returned by the candidate'),2557:('Mx','offset','add a unit to the first coordinate in the candidate integer transport'),2558:('apert','pairweights','double weights of the candidate positive aperture'),2559:('W','twice','misnormalize the Weyl basis in the dictionary candidate'),2560:('T','twice','double the Cayley transform at its origin'),2561:('curv','twice','double the candidate classical curvature, leaving the quantum phases unchanged'),2562:('h','inverse','invert the candidate radial escape weight'),2563:('W','twice','misnormalize the edge-recoupling Weyl basis'),2564:('adj','realadj','replace the product-aperture adjoint by a plain transpose'),2565:('wave','twice','misnormalize the finite Weyl wave in the sharp Egorov model')}
H=lambda b:hashlib.sha256(b).hexdigest();env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONOPTIMIZE':'0','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'};cx={'check','ck','need','require','req','ok','C','near','err','bad','demand','ensure'}
def cond(s):
 d=ast.parse(s);return sorted(ast.dump(z if isinstance(z,(ast.Call,ast.Assert)) else z.test) for z in ast.walk(d) if isinstance(z,(ast.Assert,ast.If)) or isinstance(z,ast.Call) and getattr(z.func,'id','') in cx)
def apply(src,fun,how,n):
 a=ast.parse(src);fs=[p for p in ast.walk(a) if isinstance(p,ast.FunctionDef) and p.name==fun];assert fs
 for fn in fs:
  for v in ast.walk(fn):
   if not isinstance(v,ast.Return):continue
   e=v.value
   if how=='realadj':e=ast.Attribute(ast.Name(fn.args.args[0].arg,ast.Load()),'T',ast.Load())
   elif how=='twice':e=ast.BinOp(ast.Constant(2),ast.Mult(),e)
   elif how=='revs':e=ast.UnaryOp(ast.USub(),e)
   elif how=='inverse':e=ast.BinOp(ast.Constant(1),ast.Div(),e)
   elif how in ('weights','pairweights','offset'):
    assert isinstance(e,ast.Tuple)
    i=0 if how=='offset' else 1;e.elts[i]=ast.BinOp(e.elts[i],ast.Add() if how=='offset' else ast.Mult(),ast.Constant(1 if how=='offset' else 2))
   else:raise ValueError(how)
   v.value=e
 ast.fix_missing_locations(a);return ast.unparse(a)+'\n'
def run(k):
 n=int(k['tag'].split('-')[0]);cid='BGS-TRACE-'+str(n);path=R/k['maintained'];s=path.read_text();f=H(s.encode());assert f==k['maintained_sha256'];fun,how,reason=F[n];mut=apply(s,fun,how,n);cc=cond(s);assert cc==cond(mut) and f!=H(mut.encode()),n
 with tempfile.TemporaryDirectory() as td:
  t=Path(td);check=t/k['maintained'];check.parent.mkdir(parents=True)
  src=pf[cid]['path'];fp=t/src;fp.parent.mkdir(parents=True);fp.write_bytes((R/src).read_bytes());assert H(fp.read_bytes())==pf[cid]['raw_sha256']
  if n==2562:(check.parent/'directed_weighted_radical_level33.py').write_bytes((path.parent/'directed_weighted_radical_level33.py').read_bytes())
  check.write_text(s);z=subprocess.run([sys.executable,str(check)],cwd=t,capture_output=True,env=env,timeout=320);assert z.returncode==0,(cid,z.stderr[-500:]);positive=H(z.stdout);check.write_text(mut);z=subprocess.run([sys.executable,str(check)],cwd=t,capture_output=True,env=env,timeout=320);msg=z.stderr.decode().replace(td,'<temporary-replica>');ok=z.returncode!=0 and 'FileNotFoundError' not in msg and any(s+':' in msg for s in ('ArithmeticError','AssertionError','RuntimeError'));assert H(path.read_bytes())==f
  first_code=z.returncode;extra=None
  if n in (2552,2554,2555,2556,2558):
   tests={
    2552:("a['det']((1,0),(0,1))==1","positive orientation of the ordered coordinate basis"),
    2554:("np.allclose(a['W'](0,0),np.eye(a['N']),atol=1e-14,rtol=0)","W(0,0) is the identity operator"),
    2555:("a['powlow'](a['Q'](0),11)==1","the lower exponential polynomial has constant term one"),
    2556:("abs(float(sum(a['measure'](3,True)[1]))-3)<1e-12","total returned positive physical spectral mass on the three-state frame is three"),
    2558:("abs(a['apert'](3)[1][0]-sum(np.exp(-1.5*np.pi*j*j) for j in range(-3,4))**2)<1e-12","zero frequency aperture equals the independently summed product Gaussian theta weights")}
   expr,label=tests[n];probe="import runpy,sys,io,contextlib,numpy as np\nwith contextlib.redirect_stdout(io.StringIO()): a=runpy.run_path(sys.argv[1])\nif not ("+expr+"): raise ArithmeticError("+repr(label)+")\n"
   check.write_text(s);ref=subprocess.run([sys.executable,'-c',probe,str(check)],cwd=t,capture_output=True,env=env,timeout=320);assert ref.returncode==0,(cid,label,ref.stderr[-500:])
   check.write_text(mut);ref2=subprocess.run([sys.executable,'-c',probe,str(check)],cwd=t,capture_output=True,env=env,timeout=320);assert ref2.returncode!=0 and label.encode() in ref2.stderr and b'FileNotFoundError' not in ref2.stderr,(cid,ref2.stderr[-700:]);extra=dict(reason=label,executable_probe=probe,positive_exit=ref.returncode,corrupted_exit=ref2.returncode,sha256=H(probe.encode()));z=ref2;msg=ref2.stderr.decode().replace(td,'<temporary-replica>');ok=True
  r=dict(claim=cid,source_sha256=f,mutant_sha256=H(mut.encode()),mode='isolated-scientific-implementation-fault',target_function=fun,reason=reason,unchanged_check_expressions=len(cc),unchanged_check_ast_sha256=H(json.dumps(cc).encode()),original_passed=True,original_checks_on_fault_exit=first_code,additional_absolute_check=extra,original_stdout_sha256=positive,exit=z.returncode,status='PASS' if ok else 'NOT_DETECTED',stderr=msg[-1050:]);print(n,r['status'],r['exit'],msg.splitlines()[-1:] or '-',flush=True);return r
with concurrent.futures.ThreadPoolExecutor(4) as ex:rs=list(ex.map(run,A))
out={'scope':'Supplemental genuine formula faults on isolated replicas, preserving all author check expressions and tracked science. Original and failure outputs shown; numerics are not proofs.', 'runs':rs}
p=Path(sys.argv[2]);p.write_text(json.dumps(out,indent=2)+'\n');sys.exit(not all(x['status']=='PASS' for x in rs))
