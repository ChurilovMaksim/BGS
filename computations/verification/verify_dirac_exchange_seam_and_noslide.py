#!/usr/bin/env python3
"""Independent, deterministic finite checks for three recovered proof interfaces.
This tests discrete model identities, not the nonlinear orbit/shadowing theorem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
from math import prod

def require(pred,what):
    if not pred: raise ArithmeticError(what)

def check():
    counts=Counter()
    # Finite permutation torus: intrinsic seam dates cannot slide inside a T-free union.
    for p in (13,17,19,23,29,31,37,41):
        pts=list(product(range(p),repeat=2)); forward=lambda z:((3*z[0]+4*z[1])%p,(2*z[0]+3*z[1])%p)
        for T in (1,2,3,5):
            nbr={z:set() for z in pts}
            for z in pts:
                x=z
                for _ in range(T):
                    x=forward(x);nbr[z].add(x);nbr[x].add(z)
            chosen=set();forbidden=set()
            for z in pts:
                if z not in forbidden and z not in nbr[z]:
                    chosen.add(z);forbidden.update(nbr[z])
            good=sum(z not in nbr[z] for z in pts)
            require(len(chosen)*(2*T+1)>=good,'greedy loss')
            counts['greedy_bounds']+=1
            for z in chosen:
                x=z
                for _ in range(T):
                    x=forward(x);require(x not in chosen,'nonzero seam slide');counts['no_slide_dates']+=1
            if not chosen:
                require(good==0,'all centers return');counts['finite_all_short_period_cases']+=1;continue
            z=min(chosen);enlarged=chosen|{forward(z)}
            require(forward(z) in enlarged and z in enlarged and forward(z)!=z,'positive adverse control');counts['bad_unions_detected']+=1
    # Evaluate full Boolean orbit two ways, for unequal positive rational weights and all signs.
    for r in range(1,9):
        for j in range(13):
            D=Q(1,100+j);tails=[(1+D*(i+1),1-D/(i+2)) for i in range(r)]
            vals=[(-1)**sum(e)*prod(tails[i][b] for i,b in enumerate(e)) for e in product(range(2),repeat=r)]
            v=sum(vals); fact=prod(a-b for a,b in tails)
            require(v==fact,'signed local factorization');counts['signed_cubes']+=1;counts['summed_corners']+=len(vals)
            require(sum(vals[1:])!=fact and sum(abs(x) for x in vals)>abs(fact),'mask & absolute mutations');counts['exchange_adverse_controls']+=2
    # Exact combined direct + strictly-reflected endpoint; test arbitrary shifts for both parities.
    def multiplicity(deg,n):return (deg<=n)+(deg<n)
    def lost(n,b,s,mutant=False):
        if mutant:
            h=lambda d:2*(d<=n)
        else:h=lambda d:multiplicity(d,n)
        return sum(h(2*j+b)-h(2*j+b+s) for j in range(-90,91))
    for n in range(7,44):
        for h in range(1,8):
            for light in range(0,8):
                dl=[lost(n,light+h*(a+b),2-a-b) for a,b in product(range(2),repeat=2)]
                require(dl==[2,1,1,0] and dl[0]-dl[1]-dl[2]+dl[3]==0,'four-corner seam');counts['strict_seam_stencils']+=1
                bad=[lost(n,light+h*(a+b),2-a-b,True) for a,b in product(range(2),repeat=2)]
                require(bad!=dl and bad[0]-bad[1]-bad[2]+bad[3]!=0,'nonstrict reflection not detected');counts['strict_to_nonstrict_caught']+=1
    for n,b,s in product(range(7,30),range(10),range(15)):
        require(lost(n,b,s)==s,'arbitrary step');counts['arbitrary_steps']+=1
    return {'scope':'finite discrete model, exact rational sign and integer cutoff only; no asymptotic or native spectral inference','counters':dict(sorted(counts.items()))}
if __name__=='__main__':print(json.dumps(check(),sort_keys=True))
