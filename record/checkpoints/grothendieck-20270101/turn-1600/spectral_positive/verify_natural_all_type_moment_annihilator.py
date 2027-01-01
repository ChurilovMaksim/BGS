#!/usr/bin/env python3
import json, mpmath as mp, numpy as np
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
mp.mp.dps=100
cases=[]
for M in range(1,9):
    mat=mp.matrix([[mp.gamma(j+mp.mpf(k+2)/3) for j in range(M)] for k in range(M)])
    b=mp.matrix([-mp.gamma(M+mp.mpf(k+2)/3) for k in range(M)])
    co=list(mp.lu_solve(mat,b))+[mp.mpf(1)]
    roots=np.roots([float(x) for x in co[::-1]])
    assert np.max(np.abs(roots.imag))<1e-7 and np.min(roots.real)>0
    roots=sorted([mp.findroot(lambda x:sum(co[j]*x**j for j in range(M+1)),mp.mpf(float(r.real))) for r in roots])
    assert len(set(float(x) for x in roots))==M
    beta=[1/x for x in roots]
    p=[mp.mpf(1)]
    for t in beta:
        q=[mp.mpf(0)]*(len(p)+1)
        for k,v in enumerate(p):q[k]+=v;q[k+1]-=t*v
        p=q
    residual=max(abs(sum(p[j]*mp.gamma(j+mp.mpf(k+2)/3) for j in range(M+1))) for k in range(M))
    assert residual<mp.mpf('1e-75')
    J=mp.matrix(M)
    for i in range(M):
        q=[mp.mpf(1)]
        for j,t in enumerate(beta):
            if i==j:continue
            z=[mp.mpf(0)]*(len(q)+1)
            for k,v in enumerate(q):z[k]+=v;z[k+1]-=t*v
            q=z
        q=[mp.mpf(0)]+[-x for x in q]
        for k in range(M):J[k,i]=sum(q[j]*mp.gamma(j+mp.mpf(k+2)/3) for j in range(M+1))
    det=mp.det(J);assert det!=0
    cases.append({'M':M,'roots':[float(x) for x in roots],'orthogonality_residual':float(residual),'jacobian_log10_abs_det':float(mp.log10(abs(det)))})

# Exact independent optional-count coefficient expansion: multivariate color cycles,
# count restriction is per number of cycles not total label length.
MAX=12
Z0={3:Q(-2),4:Q(1,3),5:Q(-1,5)}
Z1={3:Q(-3),4:Q(2,7),6:Q(1,4)}
Z2={3:Q(-1),5:Q(2,9)}
def exp_series(z):
    out=[Q(1)]+[Q(0)]*MAX
    for n in range(1,MAX+1):out[n]=sum(l*z.get(l,0)*out[n-l] for l in range(1,n+1))/n
    return out
# At fixed v=0, compare product exp(log H0)*(1+log H1)*(1+log H2)
# with explicit colored cycle multiplicity class sum.
l0={l:v/l for l,v in Z0.items()};l1={l:v/l for l,v in Z1.items()};l2={l:v/l for l,v in Z2.items()}
h0=exp_series(l0);a={0:Q(1),**l1};b={0:Q(1),**l2};checks=0
def partitions(n,lo=3):
    if n==0:yield ()
    for i in range(lo,n+1):
        for p in partitions(n-i,i):yield (i,)+p
import itertools,math
from collections import Counter
for n in range(MAX+1):
    prod=sum(h0[n-i-j]*x*y for i,x in a.items() for j,y in b.items() if i+j<=n)
    color=Q(0)
    for parts in partitions(n):
        denom=math.prod(l**m*math.factorial(m) for l,m in Counter(parts).items())
        for col in itertools.product((0,1,2),repeat=len(parts)):
            if col.count(1)>1 or col.count(2)>1:continue
            z=math.prod((Z0,Z1,Z2)[i].get(l,0) for i,l in zip(col,parts))
            color+=Q(z,denom)
    assert color==prod;checks+=1
out={'status':'PASS','orthogonal_root_jacobian_controls':cases,'exact_optional_count_coefficients':checks,'scope':'fractional moment algebra and exact colored class counter; topological existence and physical masks analytic'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','M_max':8,'largest_residual':max(c['orthogonality_residual'] for c in cases),'exact_optional_count_coefficients':checks}))
