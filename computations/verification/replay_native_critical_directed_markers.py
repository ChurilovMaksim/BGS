#!/usr/bin/env python3
"""Finite rational checks for the exact directed-root marking conventions."""
import json
from fractions import Fraction as F
from itertools import product


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def zero(n):
    return [[F() for _ in range(n)] for _ in range(n)]


def add(a,b):
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]


def mm(a,b):
    return [[sum(x*y for x,y in zip(u,v)) for v in zip(*b)] for u in a]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))/len(a)


def house(v):
    den=sum(x*x for x in v)
    return [[F(i==j)-F(2*a*b,den) for j,b in enumerate(v)] for i,a in enumerate(v)]


def powers(V, labels, alpha, m):
    n=len(V); z=zero(n)
    marks=tuple([[V[i][j]*alpha[labels[i]][labels[j]]**k/F((1,1,2)[k])
                  for j in range(n)] for i in range(n)] for k in range(3))
    out=[eye(n),z,z]
    for _ in range(m):
        nxt=[z,z,z]
        for k in range(3):
            for l in range(k+1):
                nxt[k]=add(nxt[k],mm(marks[l],out[k-l]))
        out=nxt
    return tuple(map(tr,out))


def words(V,labels,alpha,m):
    ans=[F(),F(),F()]
    n=len(V)
    for x in product(range(n),repeat=m):
        b=F(1,n);v=F()
        for t in range(m):
            i,j=x[(t+1)%m],x[t]
            b*=V[i][j]
            v+=alpha[labels[i]][labels[j]]
        ans[0]+=b;ans[1]+=b*v;ans[2]+=b*v*v/2
    return tuple(ans)


def main():
    dense=(house([2,-1,3]),mm(house([2,1,-1,3]),house([1,3,2,-2])),
           mm(house([2,1,1,-1,3]),house([1,3,-2,2,1])))
    result=dict(directed_jet_checks=0,marginal_jet_checks=0,sector_trace_checks=0)
    for V,p,m in product(dense,(2,3),range(1,6)):
        n=len(V); labels=[i%p for i in range(n)]
        alpha=[[F(3*i*i-2*j+5*i*j,7*m) for j in range(p)] for i in range(p)]
        ref=words(V,labels,alpha,m)
        check(powers(V,labels,alpha,m)==ref,"directed cyclic jet")
        result["directed_jet_checks"]+=3
        column=[[F(j-1,5*m) for j in range(p)] for _ in range(p)]
        row=[[F(i-1,5*m) for _ in range(p)] for i in range(p)]
        # Incoming and outgoing counts agree identically on a cyclic word.
        check(powers(V,labels,column,m)==powers(V,labels,row,m),"cyclic visit marginals")
        result["marginal_jet_checks"]+=3
        # The unmarked term is unchanged by the arbitrary directed marks.
        a=eye(n)
        for _ in range(m):a=mm(V,a)
        check(ref[0]==tr(a),"exact unmarked trace")
        result["sector_trace_checks"]+=1
    print(json.dumps(result,sort_keys=True))


if __name__=="__main__":
    main()
