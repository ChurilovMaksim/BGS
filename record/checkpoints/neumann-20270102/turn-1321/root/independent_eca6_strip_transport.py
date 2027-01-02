#!/usr/bin/env python3
"""Independent finite falsification for exact eca6ce76. Not the asymptotic trace-null proof."""
import json, math
from collections import defaultdict
import numpy as np
counts=defaultdict(int)
def ck(c,k):
    if not c:raise RuntimeError(k)
    counts[k]+=1
p=41
def val(x):
    if x==0:return 10000
    a=0
    while x%p==0:x//=p;a+=1
    return a
# Direct square-root counts for ALL residues, valuation ceiling, singular constants.
for n in (1,2,3):
    N=p**n; squares=np.bincount((np.arange(N,dtype=np.int64)**2%N),minlength=N)
    for r,s in enumerate(squares):ck(s<=2*p**(min(val(r),n)/2),'all_square_root_valuation_bound')
    for C in (1,-2,41,41**2,-2*41**2):
        for j in range(1,n+1):
            q=p**j; roots=[x for x in range(q) if (2*x*x+C)%q==0]
            # Independently identify exact root residues per Hensel valuation.
            if j>val(C):
                d=val(C); ck(len(roots)<= (0 if d%2 else 2*p**(d//2)),'bounded_root_class_after_singularity')
            for L in (1,min(11,q),max(1,q//3)):
                for start in (0,q//2,q-3):
                    local=sum((start+i)%q in roots for i in range(L));ck(local<=len(roots)*(L//q+1),'interval_root_count')
# Actual primitive and nonprimitive L orbit over several levels, arbitrary fixed k.
for n in (1,2,3):
    N=p**n
    for u in [(1,0),(0,1),(3,-1),(41,82),(82,41)]:
        s=min(val(u[0]),val(u[1])); period=1 if n<=s else 5*p**(n-s-1)
        seen=set();v=tuple(x%N for x in u); initial=v
        for m in range(period):
            ck(v not in seen,'full_actual_vector_period');seen.add(v)
            x,y=v
            for A,B in [(1,0),(0,1),(1,1),(3,-5),(41,41),(2,3)]:
                t=A*x+B*y;z=B*x+2*A*y;delta=B*B-2*A*A
                ck((z*z-2*t*t-delta*(u[0]*u[0]-2*u[1]*u[1]))%N==0,'actual_strip_conic_identity')
            v=((3*x-4*y)%N,(-2*x+3*y)%N)
        ck(v==initial,'period_refolds')
# Uniform HS inequality with DIFFERENT transported masks; show replacing P' with P fails.
rng=np.random.default_rng(4137)
def U(n):
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(x);return q@np.diag(np.diag(r)/np.maximum(abs(np.diag(r)),1e-300))
def tr(x):return np.trace(x)/len(x)
wrong=0; residual=-1
for n in (3,4,8,11):
    for k in range(2,n+1):
        for rep in range(50):
            B,D=U(n),U(n);W=B@D@B.conj().T
            ps=[];qs=[]
            for idx in np.array_split(np.arange(n),k):
                P0=np.diag(np.isin(np.arange(n),idx)).astype(complex);P=B@P0@B.conj().T;Pp=W@P@W.conj().T
                ps.append(P);qs.append(Pp)
            val0=abs(tr(W.conj().T@D)); bound=sum(math.sqrt(max(0,(tr(P)*tr(Q@D@P@D.conj().T)).real)) for P,Q in zip(ps,qs));
            residual=max(residual,val0-bound);ck(val0<=bound+1e-10,'two_transported_partition_bound')
            # Omit the true output projection: this is not in general a rigorous majorizer.
            # Strong direct counter below constructed with W=D unitary swapping two boxes.
            if abs(tr(ps[0]@D@ps[0]@D.conj().T)-tr(qs[0]@D@ps[0]@D.conj().T))>1e-5:wrong+=1
D=np.array([[0,1],[1,0]],complex);B=np.eye(2); W=D; P=[np.diag([1,0]),np.diag([0,1])];
ck(abs(tr(W.conj().T@D))==1 and sum(math.sqrt(max(0,(tr(i)*tr(i@D@i@D.conj().T)).real)) for i in P)==0,'incorrect_same_projector_counterexample')
ck(wrong>100,'transported_projection_difference')
print(json.dumps({'status':'PASS','checks':dict(counts),'total':sum(counts.values()),'largest_HS_bound_residual':residual,'transport_diff_witnesses':wrong},sort_keys=True,indent=2))
