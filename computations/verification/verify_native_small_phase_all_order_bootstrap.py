#!/usr/bin/env python3
"""Exact finite mixed-sign Schur--Weyl, singlet support, small-phase and induction-tail controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools,math,json
import numpy as np
from fractions import Fraction as Q
from collections import Counter
import sympy as sp
ct=Counter()
def length(p):
    seen=set();cycles=0
    for i in range(len(p)):
        if i not in seen:
            cycles+=1;x=i
            while x not in seen:seen.add(x);x=p[x]
    return len(p)-cycles
def inverse(p):return tuple(p.index(i) for i in range(len(p)))
def comp(p,q):return tuple(p[j] for j in q)
def mat(p,N):
    k=len(p);D=N**k
    M=np.zeros((D,D),dtype=np.int64)
    for col,t in enumerate(itertools.product(range(N),repeat=k)):
        s=[0]*k
        for j in range(k):s[p[j]]=t[j]
        loc=0
        for x in s:loc=N*loc+x
        M[loc,col]=1
    return M
def pt(M,N,k,sg):
    axes=list(range(2*k))
    for j in range(k):
        if sg[j]<0:axes[j],axes[k+j]=axes[k+j],axes[j]
    return M.reshape((N,)*(2*k)).transpose(axes).reshape((N**k,N**k))
def pair(N,k,i,j):
    D=N**k;M=np.zeros((D,D),dtype=np.int64)
    for c,t in enumerate(itertools.product(range(N),repeat=k)):
        if t[i]!=t[j]:continue
        for a in range(N):
            s=list(t);s[i]=s[j]=a;r=0
            for b in s:r=N*r+b
            M[r,c]=1
    return M
for k,N in ((2,5),(3,3),(4,2),(4,3)):
    pairs={(i,j):pair(N,k,i,j) for i in range(k) for j in range(k) if i!=j}
    for p in itertools.permutations(range(k)):
      P=mat(p,N)
      for sg in itertools.product((1,-1),repeat=k):
        crossings=[j for j in range(k) if sg[j]>0>sg[p[j]]];ell=len(crossings)
        assert ell<=length(p)
        M=pt(P,N,k,sg);G=M.T@M
        assert np.array_equal(G@G,N**(2*ell)*G) and int(np.trace(G))==N**k
        ct['exact_partial_transpose_singular_laws']+=1
        for j in crossings:
            assert np.array_equal(M@pairs[j,p[j]],N*M)
            ct['opposite_input_singlet_support_relations']+=1
# Exact normalized Weingarten Gram bound test (inverse entries include signs).
for k in (2,3,4):
    perms=list(itertools.permutations(range(k)));permd=[inverse(p) for p in perms]
    ds=[[length(comp(i,p)) for p in perms] for i in permd]
    for N in (k+1,2*k+3,17):
        G=sp.Matrix([[sp.Rational(1,N**u) for u in row] for row in ds]);Gi=G.inv()
        assert Gi*G==sp.eye(len(perms))
        for i,j in itertools.product(range(len(perms)),repeat=2):
            assert abs(Gi[i,j])*N**ds[i][j]<=5**k
            ct['exact_inverse_Gram_decay_controls']+=1
        assert abs(Gi[0,0]-1)*N**2<=5**k
# For a normalized exact opposite singlet and a traceless balanced-sign
# test A⊗A^T, the twirled expectation can survive; dropping the singlet
# branch would make the macro-product statement genuinely false.
for N in (3,5,7,9,23):
    vals=[1,-1]+[0]*(N-2)
    assert Q(sum(x*x for x in vals),N)-Q(sum(vals),N)**2==Q(2,N)>0
    # A uniformly nonvanishing family rather than a 2/N artifact.
    vals=[1,-1]*((N-1)//2)+[0]
    assert Q(sum(x*x for x in vals),N)-Q(sum(vals),N)**2>=Q(2,3)
    ct['singlet_countercontrols']+=1
tau=Q(1,10**80);delta=40000*tau
assert (160000*tau)**3<Q(1,100000)*tau*tau
for r in range(3,105):
    for n in range(r,2*r+1):
        # Scaled polynomial inequality using delta<=1 and integer subsets.
        assert sum(math.comb(n,u) for u in range(r,n+1))<=4**r
        if r<=13:assert sum(math.comb(n,u)*delta**u for u in range(r,n+1))<Q(1,100000)*tau*tau
        ct['unwrapped_free_induction_tail_checks']+=1
# Example of true (r-1)-wise independence with NONindependent r-th relation:
# final sign is the product of the preceding signs. The centered expansion
# may only discard degrees strictly below r.
for n in range(3,10):
    rows=[(*x,math.prod(x)) for x in itertools.product((-1,1),repeat=n-1)]
    for j in range(1,n+1):
        for I in itertools.combinations(range(n),j):
            assert sum(math.prod(row[i] for i in I) for row in rows)==(len(rows) if j==n else 0)
            ct['partial_independence_witnesses']+=1
print(json.dumps({"status":"PASS",**ct},sort_keys=True))
