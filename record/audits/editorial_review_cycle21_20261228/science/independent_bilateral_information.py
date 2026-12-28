"""Finite conditional chain/bilateral equivariance and exact exponent margins.

The stationary finite fixture verifies algebraic interfaces only; it is not
a proof of the analytic entropy, Gibbs measure, or native quantum asymptotic.
"""
from fractions import Fraction as F
from collections import Counter
import itertools
import json
import sys


def require(cond,msg):
    if not cond:
        raise ArithmeticError(msg)


chain_checks=0;bilateral_checks=0;name_checks=0
# Two rotation coordinates with invariant uniform distribution, factor in Z/g.
# Conditional distributions are exact rational by counting fibres.
for u,v,g in ((4,6,2),(6,9,3),(8,12,4),(9,12,3)):
    X=list(itertools.product(range(u),range(v)))
    def T(x,j=1):return ((x[0]+j)%u,(x[1]+2*j)%v)
    def factor(x):return (x[0]+x[1])%g
    def part(x):return (x[0]+2*x[1]+x[0]*x[1])%5
    def name(x,l,r):return tuple(part(T(x,j)) for j in range(l,r+1))
    fibres={t:[x for x in X if factor(x)==t] for t in range(g)}
    for t,Xt in fibres.items():
        require(len(Xt)==len(fibres[(t+3)%g]),"equivariant base cardinality")
        for x in Xt:
            require(factor(T(x))==(t+3)%g,"factor equivariance")
    for n in range(1,8):
        for x in X:
            t=factor(x);word=name(x,0,n-1);Xt=fibres[t]
            event=F(sum(name(y,0,n-1)==word for y in Xt),len(Xt))
            product=F(1)
            for j in range(n):
                y=T(x,j);s=factor(y)
                if "--bad-shift" in sys.argv and j>0:
                    s=(s+1)%g
                past=name(y,-j,-1)
                selected=[z for z in fibres[s] if name(z,-j,-1)==past]
                require(bool(selected),"positive conditioning event")
                ratio=F(sum(part(z)==part(y) for z in selected),len(selected))
                product*=ratio
            require(product==event,"exact conditional chain via past")
            chain_checks+=1
        for t,Xt in fibres.items():
            nname=Counter(name(x,-n,n) for x in Xt)
            for x in Xt:
                ev=F(nname[name(x,-n,n)],len(Xt))
                y=T(x,-n);Yt=fibres[factor(y)]
                ev2=F(sum(name(z,0,2*n)==name(y,0,2*n) for z in Yt),len(Yt))
                require(ev==ev2,"bilateral conditional information distribution")
                bilateral_checks+=1


# Exact boundary-good cylinder counting for every bad-position subset.
for q in (2,3,4):
    for n in range(1,7):
        words=list(itertools.product(range(q),repeat=n))
        center=tuple(i%q for i in range(n))
        for mask in range(1<<n):
            kept=[w for w in words if all((mask>>j)&1 or w[j]==center[j] for j in range(n))]
            b=mask.bit_count()
            require(len(kept)==q**b,"number of possible names")
            # An arbitrary subprobability whose eligible names have cap 1/q^n.
            require(F(len(kept),q**n)==F(1,q**(n-b)),"sum of cylinder cap")
            name_checks+=1

# Strict literal entropy and Hölder margin for beta=1−10^-69.
tau=F(1,10**80)
R=4*F(6,100)*F(1,10**183)/(1-F(1,10**61))
gap_hi=F(19332,2)*tau*tau+R
require(gap_hi<F(1,10**156),"explicit entropy deficit")
require(2*gap_hi<F(1,10**155),"relative entropy ratio (H_*>1)")
b_lower=1-F(1,10**70)
beta=1-F(1,10**69)
require(b_lower*(1-F(1,10**155))>beta,"strict beta margin")
print(json.dumps({"result":"PASS","stationary_conditional_chain_cases":chain_checks,
                  "bilateral_equivariance_cases":bilateral_checks,"boundary_name_count_cases":name_checks,
                  "literal_chi_gap_upper_rational":str(gap_hi),
                  "scope":"conditional chain and shift exact finite interfaces, cylinder counting, literal exponent inequality; no analytic Gibbs/entropy/Schur theorem"},indent=2))
