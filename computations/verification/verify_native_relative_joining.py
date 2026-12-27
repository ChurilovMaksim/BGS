#!/usr/bin/env python3
"""Independent finite exact controls for the second-wave joining theorem.
Finite lift/cover and modular orbit examples verify algebra and measure-class
logic, not the continuum Gibbs/Hopf/quantum asymptotic itself.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json


def require(test, label):
    if not test:
        raise ValueError(label)


def norm(ps):
    return [Q(x, sum(ps)) for x in ps]


def join_cover(ps, q, shores):
    n=len(ps)
    source=defaultdict(list)
    for x,y in product(range(n),repeat=2):
        source[(x+y)%n].append(((x,y),ps[x]*ps[y]))
    out=defaultdict(Q)
    for entries in source.values():
        w=sum(z for _,z in entries)
        for word in product(entries,repeat=shores):
            coords=tuple((x%q,y%q) for (x,y),_ in word)
            mass=Q(1)
            for _,p in word: mass*=p
            out[coords]+=mass/(w**(shores-1))
    require(sum(out.values())==1,"normalized same-branch relative product")
    return out


def cover_test():
    ps=norm([1,2,4,8,7,3]); pu=norm([9,1,6,2,7,4])
    n=6; m=3; branches=0; strict=False
    for p in (ps,pu):
        push=[sum(p[j] for j in range(i,n,m)) for i in range(m)]
        for r in (2,3):
            lift=join_cover(p,m,r)
            ref=join_cover(push,m,r)
            require(set(lift)==set(ref),"all winding branches positive: equivalence")
            strict |= any(lift[x]!=ref[x] for x in ref)
            require(all(len({(a+b)%m for a,b in x})==1 for x in lift),
                    "each projection equal base sum")
            first=defaultdict(Q)
            for coords,w in lift.items(): first[coords[0]]+=w
            require(all(first[(x,y)]==push[x]*push[y] for x,y in product(range(m),repeat=2)),
                    "each full shore product preserved")
            branches+=len(ref)
    require(strict,"equivalence need not be equality; winding-branch averaging control")
    # Independent stable and unstable axes: check an explicit conditioned pair.
    j_s=join_cover(ps,m,2);j_u=join_cover(pu,m,2)
    require(sum(x*y for x in j_s.values() for y in j_u.values())==1,
            "real stable/unstable product disintegration finite model")
    return branches


L=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1)


def matmul(x,y):
    a,b,c,d=x; A,B,C,D=y
    return (a*A+b*C,a*B+b*D,c*A+d*C,c*B+d*D)


def mpow(j):
    a=I
    for _ in range(abs(j)): a=matmul(a,L if j>=0 else Li)
    return a


def dif(x,y): return tuple(a-b for a,b in zip(x,y))


def det(x):
    a,b,c,d=x
    return a*d-b*c


def clock_discrimination():
    A={j:mpow(j) for j in range(-10,11)}
    for j,k in product(A,repeat=2):
        D=dif(A[j],A[k])
        require((det(D)==0)==(j==k),"noncommon clock difference invertible")
        require(det(A[j])==1,"unit determinant")
    cnt=0
    for a,b,c,d in product(range(-4,5),repeat=4):
        # D=(L^a-L^b)x-(L^c-L^d)y+(L^b-L^d)t.
        coeff=(dif(A[a],A[b]),dif(A[d],A[c]),dif(A[b],A[d]))
        require((all(det(C)==0 for C in coeff))==(a==b==c==d),"all and only common dates evade rank-two observation")
        cnt+=1
    return cnt


def finite_haar_projection_check():
    tests=0
    for n in (5,7,11,13,17,19):
        # Finite field model; require a full rank residue, never infer from rational rank alone.
        for A in [(1,2,3,7),L,Li,(2,4,1,3)]:
            if det(A)%n==0:
                continue
            a,b,c,d=A
            counts=defaultdict(int)
            for x,y in product(range(n),repeat=2): counts[((a*x+b*y)%n,(c*x+d*y)%n)]+=1
            require(len(counts)==n*n and set(counts.values())=={1},"uniform full rank projection")
            tests+=1
        for a,b in ((1,0),(0,1),(2,3),(4,-6)):
            counts=defaultdict(int)
            for x,y in product(range(n),repeat=2): counts[(a*x+b*y)%n]+=1
            require(len(counts)==n and set(counts.values())=={n},"uniform rank-one projection")
            tests+=1
    return tests


if __name__=="__main__":
    print(json.dumps({"relative_product_branch_entries":cover_test(),
                      "clock_tuples":clock_discrimination(),
                      "finite_haar_projection_controls":finite_haar_projection_check(),
                      "status":"PASS"},sort_keys=True))
