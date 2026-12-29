#!/usr/bin/env python3
"""Read only exact git objects; rerun canonical guards incl protected originals and entry-point mutations."""
import sys
if not __debug__:raise SystemExit("refuses disabled assertions")
import json,subprocess,hashlib,os,ast,tempfile,concurrent.futures
from pathlib import Path
from collections import Counter
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--repository',type=Path,default=Path.cwd());parser.add_argument('--commit',default='HEAD');parser.add_argument('--base',default='f73d9a7c');parser.add_argument('--first',default='aaada4f5');args=parser.parse_args()
R=args.repository.resolve();hd=args.commit;prev=args.base;first=args.first
def g(*s):return subprocess.check_output(['git',*s],cwd=R)
def rd(p,ref=hd):return g('show',ref+':'+str(p))
def sha(b):return hashlib.sha256(b).hexdigest()
def js(p,r=hd):return json.loads(rd(p,r))
assert g('rev-parse',hd+'^{tree}').decode().strip()=='c4cb5eb2e27d9bc68d0e4bc1e42bf25bac74ead1'
assert g('rev-parse',prev+'^{tree}').decode().strip()=='359c19f10bca7ec23b6fdd9a70c84ba6ab2a5791'
assert g('rev-parse',first+'^{tree}').decode().strip()=='7325a4f06fc5ba41e6f24fea2be44e6b19308a40'
g('merge-base','--is-ancestor',first,hd)
E=Path('evidence/research/hilbert_unmeasured_secular_signed_2348_2355_20261230')
D=js(E/'guard_transform.json');P=D['inserted_prologue'].encode();A=js(E/'assertion_guard_checks.json')['files'];M=js(E/'MANIFEST.json');X=js(E/'independent_integration_replay.json')['rows'];Y=js(E/'independent_integration_replay.json',prev)['rows'];S=js(E/'strict-pdf.json');L=js(E/'structural-gates.json')['gates'];C=Counter()
assert len(D['entries'])==8 and len(X)==len(Y)==70 and len(L)==19 and len(S['source_sha256'])==167 and S['status']=='PASS'
assert rd(E/'strict-pdf.json')==rd(E/'strict-pdf.json',prev)
for p,z in S['source_sha256'].items():assert sha(rd(p))==z and rd(p)==rd(p,prev)
for p,h in [(p,z) for a in M['assets'].values() for p,z in a.items()]: assert sha(rd(p))==h;C['manifest_entries']+=1
n=g('diff','--name-only',prev,hd).decode().splitlines();assert not any(k.startswith(('mathematics/','manuscript/','formalization/','claims/')) for k in n)
for x,y in zip(X,Y):
 assert x['source']==y['source'] and x['kind']==y['kind']
 if x['kind'] in ('normal','compiled','axiom_check_on_exact_source_plus_prints'): assert x['stdout']==y['stdout'] and x['exit']==y['exit']==0;C[x['kind']]+=1
 else:assert x['kind']=='guard' and x['exit']!=0 and not x['stdout'];C['full_guard_binding']+=1
for d in L:
 assert d['exit']==0 if 'exit' in d else d['returncode']==0
 C['structural_bindings']+=1
def audit(item):
 p,b=item;rows=0;j=b['offset_bytes'];o=rd(p,prev);t=rd(p)
 assert o==rd(b['original']) and sha(o)==b['original_sha256'] and sha(t)==b['maintained_sha256']
 assert t==o[:j]+P+o[j:] and sha(o[:j])==b['unchanged_prefix_sha256'] and sha(o[j:])==b['unchanged_suffix_sha256']
 assert ast.parse(t).body and len(A[p]['modes'])==13
 y=next(r for r in X if r['source']==Path(p).name and r['kind']=='normal')
 cmd=[sys.executable,'-B'];env=dict(os.environ);env.pop('PYTHONOPTIMIZE',None)
 ans=subprocess.run(cmd+[str(R/p)],cwd=R,capture_output=True,env=env)
 assert ans.returncode==0 and sha(ans.stdout)==A[p]['normal_stdout_sha256']==sha(y['stdout'].encode()) and sha(ans.stderr)==A[p]['normal_stderr_sha256']
 with tempfile.TemporaryDirectory() as h:
  H=Path(h);f=H/'guard_mutant.py';f.write_bytes(t[:j]+P+b'assert False, "independent controlled assertion"\n'+t[j+len(P):])
  for flag,extra in [(['-O'],{}),(['-OO'],{}),([],{'PYTHONOPTIMIZE':'1'}),([],{'PYTHONOPTIMIZE':'2'})]:
   for method in [[str(R/p),'--output',str(H/'bad.json')],['-c','import runpy,sys;runpy.run_path(sys.argv[1],run_name="referee_import")',str(R/p)],[str(f),'--output',str(H/'bad.json')]]:
    z=subprocess.run(cmd+flag+method,cwd=H,capture_output=True,env=env|extra);assert z.returncode!=0 and not z.stdout and b'Verification requires assertions' in z.stderr;assert list(H.iterdir())==[f];rows+=1
  z=subprocess.run(cmd+[str(f)],cwd=H,capture_output=True,env=env);assert z.returncode!=0 and b'independent controlled assertion' in z.stderr;rows+=1
 return rows
with concurrent.futures.ThreadPoolExecutor(4) as pool:C['fresh_optimized_and_mutant_executions']=sum(pool.map(audit,D['entries'].items()))
assert C['fresh_optimized_and_mutant_executions']==104
C.update(dict(fresh_normal=8,exact_guard_insertions=8,strict_pdf_hashes=167,prior_ancestor=1))
print(json.dumps(dict(C),sort_keys=True,indent=2))
