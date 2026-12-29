#!/usr/bin/env python3
"""Exact finite tagged-permutation/word crosscheck, adverse examples and independent bridge moments."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit("REFUSED: assertions disabled")
from collections import Counter,defaultdict
from itertools import permutations, product, combinations
from functools import lru_cache
from fractions import Fraction as F
from math import factorial as fac,prod,log,comb
import json

def comps(L,n):
    if n==1:yield (L,);return
    for i in range(L+1):
        for v in comps(L-i,n-1):yield (i,)+v

def edgekey(x,n,q):
    b=[0]*(q*n*n);m=len(x)
    for t,x0 in enumerate(x):b[(t%q*n+x[(t+1)%m])*n+x0]+=1
    return tuple(b)

def one(p):
    v=0
    for cnt in range(1,len(p)+1):
        v=p[v]
        if v==0:return cnt==len(p)
    raise AssertionError
def mult(A,B):
    return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(A))) for j in range(len(A))) for i in range(len(A)))
def powers(P,m):
    n=len(P);A=tuple(tuple(F(int(i==j)) for j in range(n)) for i in range(n));R=[A]
    for _ in range(m):A=mult(P,A);R.append(A)
    return R
def trace(A):return sum(r[i] for i,r in enumerate(A))
def multinventory(pw,q,L):
    h=[F(1)]
    for j in range(1,L+1):h.append(sum(trace(pw[q*i])*h[j-i] for i in range(1,j+1))/j)
    return h[-1]
def main():
    report=Counter()
    for n,vals,clocks in ((2,((2,1),(1,2)),(3,4,6,8)),(3,((3,1,2),(2,3,1),(1,2,3)),(3,4,6))):
        P=tuple(tuple(F(a,sum(row)) for a in row) for row in vals); pw=powers(P,max(clocks))
        for m in clocks:
          for q in range(1,m+1):
            if m%q:continue
            L=m//q;words=Counter(edgekey(x,n,q) for x in product(range(n),repeat=m))
            masses={}; theta={}; den=totcyc=F(0);Z=trace(pw[m])
            weights=tuple(P[u][v] for a in range(q) for u in range(n) for v in range(n))
            # Directly enumerate local bijections on distinguishable dates, at each d,
            # without a connectivity algorithm from the proof.
            perms=list(permutations(range(L)))
            for counts in product(tuple(comps(L,n)),repeat=q):
                flat=tuple(v for ds in counts for v,c in enumerate(ds) for _ in range(c))
                dprod=prod(fac(d) for ds in counts for d in ds); maps=fac(m)//dprod
                tables=defaultdict(lambda:[0,0])
                for pp in product(perms,repeat=q):
                    aperm=tuple(((a+1)%q)*L+j for a,pi in enumerate(pp) for j in pi)
                    e=[0]*(n*n*q)
                    for i,j in enumerate(aperm):e[((i//L)*n+flat[j])*n+flat[i]]+=1
                    te=tuple(e);T=tables[te];T[0]+=1;T[1]+=one(aperm)
                    report['admissible_labelled_permutations']+=1
                for E,(nall,nsingle) in tables.items():
                    ep=prod(fac(a) for a in E);p=F(nsingle,nall)
                    assert L*p*dprod/ep==words.get(E,0)
                    assert nall*ep==dprod*dprod
                    W=prod(w**x for x,w in zip(E,weights))
                    den+=maps*nall*W;totcyc+=maps*nsingle*W
                    if nsingle:
                        masses[E]=words[E]*W/Z;theta[E]=p
                    else:report['disconnected_zero_cycle_tables']+=1
                    report['exact_table_root_and_factorial_identities']+=1
            ch=multinventory(pw,q,L);p0=Z/(L*ch)
            assert den==fac(m)*ch and totcyc/den==p0 and sum(masses.values())==1
            assert -sum(float(mu)*log(float(theta[e])) for e,mu in masses.items())<=-log(float(p0))+1e-12
            for b in (F(1,2),F(1,3),F(2,3)):
                assert sum(mu for e,mu in masses.items() if theta[e]<p0*b)<=b
                report['conditional_entropy_tail_guards']+=1
            report['exact_matrix_cycle_inventory_identities']+=1
    # Finite mixing in two physical matrix-multiplication steps but nonnormal:
    # P = J + u v^T/8; u,v orthogonal and centered; P^2=J.
    n=4;u=(1,-1,0,0);v=(0,0,1,-1)
    P=tuple(tuple(F(1,4)+F(u[i]*v[j],8) for j in range(n)) for i in range(n));pw=powers(P,48)
    assert all(x==F(1,4) for row in pw[2] for x in row) and pw[1][0][2]!=pw[1][2][0]
    cap=max(max(r) for r in P)
    @lru_cache(None)
    def bridge(gaps,typ):
        acc=F(0)
        for a,b in product(range(n),repeat=2):
            c=[(a,b)[j] for j in typ]
            acc+=prod(pw[g][c[(i+1)%4]][c[i]] for i,g in enumerate(gaps))
        return acc
    for m in (20,24,30,36):
        for ds in combinations(range(m),4):
            gaps=tuple(min(2,(ds[(i+1)%4]-ds[i])%m) for i in range(4))
            r=gaps.count(1)
            for typ in ((0,0,1,1),(0,1,0,1),(0,1,1,0)):
                d01=[[ds[i] for i in range(4) if typ[i]==t] for t in (0,1)]
                if any(min(y-x,m-(y-x))<8 for x,y in d01):continue
                ans=bridge(gaps,typ)
                if r<=1:assert ans==F(1,16)
                else:assert r==2 and ans<=cap/4
                report['direct_bridge_zero_short' if r==0 else 'direct_bridge_one_short' if r==1 else 'direct_bridge_two_short']+=1
    # Antidote to a false UNIFORM-in-table connectivity tax: directed ring with a loop at
    # every vertex. Local successor orders are free bits, but all loops must be inserted.
    for n in range(2,15):
        pcycle=0
        for mask in range(1<<n):
            p=[]
            for e in range(2*n):
                i,which=divmod(e,2)
                dest=i if which==0 else (i+1)%n
                p.append(2*dest+((which+((mask>>dest)&1))%2))
            pcycle+=one(p)
        assert pcycle==1 # theta=2^{-n}; B=2n by identity, not ~2^n
        report['rare_table_exact_cycle_scarcity']+=1
    return dict(result='PASS',**report)
if __name__=="__main__":print(json.dumps(main(),indent=2))
