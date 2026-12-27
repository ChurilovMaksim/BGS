#!/usr/bin/env python3
"""Finite controls for low-entropy exact-Choi obstruction.
A finite iid model tests intermediate entropy increments and positive residual
entropy. Finite cat arithmetic checks independently dated signed sums. Neither
finite model is the physical Gibbs measure or an actual quantum Choi realization.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
import json


def must(ok,label):
    if not ok:
        raise ValueError(label)


def de(x): return D(x.numerator)/D(x.denominator)


def H(p):
    return -sum(de(x)*de(x).ln() for x in p if x)


def refined_iid_entropy(n):
    # Source symbol is (one base bit, one n-valued independent symbol).
    # All source atoms probability 1/(2n); adjoin invariant names of events.
    states=list(product(range(2),range(n)))
    mass=Q(1,2*n)
    source_entropy=H([mass]*len(states))
    cap=H([mass,1-mass])
    previous=H([Q(1,2),Q(1,2)])
    selected=None
    tol=D("1e-60")
    for j in range(1,len(states)+1):
        block=defaultdict(list)
        for i,(b,u) in enumerate(states):
            sig=(b,i if i<j else -1)
            block[sig].append((b,u))
        now=H([len(xs)*mass for xs in block.values()])
        step=now-previous
        must(-tol<=step<=cap+tol,"each entropy increment at most rare-bit entropy")
        if abs(now-source_entropy)<tol:
            residual=source_entropy-previous
            must(residual>tol and residual<=cap+tol,"last positive residual arbitrarily small")
            # Relatively independent two-shore one-symbol law over the preceding factor.
            old=defaultdict(list)
            for i,(b,u) in enumerate(states):
                old[(b,i if i<j-1 else -1)].append((b,u))
            J=defaultdict(Q)
            for xs in old.values():
                for x,y in product(xs,repeat=2):
                    J[(x,y)]+=mass/Q(len(xs))
            must(sum(J.values())==1,"normalized relative iid product")
            must(all(sum(w for (x,y),w in J.items() if x==s)==mass for s in states),"fixed first marginal")
            must(all(sum(w for (x,y),w in J.items() if y==s)==mass for s in states),"fixed second marginal")
            must(abs(H(J.values())-(source_entropy+residual))<tol,
                 "relative iid entropy addition exact")
            selected=residual
            break
        previous=now
    must(selected is not None,"finite full entropy eventually reached")
    return str(selected.quantize(D('1e-20'))),str(cap.quantize(D('1e-20')))


L=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1)


def mm(x,y):
    a,b,c,d=x; A,B,C,D=y
    return (a*A+b*C,a*B+b*D,c*A+d*C,c*B+d*D)


def mp(j):
    a=I
    for _ in range(abs(j)): a=mm(a,L if j>=0 else Li)
    return a


def sub(x,y): return tuple(a-b for a,b in zip(x,y))


def det(x):
    a,b,c,d=x
    return a*d-b*c


def mv(A,x):
    a,b,c,d=A; u,v=x
    return (a*u+b*v,c*u+d*v)


def add(*xs):
    return tuple(sum(x[i] for x in xs) for i in range(2))


def negative(x): return tuple(-a for a in x)


def clocks():
    p={j:mp(j) for j in range(-4,5)}
    tuples=0
    for a,b,c,d in product(p,repeat=4):
        A,B,C=sub(p[a],p[b]),sub(p[d],p[c]),sub(p[b],p[d])
        must((det(A)==det(B)==det(C)==0)==(a==b==c==d),
              "non-common-date charge difference has full-rank discriminator")
        x=(2,-3); y=(-7,4); t=(1,5)
        direct=add(mv(p[a],x),mv(p[b],add(t,negative(x))),
                   negative(mv(p[c],y)),negative(mv(p[d],add(t,negative(y)))))
        rewritten=add(mv(A,x),mv(B,y),mv(C,t))
        must(direct==rewritten,"exact signed date substitution")
        tuples+=1
    return tuples


if __name__=="__main__":
    with localcontext() as ctx:
        ctx.prec=75
        result=[(n,*refined_iid_entropy(n)) for n in (4,8,16,32,64,128)]
    print(json.dumps({"rare_bit_factor_increments":result,"cat_date_tuples":clocks(),"status":"PASS"},sort_keys=True))
