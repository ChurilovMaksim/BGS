#!/usr/bin/env python3
"""Independent exact finite constituents; neither native rates nor asymptotic pressure are numerically inferred."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod
from collections import Counter
import json
if not __debug__: raise RuntimeError("optimized Python prohibited")
def req(ok,why):
    if not ok: raise ArithmeticError(why)
counts=Counter()
# Finite abelian return Parseval, energy tilt and general high-set Cauchy:
# for F_2^d all characters are real and unnormalised amplitude transforms have sum C^2 = mean |S|^4.
for d in (1,2,3):
    n=2**d
    cases=list(product((-1,0,1), repeat=min(n,4)))
    for k,tup in enumerate(cases):
        a=tuple(tup[(i+int(i//4))%len(tup)]*((-1)**(i//4)) for i in range(n))
        D=sum(x*x for x in a)
        if not D:continue
        C=[sum(a[i]*a[i^j] for i in range(n)) for j in range(n)]
        S=[sum(x*(-1)**((j&i).bit_count()) for i,x in enumerate(a)) for j in range(n)]
        req(C[0]==D and sum(v**4 for v in S)==n*sum(c*c for c in C),'phase Parseval')
        req(sum(c*c for c in C)<=max(map(abs,S))**2*D,'fourth-to-second bound');counts['parseval']+=1
        for code in (1,2,3):
            E=[j.bit_count()*(1+(j%code)) for j in range(n)]
            for h in range(1,d+1):
                I=[j for j in range(1,n) if j.bit_count()>=h]
                for K,T in ((1,1),(2,2),(3,1)):
                    P=sum(Q(1,2)**(T*e) for e in E)
                    tilt=Q(1,2)**((2*K-T)*h)*P
                    wg=[Q(1,2)**(K*E[j]) for j in I]
                    req(sum(w*w for w in wg)<=tilt,"dense tilted partition")
                    mass=sum(abs(C[j])*w for j,w in zip(I,wg))
                    req(mass**2<=max(map(abs,S))**2*D*tilt,'dense thermal bound');counts['tilts']+=1
# Hard atom criterion for deterministic alignment including periodic ties: F_2^2 automorphism swapping two coordinates.
def L(x): return ((x&1)<<1)|(x>>1)
for r in (1,2):
    for X in product(range(4),repeat=r):
        for Y in product(range(4),repeat=r):
            perms=list(permutations(range(r)))
            def vals(i,j):
                return [Q(1,2)**((X[i]^u).bit_count()) for u in (Y[j],L(Y[j]))]
            def T(sigma): return prod(1-prod(1-w for w in vals(i,j)) for i,j in enumerate(sigma))
            hard=any(all(X[i] in (Y[j],L(Y[j])) for i,j in enumerate(s)) for s in perms)
            for s in perms:
                if T(s)!=max(map(T,perms)):continue
                eq=all(max(vals(i,j))==1 for i,j in enumerate(s))
                req(eq==hard,'decoded hard event for every optimizing permutation')
                counts['tied_and_untied_decoders']+=1
            if hard:req(1-prod(1-T(s) for s in perms)==1,'Boolean hard mass')
# Exact off-atom variation after atom-normalization; distinguish signed marginal from pathwise moduli.
for v in ([Q(1),Q(-1,4),Q(1,2)],[Q(1),Q(-3,4),Q(-3,4)],[Q(1),0,Q(1,9)]):
    t=sum(map(abs,v[1:]))
    for r in range(1,6):
        off=sum(abs(prod(v[j] for j in a)) for a in product(range(len(v)),repeat=r) if any(a))
        req(off==(1+t)**r-1,'tensor signed variation');counts['tensor_off_atom']+=1
a=(1,1,1,-1)
req(all(sum(a[i]*a[i^j] for i in range(4))==0 for j in (1,2,3)) and sum(abs(a[i]*a[i^1]) for i in range(4))==4,'rootwise tests cannot replace marginal')
counts['negative_controls']+=1
# Non-even sensors on Z/3 need not yield an even signed marginal; zero diagonal alone does not force directional symmetry.
a=(1,2,-1);C=[sum(a[i]*a[(i+j)%3] for i in range(3)) for j in range(3)];p=[c*w for c,w in zip(C,(1,Q(1,2),Q(1,4)))];req(p[1]!=p[2],'non-even sensor changes orientation');counts['negative_controls']+=1
print(json.dumps({'status':'PASS','scope':'rational finite constituents only','counts':dict(counts)},sort_keys=True))
