#!/usr/bin/env python3
"""Finite exact support, pressure-scale and typical trimming controls.
The parity graph is a finite rational algebra model of the active-site support,
not a replacement for the native Gibbs analytic pressure or physical spectrum.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
import json


def must(ok,label):
    if not ok:
        raise ValueError(label)


def character(b):
    return -1 if b else 1


def support():
    # Finite Z/2 Haar balanced graph y1+y2=z1+z2 modulo 2.
    numerator=[];denominator=[]
    for mask in range(16):
        n=d=0
        for a,b,c in product(range(2),repeat=3):
            xs=(a,b,c,a^b^c)
            weight=1
            for i,x in enumerate(xs):
                if mask>>i&1: weight*=character(x)
            n+=character(a^b)*weight
            d+=weight
        numerator.append(n)
        denominator.append(d)
    must(numerator==[8 if m in (3,12) else 0 for m in range(16)],
         "only two whole-shore quadratic supports")
    must(denominator==[8 if m in (0,15) else 0 for m in range(16)],
         "normalization first possible genuine cross correction degree four")
    # Exact finite graph tilted moment (t1t2+t3t4)/(1+t1t2t3t4).
    for t in (Q(1,100),Q(1,10**20),Q(1,10**80),Q(-1,5)):
        direct_num=direct_den=Q(0)
        for a,b,c in product(range(2),repeat=3):
            xs=(a,b,c,a^b^c)
            w=Q(1)
            for x in xs: w*=1+t*character(x)
            direct_num+=character(a^b)*w
            direct_den+=w
        must(direct_num/direct_den==2*t*t/(1+t**4),"exact finite moment formula")
        must(direct_num/direct_den>t*t,"strict finite graph versus product mismatch")
    return numerator


def literal_arithmetic():
    R=Q(1,10**20);U=Q(1,10**14);tau=Q(1,10**80)
    B=Q(6,100)/U
    err=B*(tau/R)**3/(1-tau/R)
    must(err<Q(7,10**168),"explicit graph Cauchy tail")
    # Use A=97 as a lower bound for native peak derivative and upper bound 99.
    eps=Q(1,10**129)
    diff=97**2*tau*tau-err-2*99*tau*eps-eps*eps
    must(diff>Q(9,10**157),"literal native graph discriminator")
    C=Q(12,100)/U**2
    gap=Q(9,10**157)**2/(4*C)
    must(gap>Q(1,10**341),"literal pressure gap lower bound")
    return "positive exact rational margins"


def trim():
    p=list(map(lambda x:Q(x,30),[10,8,4,3,2,2,1]))
    must(sum(p)==1,"finite probability")
    comparisons=[]
    for threshold in (Q(1,10),Q(1,5),Q(1,3)):
        good=[i for i,x in enumerate(p) if x<=threshold]
        mass=sum(p[i] for i in good)
        trace=sum(p[i]**2 for i in good)
        must(trace<=threshold*mass<=threshold,"good sum positive trace inequality")
        must(trace<=sum(x*x for x in p),"untrimmed collision trace upper")
        comparisons.append((str(mass),str(trace)))
    return comparisons


if __name__=="__main__":
    print(json.dumps({"same_shore_support":support(),
                      "literal_rational_arithmetic":literal_arithmetic(),
                      "finite_typical_trace_controls":trim(),"status":"PASS"},sort_keys=True))
