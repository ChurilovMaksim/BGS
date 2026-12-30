#!/usr/bin/env python3
"""Finite exact combinatorial checks of the unnumbered occupancy obstruction."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import math
import json
def req(b,tag):
    if not b:raise RuntimeError(str(tag))
def matchings(xs,q):
    if not q:
        yield frozenset();return
    if len(xs)<2*q:return
    i=xs[0]
    for j in xs[1:]:
        rr=[v for v in xs[1:] if v!=j]
        for mat in matchings(rr,q-1):
            yield mat|{(i,j)}
    for mat in matchings(xs[1:],q):
        yield mat
def falling(n,k):return math.prod(range(n-k+1,n+1))
def run():
    enum=coverage=intersection=0
    for n in range(2,8):
        for m in range((5*n+3)//4,7*n//4+1):
            q=m-n
            if m>11:continue
            mats=list(matchings(list(range(m)),q))
            num=math.factorial(m)//(2**q*math.factorial(q)*math.factorial(m-2*q))
            req(len(mats)==num and len(set(mats))==num,("matching count",n,m))
            for e in range(q+1):
                fixed=frozenset((2*i,2*i+1) for i in range(e))
                obs=Q(sum(fixed<=M for M in mats),num)
                want=Q(2**e*falling(q,e),falling(m,2*e))
                req(obs==want,("matching inclusion",n,m,e))
                enum+=1
            base=mats[0]
            mean=Q(sum(len(base&M) for M in mats),num)
            req(mean==Q(q*q,math.comb(m,2)),("intersection",n,m))
            intersection+=1
    # Rational version of the analytic envelope before exp(6): (N*a_e)
    # grows by no more than s/(s-1) at each step. Cover broad canonical bands.
    for n in range(8,301):
        for m in range((5*n+3)//4,7*n//4+1):
            q=m-n;s=2*n-m
            req(s>=2 and q<=3*s and 4*s>=n,"canonical assumptions")
            # Product ratio depends only on t<=q; no floating or factorial.
            for t in (1,max(1,s//2),min(q,max(1,s//2)),q):
                req(Q(2*n*t,(s+2*t)*(s+2*t-1))<=Q(s,s-1),("probability envelope",n,m,t))
                coverage+=1
    # Exact canonical revival locator and bare witness arithmetic
    l=((3,-4),(-2,3))
    def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    t=((1,0),(0,1))
    for _ in range(5):t=mul(t,l)
    req(t==((3363,-4756),(-2378,3363)),"bare revival L5")
    req(all((t[i][j]-int(i==j))%41==0 for i in range(2) for j in range(2)),"L5 mod 41")
    w=16*(1-4*abs(Q(60,41)-Q(3,2)))**2
    req(w==Q(19600,1681) and w>Q(8,3),"bare canonical weight")
    print(json.dumps({"exact_inclusion_counts":enum,"exact_matching_intersection_expectations":intersection,
                      "exact_canonical_factor_envelopes":coverage,"bare_weight_and_L5":1},sort_keys=True))
if __name__=="__main__":run()
