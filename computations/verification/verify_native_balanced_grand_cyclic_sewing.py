"""Finite algebra tests only. No check of the asymptotic physical monitor."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import comb, factorial
from collections import Counter
import json
import random

def cycles(p):
    done=set(); out=[]
    for i in range(len(p)):
        if i not in done:
            v=[]
            while i not in done:
                done.add(i); v.append(i); i=p[i]
            out.append(v)
    return out

def orbit_cycles(k):
    for w in permutations(range(1,k)):
        ord=(0,)+w; tau=[None]*k
        for i,j in zip(ord,ord[1:]+(0,)):tau[i]=j
        yield tuple(tau)

def comps(total,n):
    if n==1:yield (total,)
    else:
        for i in range(total+1):
            for tail in comps(total-i,n-1):yield (i,)+tail

def cc(k,tau,bad):
    # The explicit *input* equalities by direct inverse-index lookup.
    lab=list(range(2*k))
    def merge(a,b):
        x,y=lab[a],lab[b]
        if x!=y: lab[:]=[x if u==y else u for u in lab]
    for i in range(k):
        if i not in bad:
            merge(i,i+k); merge((i-1)%k,tau.index(i)+k)
    return len(set(lab))

rng=random.Random(301243)
counter=Counter()
for k in range(1,9):
    types=Counter()
    for tau in orbit_cycles(k):
        p=tuple((tau[j]-1)%k for j in range(k))
        ty=tuple(sorted(map(len,cycles(p)))); c=len(ty)
        types[ty]+=1; counter['relative_cyclic_successors']+=1
        assert cc(k,tau,set())==c
        # Independently enumerate induced graph, including parallel edges.
        for mask in range(1<<k) if k<=5 else range(0,1<<k,1+((1<<k)//11)):
            bad={i for i in range(k) if mask>>i&1}
            got=cc(k,tau,bad)
            assert c<=got<=min(2*k,c+2*len(bad))
            counter['edge_cuts']+=1
    assert sum(types.values())==factorial(k-1)
    for n in range(1,8):
        s=sum(m*n**len(T) for T,m in types.items())
        # exact Hultman count, including k>n and n=1
        diff=comb(n+k,k+1)-(comb(n,k+1) if n>=k+1 else 0)
        assert s==factorial(k-1)*diff
        counter['unnormalized_binomial_exact']+=1
        for it in range(5):
            v=[F(rng.randint(-6,6),rng.randint(2,7)) for _ in range(n)]
            moment=[sum(z**j for z in v) for j in range(k+1)]
            direct=F(0)
            for T,m in types.items():
                a=F(m)
                for d in T:a*=moment[d]
                direct+=a
            occ=F(0)
            for ga in comps(k,n):
                a=F(k,k-sum(d>0 for d in ga)+1)
                for z,d in zip(v,ga):a*=z**d
                occ+=a
            assert direct==factorial(k-1)*occ
            counter['signed_occupancy_coefficients']+=1
    if k<=5:
        for n in (2,3,7):
            a=[F(rng.randint(-2,3),4) for i in range(n)]
            m=[sum(v**j for v in a)/n for j in range(k+2)]
            for T,w in types.items():assert (k-len(T))%2==0
            for genus in (0,1):
                direct=F(0)
                for T,w in types.items():
                    if k-len(T)==2*genus:
                        c=F(w,factorial(k-1))
                        for j in T:c*=m[j]
                        direct+=c
                if genus==0: exp=m[1]**k/F(factorial(k-1))
                else:
                    exp=F(0)
                    if k>=3:exp+=F(k,6)*m[3]*m[1]**(k-3)/factorial(k-3)
                    if k>=4:exp+=F(k,24)*m[2]**2*m[1]**(k-4)/factorial(k-4)
                assert direct==exp; counter['leading_genus_coefficients']+=1

# Small exact (real rational) general block sewings with nonnormal signed residual entries.
for n in (2,3):
    for k in range(1,4 if n==2 else 3):
        P=[[F(i//n==i%n and j//n==j%n,n) for j in range(n*n)] for i in range(n*n)]
        for trial in range(3):
            E=[[F(rng.randint(-2,2),1000) for j in range(n*n)] for i in range(n*n)]
            # m is maximum entry, not claimed to be an operator norm upper bound:
            # the cut proof in fact uses *only* this entry bound.
            e=max(abs(v) for row in E for v in row)
            H=[[a+b for a,b in zip(row,erow)] for row,erow in zip(P,E)]
            for tau in orbit_cycles(k):
                inv=tau.index; c=cc(k,tau,set())
                for balanced in (True,False):
                    g=[rng.randrange(5) for i in range(k)];h=g if balanced else [rng.randrange(5) for i in range(k)]
                    signs=[(-1)**i for i in range(n)];got=F(0);bare=F(0)
                    for bs in product(range(n),repeat=k):
                        for ds in product(range(n),repeat=k):
                            A=B=F(1)
                            for i in range(k):
                                out=bs[i]*n+ds[i];inp=bs[(i-1)%k]*n+ds[inv(i)]
                                z=(signs[bs[i]]**g[i])*(signs[ds[i]]**h[i])
                                A*=H[out][inp]*z;B*=P[out][inp]*z
                            got+=A;bare+=B
                    env=F(n)**(c-k)
                    assert abs(got-bare)<=env*((1+n**3*e)**k-1)
                    if balanced:assert bare==env
                    counter['exact_rational_nonnormal_sewings']+=1

# Countercontrols to dropping the normalization, relative balance, and k+1 subtraction.
assert (comb(8+2,3)-comb(8,3))==8**2 and comb(8+2,3)!=8**2
assert cc(4,(3,0,1,2),set())==2
assert F(2,7) != F(2,7)**2
print(json.dumps(dict(sorted(counter.items())),sort_keys=True))
