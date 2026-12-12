#!/usr/bin/env python3
"""Exact finite tests of the all-order four-fibre projector, no asymptotic inference."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import permutations, product
from math import factorial
from collections import Counter
import json

A=(0,1,2,4,5)
B=(0,1,2,3,6)

def partitions(k):
    if k==0:
        yield ()
        return
    for p in partitions(k-1):
        yield p+((k-1,),)
        for i,b in enumerate(p):
            yield p[:i]+(b+(k-1,),)+p[i+1:]

def cyclic_counts(a,q):
    c=Counter((y-x)%q for x in a for y in a)
    return tuple(c[i] for i in range(q))

def direct(a,ns,q):
    return Counter(sum(n*t for n,t in zip(ns,ys))%q for ys in permutations(a,len(ns)))

def add_to(a,b,t):
    for i,c in b.items():
        a[i]+=t*c

def mul(a,b,q):
    ret=Counter()
    for i,c in a.items():
        for j,d in b.items():
            ret[(i+j)%q]+=c*d
    return ret

def sign(i,c):
    return (-1)**((i&c).bit_count()%2)

def check(q,a,ns):
    k=len(ns)
    direct_left=Counter()
    for i,x in enumerate(a):
        add_to(direct_left,direct(x,ns,q),(3 if i==0 else -1)*4**(k-1))
    result=Counter()
    for p in partitions(k):
        coeff=4**(k-len(p))
        factors=[]
        for block in p:
            coeff*=(-1)**(len(block)-1)*factorial(len(block)-1)
            n=sum(ns[i] for i in block)
            traces=[Counter(n*y%q for y in x) for x in a]
            factors.append([Counter({t:sum(traces[i][t]*sign(i,c) for i in range(4)) for t in range(q)}) for c in range(4)])
        for c in product(range(4),repeat=len(p)):
            total=0
            for z in c:
                total^=z
            if total==0:
                continue
            t=Counter({0:1})
            for i,z in enumerate(c):
                t=mul(t,factors[i][z],q)
            add_to(result,t,coeff)
    assert all(result[i]==direct_left[i] for i in range(q))

def main():
    profile=(5,3,2,2,2,2,2,2,2,3)
    assert cyclic_counts(A,10)==cyclic_counts(B,10)==profile
    assert [sum((a+1)%10 in xx and (a+2)%10 in xx for a in xx) for xx in (A,B)]==[1,2]
    bisp=[]
    reductions=[]
    for xx in (A,B):
        c=Counter((a+b-2*z)%10 for a,b,z in product(xx,repeat=3))
        bisp.append([c[i] for i in range(10)])
        reductions.append([c[0]-c[5],c[1]+c[9]-c[4]-c[6],c[2]+c[8]-c[3]-c[7]])
    assert bisp==[[11,12,15,12,14,14,14,12,11,10],[15,14,15,12,12,10,12,12,11,12]]
    assert reductions==[[-3,-6,2],[5,2,2]]
    from fractions import Fraction as Q
    assert [(a+Q(b-c,4),Q(b+c,4)) for a,b,c in reductions]==[(-5,-1),(5,1)]
    assert Q(3,4)*Q(6,4)*Q(-2,125)==Q(-9,500)
    assert Q(-9,500)/factorial(3)==Q(-3,1000)
    for r in (1,3,5,7,9,19,31):
        a,b=[tuple(10*j+s for j in range(r) for s in x) for x in (A,B)]
        assert cyclic_counts(a,10*r)==cyclic_counts(b,10*r)
        assert [sum((i+1)%(10*r) in xx and (i+2)%(10*r) in xx for i in xx) for xx in (a,b)]==[r,2*r]
    cases=Counter()
    quad=(A,B,(0,3,4,8,9),(1,3,6,8,9))
    for k in (2,3,4):
        for ns in product(range(-2,3),repeat=k):
            if sum(ns)==0:
                for a in ((A,B,B,B),quad):
                    check(10,a,ns)
                    cases[k]+=1
    print(json.dumps({"group_ring_projector_cases":cases,"integer_lift_dimensions":[5,15,25,35,45,95,155],"homometric_profile":profile,"ordered_cyclic_triples":[1,2],"bispectrum_residue_profiles":bisp,"real_cyclotomic_coefficients":[[-5,-1],[5,1]],"ordered_cubic_gap_factor":"-9/500","trace005_cubic_gap_factor":"-3/1000"},sort_keys=True))

if __name__=="__main__":
    main()
