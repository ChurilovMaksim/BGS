#!/usr/bin/env python3
"""Independent exact Bell-diagram, Gram and Laguerre arithmetic replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
import numpy as np
import sympy as sp

def ck(p,msg):
    if not p: raise AssertionError(msg)

def matchings(r,d):
    b=r-d
    return [tuple(zip(L,R)) for L in combinations(range(r),b)
            for Rset in combinations(range(r),b) for R in permutations(Rset)]

def free(r,P):
    ls={u for u,v in P};rs={v for u,v in P}
    return tuple(i for i in range(r) if i not in ls)+tuple(r+j for j in range(r) if j not in rs)

# Independent equality-component classifier: DSU, not alternating path traversal.
def diag(r,P,Q):
    par=list(range(2*r))
    def find(a):
        while par[a]!=a:
            par[a]=par[par[a]]
            a=par[a]
        return a
    def union(a,b):
        par[find(b)]=find(a)
    for a,b in P+Q:union(a,r+b)
    inp=free(r,Q);out=free(r,P)
    I={v:i for i,v in enumerate(inp)}
    O={v:i for i,v in enumerate(out)}
    groups={}
    for v in range(2*r):
        z=find(v)
        groups.setdefault(z,[[],[]])
        if v in I:groups[z][0].append(I[v])
        if v in O:groups[z][1].append(O[v])
    kill=False;C=0;perm=[None]*len(out)
    for ins,outs in groups.values():
        if not ins and not outs:C+=1
        elif len(ins)==len(outs)==1:
            perm[outs[0]]=ins[0]
            ck((inp[ins[0]]<r)==(out[outs[0]]<r),"side transport")
        elif len(ins)==2 and not outs:
            ck((inp[ins[0]]<r)!=(inp[ins[1]]<r),"opposite input sides")
            kill=True
        elif len(outs)==2 and not ins:
            ck((out[outs[0]]<r)!=(out[outs[1]]<r),"opposite output sides")
            kill=True
        else: raise AssertionError(("component free endpoints",ins,outs))
    if not kill:
        ck(len(inp)==len(out) and sorted(perm)==list(range(len(inp))),"complete free permutation")
    return kill,C,tuple(perm)

def tuples(N,d):return list(product(range(N), repeat=2*d))

def basis(N,d):
    if d==0:return np.ones((1,1), dtype=np.int64)
    t=tuples(N,d);small=tuples(N,d-1);idx={v:i for i,v in enumerate(small)}
    rows=[]
    for a,b in product(range(d),repeat=2):
        f=[j for j in range(2*d) if j!=a and j!=d+b]
        R=np.zeros((len(small),len(t)),dtype=np.int64)
        for k,v in enumerate(t):
            if v[a]==v[d+b]:R[idx[tuple(v[j] for j in f)],k]=1
        rows.extend(R.tolist())
    ns=sp.Matrix(rows).nullspace()
    cols=[]
    for v in ns:
        z=lcm(*(int(x.q) for x in v))
        cols.append([int(x*z) for x in v])
    B=np.array(cols,dtype=np.int64).T if cols else np.zeros((len(t),0),dtype=np.int64)
    ck(np.array_equal(np.array(rows,dtype=np.int64)@B,
                      np.zeros((len(rows),B.shape[1]),dtype=np.int64)),"harmonic basis exact")
    # Keep integer products far below int64 overflow.
    ck(np.max(np.abs(B),initial=0)<1000,"small basis coefficients")
    return B

# Explicit unnormalized Bell insertion on each possible computational outer basis row.
def inserted(N,r,P,B):
    d=r-len(P);out=np.zeros((N**(2*r),B.shape[1]),dtype=np.int64)
    f=free(r,P);idx={v:i for i,v in enumerate(tuples(N,d))}
    for j,w in enumerate(tuples(N,r)):
        if all(w[a]==w[r+b] for a,b in P):
            out[j]=B[idx[tuple(w[i] for i in f)]]
    return out

nmat=0;kill_count=0;cross_count=0;transport=0
for N,r in ((2,1),(2,2),(2,3),(2,4),(3,2),(4,2)):
    Bs=[basis(N,d) for d in range(r+1)]
    Ps=[(d,P) for d in range(r+1) for P in matchings(r,d)]
    Ms=[inserted(N,r,P,Bs[d]) for d,P in Ps]
    # independent row rank of all insertions (surjectivity), over Q
    total=np.concatenate(Ms,axis=1)
    rank=sp.Matrix(total.tolist()).rank()
    ck(rank==N**(2*r),"explicit matching row surjectivity")
    for x,(d,P) in enumerate(Ps):
        Bd=Bs[d]
        for y,(e,Q) in enumerate(Ps):
            kill,C,perm=diag(r,P,Q)
            actual=Ms[x].T@Ms[y]
            if kill or d!=e:
                ck(not actual.any(),("killing diagram",N,r,P,Q))
                kill_count+=int(kill);cross_count+=int(d!=e)
            else:
                tt=tuples(N,d);idx={v:i for i,v in enumerate(tt)}
                # Transport mapping from free input indices to free output indices.
                R=np.zeros((N**(2*d),N**(2*d)),dtype=np.int64)
                for k,v in enumerate(tt):R[idx[tuple(v[j] for j in perm)],k]=1
                expected=N**C*(Bd.T@R@Bd)
                ck(np.array_equal(actual,expected),("transport diagram",N,r,P,Q,C,perm))
                transport+=1
            nmat+=1
    # In a genuinely stable explicit example N=4,r=2, verify row isomorphism
    # and character identity on a diagonal unitary with roots ±1,±i.
    if N>=2*r:
        ck(sum(len(matchings(r,d))*Bs[d].shape[1] for d in range(r+1))==N**(2*r),
           "stable character dimensions")
        # Character on H_d via exact coordinate projection, unnormalized rational basis.
        phases=[sp.I**j for j in range(N)]
        Z=sp.simplify(sum(phases)*sum(sp.conjugate(x) for x in phases))
        chars=[]
        for d in range(r+1):
            B=sp.Matrix(Bs[d].tolist())
            D=sp.diag(*[sp.prod(phases[x] for x in v[:d])*
                        sp.prod(sp.conjugate(phases[x]) for x in v[d:]) for v in tuples(N,d)])
            G=B.T*B
            chars.append(sp.simplify(sp.trace(G.inv()*B.T*D*B)) if B.cols else 0)
        ck(sp.simplify(sum(len(matchings(r,d))*chars[d] for d in range(r+1))-Z**r)==0,
           "stable exact group character")

# All matching row counts up to r=7. Symmetry of left/right slot permutations
# makes one representative P per (r,d) enough for the universal count.
nq=0
max_deficit=0
for r in range(1,8):
    for d in range(r+1):
        Ms=matchings(r,d)
        ck(len(Ms)==comb(r,d)**2*factorial(r-d),"matching cardinality")
        P=Ms[0];b=r-d
        cnt=Counter()
        for Q in Ms:
            kill,C,perm=diag(r,P,Q)
            nq+=1
            if kill:continue
            ell=b-C
            j=len(set(P)-set(Q))
            ck((ell==0)==(P==Q),"deficit zero only identity")
            ck(j<=2*ell,"changed pair count")
            if ell:
                max_deficit=max(max_deficit,ell);cnt[ell]+=1
        for ell,m in cnt.items():
            ck(m<=(4*r**6)**ell,"off-diagonal row count")
        N=8*r**6+1
        row=sum(F(m,N**ell) for ell,m in cnt.items())
        t=F(4*r**6,N)
        ck(row<=t/(1-t),"geometric Gram row bound")

# Exact Laguerre arithmetic (ascending coefficient lists).
def lag(k):return [F((-1)**j*comb(k,j),factorial(j)) for j in range(k+1)]
def pa(a,b):
    C=[F(0)]*max(len(a),len(b))
    for j,x in enumerate(a):C[j]+=x
    for j,x in enumerate(b):C[j]+=x
    while len(C)>1 and C[-1]==0:C.pop()
    return C
def sc(a,t):return [t*x for x in a]
def pm(a,b):
    C=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):C[i+j]+=x*y
    return C
def integ(a):return sum(x*factorial(j) for j,x in enumerate(a))
nlag=0
for d in range(31):
    # invert the character formula in factorial-normalized monomials
    a=[F(0)]*(d+1)
    for j in range(d+1):a[j]=F((-1)**(d-j)*comb(d,j),factorial(j))
    ck(a==sc(lag(d),(-1)**d),"exact Laguerre character")
    left=[F(0)]+lag(d)
    right=pa(sc(lag(d+1),-(d+1)),sc(lag(d),2*d+1))
    if d: right=pa(right,sc(lag(d-1),-d))
    ck(left==right,"multiplication recurrence")
    nlag+=2
for i,j in product(range(13),repeat=2):
    ck(integ(pm(lag(i),lag(j)))==int(i==j),"orthonormality")
    nlag+=1
for k in range(1,31):
    a=[F(k+1-j,k+1) for j in range(k+1)]
    S=sum(a)
    u=[F(0)]
    for j in range(k+1):u=pa(u,sc(lag(j),a[j]/S))
    sq=pm(u,u)
    ck(integ(sq)==F(2*(2*k+3),3*(k+1)*(k+2)),"triangular norm")
    ck(integ([F(0)]+sq)==F(2,(k+1)*(k+2)),"weighted triangular norm")
    nlag+=2
# Scale picking and lower constants: exact admissibility across growing r and rational x.
nscale=0
for r in (50,100,200,1000,10000):
    K=(r-1)//2
    for j in range(1,1001):
        x=F(j,1000)
        if x>=F(48,r):
            k=(12*x.denominator+x.numerator-1)//x.numerator
            ck(12<=k<=K and F(12,k+2)<=x and k+1<=14/x,"lower small-ball scale")
            nscale+=1
        if F(1,4*K)<x<=F(1,8):
            k=x.denominator//(4*x.numerator)
            ck(1<=k<=K and x<=F(1,4*k) and F(1,k+1)<4*x,"upper small-ball scale")
            nscale+=1
print(f"PASS {nmat} explicit exact Bell Gram pairs incl {kill_count} killing, {cross_count} cross-degree, {transport} transporting; all row spans")
print(f"PASS {nq} exhaustive representative-row DSU matching diagrams through r=7; max deficit {max_deficit}; geometric row bound")
print(f"PASS {nlag} exact Laguerre character/recurrence/orthogonality/triangular norm checks, {nscale} scale pickers")
