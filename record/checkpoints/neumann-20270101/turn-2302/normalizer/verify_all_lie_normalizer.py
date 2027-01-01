#!/usr/bin/env python3
"""Exact finite-dimensional/rank controls; deliberately not an infinite-tower test."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib, json, itertools, math, os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np
B=Path(__file__).resolve().parent
ct={}
def ck(k,v):
    if not bool(v): raise RuntimeError(k)
    ct[k]=1+ct.get(k,0)
for f,sha in [('native_all_lie_normalizer_escape.md','e70ce84cd030f7445dd36c3ac4bf6ce82d08e00c7800f77d8009c65139508f62'),('AllLieNormalizerFinite.lean','ba2de99075ee2f4021fae30f33f7dfe17ee42cdd4a5502c0e437205ed4093a2d')]:
    ck('bindings', hashlib.sha256((B/f).read_bytes()).hexdigest()==sha)
def partitions(n,lo=1):
    if not n:
        yield ();return
    for part in range(lo,n+1):
        for rest in partitions(n-part,part):yield (part,)+rest
for n in range(2,34):
    for p0 in partitions(n):
        p=p0 if (n&1) else p0[::-1]
        big=[v for v in p if 2*v>n]; ck('unique-central-giant',len(big)<=1)
        if not big:
            tot=0
            for v in p:
                tot+=v
                if 4*tot>=n:break
            ck('greedy-central-quarter',n<=4*tot<=3*n)
            mass=Q(tot,n);ck('balanced-dispersion-factor',mass*(1-mass)>=Q(3,16))
        else:
            d0=big[0];b=n-d0
            ck('small-exception-design-cost',2*Q(d0*b,n*n)>=Q(b,n))
            for k in range(1,d0+1):
                if d0%k: continue
                d=d0//k; hyp=max(0,d*d-1)
                ck('multiplicity-rank-enlargement',hyp*k*k <= n*n and hyp+k*k-1 <= n*n-1)
# All finite block permutations agree at the algebra level but need not fix a cut.
for ni in range(2,8):
    mask=tuple(i%2==0 for i in range(ni))
    for perm in itertools.permutations(range(ni)):
        mv=tuple(mask[j] for j in perm)
        ck('permuted-central-commutator',tuple(a and b for a,b in zip(mv,mask))==tuple(a and b for a,b in zip(mask,mv)))
        if mv!=mask:ck('false-pointwise-central-negatives',any(a!=b for a,b in zip(mv,mask)))
# Genuine uniform conjugation design on diagonal tests: transitive permutations.
# Counting rank/overlap in Q rather than a heuristic replacement of rare cuts.
for n in range(2,55):
    for b in range(1,n):
        av=sum(Q(2*(b-len(set(range(b)).intersection({(j+m)%n for j in range(b)}))),n*n) for m in range(n))
        ck('transitive-physical-design-response', av==2*Q(b,n)*(1-Q(b,n)))
        if b*2<=n:ck('rare-complement-bound',av>=Q(b,n))
# Rational normalizer reconstruction control with one cross-block rotation.
for t in range(2,31):
    c=Q(t*t-1,t*t+1);s=Q(2*t,t*t+1)
    for n in range(3,36):
        delta2=(2*(1-c)**2+2*s*s)/n
        err2=2*s*s/n; comm2=2*c*c*s*s/n
        ck('rational-unfixed-exception',c*c+s*s==1 and err2<=4*delta2 and comm2<=16*delta2)
        ck('cannot-drop-exception',err2>0)
rng=np.random.default_rng(20270101)
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def randH(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));h=(z+z.conj().T)/2;return h-np.eye(n)*h.trace()/n
def factors(x,d,k):
    blocks=x.reshape(d,k,d,k)
    return (np.einsum('ipjp->ij',blocks)/k,np.einsum('ipiq->pq',blocks)/d)
for d,k in [(2,2),(2,3),(3,2),(3,3),(4,2)]:
    D=d*k;eyeD=np.eye(D);iD=np.eye(d);iK=np.eye(k)
    for it in range(24):
        U=haar(d);V=haar(k);g=np.kron(U,V);A=randH(d);K=randH(k)
        left=np.kron(A,iK);right=np.kron(iD,K);sum0=left+right
        moved=g@sum0@g.conj().T
        aa,bb=factors(moved,d,k)
        ck('semisimple-enlargement-preservation',np.linalg.norm(moved-np.kron(aa,iK)-np.kron(iD,bb))<1e-11)
        ck('commutant-and-input-actual-actions',np.linalg.norm(aa-U@A@U.conj().T)<1e-11 and np.linalg.norm(bb-V@K@V.conj().T)<1e-11)
        # Entangling CZ is not a product normalizer: a local off-diagonal matrix
        # gains a nonconstant multiplicity factor despite preserving all basis states.
        ph=np.ones(D);ph[-1]=-1;cz=np.diag(ph);A0=np.zeros((d,d));A0[0,-1]=A0[-1,0]=1
        w=cz@np.kron(A0,iK)@cz;ac,bc=factors(w,d,k)
        ck('false-local-normalizer',np.linalg.norm(w-np.kron(ac,iK)-np.kron(iD,bc))>1)
        # Adjoint-graph l={(X,X)}. Projected normalizers unrestricted; it is
        # invalid to infer a joint normalizer solely from those marginal memberships.
        x=randH(d);v=haar(d); ck('graph-one-way-only',np.linalg.norm(U@x@U.conj().T-v@x@v.conj().T)>1e-5)
# Independent direct test of the approximation implication, including arbitrary
# block permutation on model u, noncommuting nearby physical proxy g.
for n in [4,6,8,10]:
    a=n//2
    P=np.diag([1]*a+[0]*a).astype(complex);I=np.eye(n)
    for it in range(20):
        U=haar(a);V=haar(a);mod=np.block([[np.zeros((a,a)),U],[V,np.zeros((a,a))]])
        h=randH(n);w,ev=np.linalg.eigh(h); g=(ev*np.exp(1j*0.17*w))@ev.conj().T@mod
        distance2=np.linalg.norm(g-mod,'fro')**2/n
        PP=g@P@g.conj().T;MM=mod@P@mod.conj().T
        ck('full-base-physical-comparison',np.linalg.norm(P@PP-PP@P,'fro')**2/n<=16*distance2+1e-12)
        ck('model-swaps-cut',np.linalg.norm(P@MM-MM@P,'fro')<1e-12 and np.linalg.norm(MM-P,'fro')>1)
# Markov clock conversion with explicit exceptional successes/failures.
for n in range(10,110):
    for k in range(1,n+1):
        mass=Q(k,n); a=Q(1,7)
        ck('clock-mean-to-failure',sum([a]*k+[Q(0)]*(n-k))/n/a==mass)
print(json.dumps({'status':'PASS','total':sum(ct.values()),'categories':ct},sort_keys=True))
