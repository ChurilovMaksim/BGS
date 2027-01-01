"""Finite exact unordered component exponential and universal matched inverse.
Formal coefficient identities/graph recovery only, not a physical W6 numerical claim."""
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product, permutations
from math import factorial
import json

def req(x,lab):
    if not x: raise RuntimeError(lab)
def add(P,k,c):
    if c:
        P[k]+=c
        if not P[k]:P.pop(k,None)
U={(0,0,0):F(1)}
def mul(P,Q,cap):
    A=defaultdict(F)
    for (p,a,b),c in P.items():
        for (r,u,v),d in Q.items():
            if p+r<=cap:add(A,(p+r,a+u,b+v),c*d)
    return A
def logterm(lam):
    P=defaultdict(F)
    for s,c in lam.items():
        for a,b in product((0,s),repeat=2):add(P,(s,a,b),c*(-1)**((a>0)+(b>0)))
    return P
def exp(P,cap):
    R=defaultdict(F,U);Q=U;m=0
    while Q:
        m+=1;Q=mul(Q,P,cap)
        for k,c in Q.items():add(R,k,c/factorial(m))
    return R
def RR(cap):
    Q=defaultdict(F,U)
    for q in range(1,cap+1):
     for j in range(cap-q+1):
      for a,b in product((0,1),repeat=2):add(Q,(q+j,j+a,j+b),F((-1)**(a+b)))
    return Q
cnt=Counter();adv=Counter()
for L in (2,3,5,7,9):
    cap=16
    R=RR(cap)
    for opt in (0,1):
        K={s:F(s) for s in range(1,L)}
        if opt:
            for s in range(L,2*L):K[s]=-F(L-1,2)
            req(sum(K.values())==0,'zero moment')
        lam={s:k/F(s*s) for s,k in K.items()}
        bs={s:lam.get(s,F(0))-F(1,s) for s in range(L,cap+1)}
        T=exp(logterm(bs),cap);target=exp(logterm(lam),cap)
        req(mul(R,T,cap)==target,('exact inverse long',L,opt))
        cnt['short_spectator_coefficients']+=len(target);cnt['inverse_cases']+=1
        # exact direct mixed derivative of short R
        D=defaultdict(F)
        for (p,a,b),z in target.items():add(D,p,z*a*b)
        req(D=={s:k for s,k in K.items() if s<=cap},('direct K',L,opt,D,K));cnt['direct_kernel_exact']+=1
        # At most one component per period Euler product does not equal exp.
        euler=U
        for s,b in bs.items():
            A=defaultdict(F,U)
            for x,c in logterm({s:b}).items():add(A,x,c)
            euler=mul(euler,A,cap)
        if euler!=T:adv['no_repeat_clock_Euler_wrong']+=1
# Exact unordered labelled-component counting with intrinsically recovered flight graph.
# Components have 4 distinct flights, colors local. Graph finds pair by shared flight set.
for m in range(1,6):
    up=[tuple(range(4*i,4*i+4)) for i in range(m)]
    lo=[tuple(range(4*i+1,4*i+4))+ (4*i,) for i in range(m)]
    # arbitrary lower component order
    seen=set()
    for lp in permutations(lo):
        pairing=tuple(next(j for j,x in enumerate(lp) if set(x)==set(y)) for y in up)
        req(len(set(pairing))==m,'component graph')
        for j,y in enumerate(up):
            req(all((set(y)&set(z)==set(y) if l==pairing[j] else not set(y)&set(z)) for l,z in enumerate(lp)),'unique partner')
        seen.add(pairing);cnt['component_pairing']+=1
    req(len(seen)==factorial(m),'ordered factorial')
    cnt['component_factorial']+=1
    # if cross-overlap is allowed pairing may no longer follow shared block incidence
    if m>=2:
        bad=list(lo)
        bad[0]=(0,1,2,4);bad[1]=(3,5,6,7)
        req(len([j for j,z in enumerate(bad) if set(up[0])&set(z)])>1,'cross-goodness adverse')
        adv['cross_component_ambiguity']+=1
print(json.dumps({'counts':dict(cnt),'adverse':dict(adv),'pass':True},sort_keys=True))
