if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import itertools as it
from math import prod
from collections import Counter
import numpy as np

# Actual Pell order via modular square root lifting and exact binomial depth.
p=41; s=17
for n in range(1,7):
    N=p**n
    if n>1:
        s=next(s+k*(N//p) for k in range(p) if (s+k*(N//p))**2%N==2)
    mu=(3+2*s)%N
    assert pow(mu,5*p**(n-1),N)==1
    assert pow(mu,p**(n-1),N)!=1
    if n>1: assert pow(mu,5*p**(n-2),N)!=1
print('PASS exact Pell tower order, both roots (inversion), n=1..6')

# Exhaustive small ring Vandermonde coefficient clustering implication.
p=3; n=3; N=p**n; t=1; s=1; D=2
cases=0
for a in it.product(range(N),repeat=D+1):
    if all(x%(p**(n-s))==0 for x in a): continue
    roots={x%(p**t) for x in range(N) if sum(a[i]*x**i for i in range(D+1))%N==0}
    assert len(roots)<=D
    cases+=1
print('PASS modular template Vandermonde root-residue bound:',cases)

# Exact subset marginal update and flush for small arbitrary integer physical matrices.
rng=np.random.default_rng(2004)
N=2; H=2
for R in range(1,4):
    full=tuple(range(R))
    subsets=[tuple(i for i in full if mask>>i&1) for mask in range(2**R)]
    idx=[(S,a,u) for S in subsets for a in it.product(range(N),repeat=len(S)) for u in range(H)]
    fidx=[(a,u) for a in it.product(range(N),repeat=R) for u in range(H)]
    di={x:i for i,x in enumerate(idx)}; fi={x:i for i,x in enumerate(fidx)}
    Dm=np.zeros((len(idx),len(fidx)),dtype=np.int64)
    for j,(a,u) in enumerate(fidx):
        for S in subsets: Dm[di[S,tuple(a[i] for i in S),u],j]=1
    last=[di[full,a,u] for a,u in fidx]
    Ac=[]; Mc=[]
    for step in range(R):
        Q=rng.integers(-2,3,(H,H),dtype=np.int64)
        # Every old coordinate selected with a random affine translation; t=2 marking.
        offsets=list(rng.integers(0,N,R)); A=np.zeros((len(idx),len(idx)),dtype=np.int64); M=np.zeros((len(fidx),len(fidx)),dtype=np.int64)
        for a,u in fidx:
            for c in range(H):
                marks=prod(2 if c==(a[i]+offsets[i])%N else 1 for i in full)
                M[fi[a[1:]+(u,),c],fi[a,u]]=Q[c,u]*marks
        # Monomial expansion in old marks: each selected indicator has coefficient 1 (t-1).
        for S,ao,c in idx:
            B={i+1:ao[j] for j,i in enumerate(S) if i<R-1}
            for K in subsets:
                T=tuple(sorted(set(B)|set(K))); vals=dict(B)
                ok=True
                for i in K:
                    val=(c-offsets[i])%N
                    if i in vals and vals[i]!=val: ok=False
                    vals[i]=val
                if not ok: continue
                for u in range(H):
                    if R-1 in S and ao[S.index(R-1)]!=u: continue
                    A[di[S,ao,c],di[T,tuple(vals[i] for i in T),u]]+=Q[c,u]
        assert np.array_equal(A@Dm,Dm@M)
        Ac.append(A);Mc.append(M)
    AA=np.eye(len(idx),dtype=np.int64)
    for A in Ac: AA=A@AA
    # after R shifts all output marginals are true marginals
    assert np.array_equal(AA,Dm@AA[last,:])
    print('PASS exact augmented subset marginal and full flush R=',R, 'dimension=',len(idx))
