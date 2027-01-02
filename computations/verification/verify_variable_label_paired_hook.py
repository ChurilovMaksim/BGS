#!/usr/bin/env python3
"""Independent exact controls: permutation enumeration, unnormalized wedge creation,
Schur-complement determinant formula, sign masks, unequal durations. No assert."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, combinations
from functools import lru_cache
from collections import defaultdict
from math import comb, factorial
from fractions import Fraction as F
import json, random
import sympy as sp

def require(c, label):
    if not c: raise RuntimeError(label)
def compose(a,b): return tuple(a[b[i]] for i in range(len(a)))
def cycles(p):
    seen=set(); out=[]
    for i in range(len(p)):
        if i not in seen:
            c=[]; j=i
            while j not in seen:
                seen.add(j); c.append(j); j=p[j]
            out.append(tuple(c))
    return out
def mul(xs):
    a=1
    for x in xs: a*=x
    return a
def dval(c,x):
    return mul(1-mul(x[i] for i in v) for v in c)
def union_masks(c):
    out=[(0,1)]
    for v in c:
        m=sum(1<<j for j in v)
        out += [(p|m,-s) for p,s in out]
    return out
def hooks(c,k):
    a=[1]+[0]*k
    for v in c:
        q=len(v); b=(-1)**(q+1)
        for t in range(k,q-1,-1): a[t]+=b*a[t-q]
    h=[a[0]]
    for t in range(1,k): h.append(a[t]-h[-1])
    require(a[k]==h[-1],"hook top")
    return h
def wedge(M,t):
    n=M.rows; C=list(combinations(range(n),t))
    if t==0: return sp.ones(1)
    return sp.Matrix([[M.extract(a,b).det() for b in C] for a in C])
def creation(n,t):
    C=list(combinations(range(n),t)); B=list(combinations(range(n),t+1))
    loc={a:i for i,a in enumerate(B)}
    U=sp.zeros(len(B),len(C))
    for j,a in enumerate(C):
        for v in range(n):
            if v not in a:
                b=tuple(sorted(a+(v,)))
                U[loc[b],j]=(-1)**sum(w<v for w in a)
    return U,C,B
def mats(x,P,t,px,U,C,B):
    D1=sp.diag(*[mul(x[i] for i in a) for a in C])
    D2=sp.diag(*[mul(x[i] for i in a) for a in B])
    return px*D1*px-px*U.T*D2*U*px/len(x)
def blocks(x,P):
    n=len(x); D=sp.diag(*x); e=sp.ones(n,1)
    A=P*D*P; c=sum(x)/n; b=P*D*e
    S=A-b*b.T/(n*c)
    return A,c,S
def detgen(z,A,c,S,B,d,T):
    I=sp.eye(A.rows)
    return (I+z*A*B).det()-d*(I+z*A*T).det()-c*(I+z*S*B).det()+c*d*(I+z*S*T).det()

rng=random.Random(1372027)
counts=defaultdict(int); wrong=0; max_coeff_ratio=F(0)
for k in range(2,6):
    ps=list(permutations(range(k))); cs={p:cycles(p) for p in ps}
    h={p:hooks(cs[p],k) for p in ps}
    unions={p:union_masks(cs[p]) for p in ps}
    # Exact transposition exclusion, including all boundary-size masks.
    for pi in ps:
        co=defaultdict(int)
        for sig in ps:
            tau=compose(sig,pi)
            for A,sa in unions[sig]:
                for B,sb in unions[tau]:
                    co[A,B]+=sa*sb
        for (A,B),v in co.items():
            if (A&~B).bit_count()>1 or (B&~A).bit_count()>1:
                require(v==0,"fermionic exclusion"); counts["excluded coefficients"]+=1
            elif v: counts["surviving coefficients"]+=1
    P=sp.eye(k)-sp.ones(k)/k
    ext=[]
    for t in range(k):
        U,C,B=creation(k,t); pt=wedge(P,t)
        require(pt*pt==pt and sp.trace(pt)==comb(k-1,t),"projection")
        ext.append((t,pt,U,C,B))
    # Nonidentical duration derivatives and coefficient absolute trace bounds.
    for _ in range(4):
        ds=[rng.randint(1,11) for _ in range(k)]
        for t,pt,U,C,B in ext:
            a=sp.diag(*[sum(ds[i] for i in q) for q in C])
            b=sp.diag(*[sum(ds[i] for i in q) for q in B])
            require(pt*a*pt-pt*U.T*b*U*pt/k == -sp.Rational(sum(ds),k)*pt,"unequal derivative")
            counts["duration derivatives"]+=1
            co={}
            for size,subs,sign in [(t,C,1),(t+1,B,-1)]:
                for j,q in enumerate(subs):
                    power=sum(ds[i] for i in q)
                    if power not in co: co[power]=sp.zeros(pt.rows)
                    if sign==1: v=pt[:,j]; co[power]+=v*v.T
                    else: v=pt*U.T[:,j]; co[power]-=v*v.T/k
            total=sum(abs(sp.trace(a*b)) for a in co.values() for b in co.values())
            require(total<=4*comb(k-1,t),"coefficient l1")
            counts["coefficient l1"]+=1
            max_coeff_ratio=max(max_coeff_ratio,F(total,4*comb(k-1,t)))
    # Full exact convolution with signed and nonconstant weights.
    for case in range(4):
        xs=[sp.Rational(rng.randint(1,7),8) for _ in range(k)]
        ys=[sp.Rational(rng.randint(1,7),9) for _ in range(k)]
        Z=[0]+[sp.Rational(rng.randint(-5,5),3) for _ in range(k)]
        if case%2==0: Z[1]=0
        if case==3: xs=[sp.Rational(2,5)]*k; ys=[sp.Rational(3,7)]*k
        dx={p:F(dval(cs[p],xs)) for p in ps}
        dy={p:F(dval(cs[p],ys)) for p in ps}
        zw={p:F(mul(Z[len(c)] for c in cs[p])) for p in ps}
        direct=sum(zw[pi]*sum(dx[sig]*dy[compose(sig,pi)] for sig in ps) for pi in ps)/factorial(k)
        char=[sum(zw[p]*h[p][t] for p in ps)/factorial(k) for t in range(k)]
        A,c,S=blocks(xs,P); B,d,T=blocks(ys,P)
        factors=[]
        for t,pt,U,C,BB in ext:
            M=mats(xs,P,t,pt,U,C,BB); L=mats(ys,P,t,pt,U,C,BB)
            require(M==wedge(A,t)-c*wedge(S,t),"Schur complement x")
            require(L==wedge(B,t)-d*wedge(T,t),"Schur complement y")
            counts["Schur complement factors"]+=2
            factors.append(F(sp.trace(M*L)))
        exact=factorial(k)*sum(char[t]*factors[t]/comb(k-1,t)**2 for t in range(k))
        require(direct==exact,"variable label convolution")
        counts["pair convolutions"]+=1
        bad=factorial(k)*sum((-1)**t*char[t]*factors[t]/comb(k-1,t)**2 for t in range(k))
        wrong+=bad!=direct
        for z in [sp.Rational(1,3),sp.Rational(-2,5)]:
            require(detgen(z,A,c,S,B,d,T)==sum(z**t*sp.Rational(v.numerator,v.denominator) for t,v in enumerate(factors)),"trace determinant")
            counts["trace determinant"]+=1
require(wrong>=9,"adverse sign must distinguish")
print(json.dumps({"status":"PASS","counts":dict(counts),"adverse_wrong_hook_sign":wrong,"max_coefficient_l1_ratio":str(max_coeff_ratio)},sort_keys=True))
