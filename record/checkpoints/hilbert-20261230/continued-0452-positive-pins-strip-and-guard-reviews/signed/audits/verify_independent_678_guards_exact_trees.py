#!/usr/bin/env python3
"""Verify exact commit blobs, not the mutable worktree."""
import ast,sys,os,pathlib,subprocess as sp,hashlib,json
if not __debug__:raise SystemExit("refuses optimization")
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--repository',type=pathlib.Path,default=pathlib.Path.cwd())
ap.add_argument('--commit',default='HEAD',help='exact checked repair revision in this clone (default HEAD)')
ap.add_argument('--parent',default=None,help='expected exact parent revision (defaults to --commit^1)')
args=ap.parse_args();repo=args.repository
pins={'verify_independent_grand_calendar_det.py': 'f3f02fead6f6cb5a90a822ea4e70a42fdf2be1f8d983e032910a23780555868b', 'verify_independent_balanced_square_root.py': '1111128b1d27c40fbd0fa57f70d93659825146ca4041ac6c28b760ccddea26b8', 'independent_grand_calendar_finite.json': '70f82d6e3b9360855ada0107b806f9f7229f179bcf7e2b7fbc763e42338a70b8', 'independent_square_root_finite.json': 'f7640994f27ba61ec2a047bfc39ea3d409947141ad8fb006fff39cbaadbeb39e', 'independent_balanced_square_root_cyclic_sewing.md': 'd01538712f8108b30a1df4e36a97acd68d5709531070bd14eeda5fa3a0e2cabd', 'independent_grand_cyclic_sewing_determinant_genus_expansion.md': 'ece42be0b2554598b5ea80fc5dcac762e1d5d351d97fc67771e0387efbead1cd', 'native_grand_cyclic_sewing_determinant_genus_expansion.tex': 'a387a4ed3a1bcbca18f5fbc006c070d3112d90d63deeb549d41bc400bf4ef063', 'native_balanced_square_root_cyclic_sewing.tex': '32824a84eb778682b9a32e3b66660482d2b5321720f4b7eca9997f8835405e2f'}
ev='evidence/research/hilbert_grand_balanced_2346_2347_20261230/'
def git(*args):return sp.check_output(['git',*args],cwd=repo)
c=git('rev-parse','--verify','--end-of-options',args.commit+'^{commit}').decode().strip()
base=git('rev-parse','--verify','--end-of-options',(args.parent or c+'^1')+'^{commit}').decode().strip()
assert git('show','-s','--format=%T',base).decode().strip()=='088ccb274ada1e161b437ec688464e23a0c36210'
def blob(cc,f):return git('show',cc+':'+f)
def sha(b):return hashlib.sha256(b).hexdigest()
assert git('show','-s','--format=%T %P',c).decode().strip()=='7325a4f06fc5ba41e6f24fea2be44e6b19308a40 '+base
policy=blob(c,'computations/maintenance/assertion_policy.py');g=None
for nd in ast.parse(policy).body:
    if isinstance(nd,ast.Assign) and any(isinstance(i,ast.Name) and i.id=='GUARD' for i in nd.targets):
        msg=next(ast.literal_eval(q.value) for q in ast.parse(policy).body if isinstance(q,ast.Assign) and isinstance(q.targets[0],ast.Name) and q.targets[0].id=='MESSAGE')
        parts=nd.value.values;assert isinstance(nd.value,ast.JoinedStr) and len(parts)==3 and isinstance(parts[1],ast.FormattedValue) and parts[1].value.id=='MESSAGE' and parts[1].conversion==ord('r')
        g=ast.literal_eval(parts[0])+repr(msg)+ast.literal_eval(parts[2])
assert isinstance(g,str)
r={}
for f,expected in [('verify_independent_grand_calendar_det.py','independent_grand_calendar_finite.json'),('verify_independent_balanced_square_root.py','independent_square_root_finite.json')]:
    path='computations/verification/'+f
    original=blob(c,ev+'original_verifiers/'+f); maintained=blob(c,path); assert original==blob(base,path) and sha(original)==pins[f]
    aa=ast.parse(original).body;bb=ast.parse(maintained).body
    assert len(aa)==len(bb) and isinstance(aa[1],ast.If) and isinstance(bb[1],ast.If)
    a=original.splitlines(True);b=maintained.splitlines(True)
    assert a[:aa[1].lineno-1]==b[:bb[1].lineno-1] and a[aa[1].end_lineno:]==b[bb[1].end_lineno:] and ''.join(x.decode() for x in b[bb[1].lineno-1:bb[1].end_lineno]).strip()==g.strip()
    normal=[]
    for src in (original,maintained):
        h=sp.run([sys.executable,'-'],input=src,capture_output=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'});assert h.returncode==0
        assert sha(h.stdout)==pins[expected];normal.append(sha(h.stdout))
    assert normal[0]==normal[1] and blob(c,ev+'audits/'+expected)==blob(base,ev+'audits/'+expected)
    for flags,extra in ((['-O'],{}),(['-OO'],{}),([] ,{'PYTHONOPTIMIZE':'1'}),([] ,{'PYTHONOPTIMIZE':'2'})):
        for mode in ('__main__','not_main'):
            code='exec(compile('+repr(maintained)+', "frozen-verified-blob.py", "exec"), {"__name__":'+repr(mode)+'})'
            h=sp.run([sys.executable,*flags,'-c',code],capture_output=True,env={**os.environ,**extra})
            assert h.returncode!=0 and h.stdout==b'' and b'RuntimeError: Verification requires assertions;' in h.stderr
    r[f]=dict(original=sha(original),maintained=sha(maintained),math_suffix=sha(b''.join(a[aa[1].end_lineno:])),stdout=normal[0],optimized_guard_refusals=8)
for nm in ['independent_balanced_square_root_cyclic_sewing.md','independent_grand_cyclic_sewing_determinant_genus_expansion.md']:
    assert blob(c,ev+'audits/'+nm)==blob(base,ev+'audits/'+nm) and sha(blob(c,ev+'audits/'+nm))==pins[nm]
d=git('diff','--name-only',base,c).decode().splitlines();assert not any(f.startswith(('formalization/','mathematics/','manuscript/')) or f.endswith(('.lean','.tex','.pdf')) for f in d)
for f in git('ls-tree','-r','--name-only',c,ev+'author_tex').decode().splitlines():
    assert blob(c,f)==blob(base,f) and sha(blob(c,f))==pins[f.split('/')[-1]]
print(json.dumps(dict(commit=c,parent=base,status='PASS',bindings=r,scope='Two exact guard corrections, all math suffixes and normal output unchanged, 16 independent optimized refusals; no hosted authorization.'),indent=2,sort_keys=True))
