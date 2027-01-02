"""Frozen-source mutation control. Execute only the single inspected, bounded arithmetic checker, in a temporary directory. Never modify originals."""
from pathlib import Path
from hashlib import sha256
import json,subprocess as sp,sys,tempfile,zipfile,os
source='assets/fundamental/peer/verify_literal_bragg_compensation.py';z=zipfile.ZipFile('stable-80.zip');b=z.read(source);true=b'assert worst_identity<2e-13 and max_defect<2e-13';wrong=b'assert worst_identity<0 and max_defect<2e-13';
if b.count(true)!=1 or sha256(b).hexdigest()!='0d7717f48c1de5f6c4a237ca4929cb675ddd414267e30be9ae6d7642ce46d900':raise RuntimeError('source drift')
results={}; outs={};all_src={'original':b,'negative_control':b.replace(true,wrong)}
with tempfile.TemporaryDirectory() as d:
 for s,src in all_src.items():
  pp=Path(d)/'control.py';pp.write_bytes(src)
  for i,opts in [('normal',[]),('optimized',['-OO']),('optimized_predicates_preserved',['-OO','-c',"import pathlib,sys; p=pathlib.Path(sys.argv[1]);sys.argv=sys.argv[1:];exec(compile(p.read_bytes(),str(p),'exec',dont_inherit=True,optimize=0),{'__file__':str(p),'__name__':'__main__'})"])]:
   r=sp.run([sys.executable,*opts,str(pp)],capture_output=True,timeout=40,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'});key=s+'_'+i;results[key]={'source_sha256':sha256(src).hexdigest(),'exit':r.returncode,'stdout_sha256':sha256(r.stdout).hexdigest(),'exception':r.stderr.decode().splitlines()[-1] if r.stderr else None};outs[key]=r.stdout
if any(results[s]['exit']!=0 for s in ['original_normal','original_optimized','negative_control_optimized']):raise RuntimeError('unexpected write/timeout/exception')
if results['negative_control_normal']['exit']==0 or results['negative_control_normal']['exception']!='AssertionError':raise RuntimeError('normal-mode false negative')
if results['original_optimized_predicates_preserved']['exit']!=0 or results['negative_control_optimized_predicates_preserved']['exception']!='AssertionError':raise RuntimeError('predicate-preserving check failed')
if outs['negative_control_optimized']!=outs['original_normal'] or outs['original_normal']!=outs['original_optimized']:raise RuntimeError('unexpected output difference')
print(json.dumps(results,indent=2,sort_keys=True));
