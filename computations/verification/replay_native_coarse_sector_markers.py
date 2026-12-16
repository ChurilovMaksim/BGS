#!/usr/bin/env python3
"""Exact finite algebra for sector markers and two exits.

These fixtures are rational orthogonal matrices, not the physical Floquet map.
They do not test large-clock covariance or the signed canonical limit.
"""
import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def eye(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def zero(n):
    return [[F(0) for _ in range(n)] for _ in range(n)]


def add(a,b,h=1):
    return [[x+h*y for x,y in zip(u,v)] for u,v in zip(a,b)]


def scale(a,h):
    return [[h*x for x in u] for u in a]


def mm(a,b):
    return [[sum(x*y for x,y in zip(u,v)) for v in zip(*b)] for u in a]


def hs(a):
    return sum(x*x for u in a for x in u)/len(a)


def tr(a):
    return sum(a[i][i] for i in range(len(a)))/len(a)


def powseq(a,m):
    r=[eye(len(a))]
    for _ in range(m):r.append(mm(a,r[-1]))
    return r


def diag_sector(a,labels,i):
    return [[x if labels[k]==labels[l]==i else F(0) for l,x in enumerate(row)]
            for k,row in enumerate(a)]


def house(v):
    den=sum(x*x for x in v)
    return [[F(i==j)-F(2*a*b,den) for j,b in enumerate(v)] for i,a in enumerate(v)]


def switch_powers(B,C,m):
    z=zero(len(B))
    c=[eye(len(B))]
    out=[tuple(map(tr,c))]
    for _ in range(m):
        c=[add(mm(B,a),mm(C,b)) for a,b in zip(c+[z],[z]+c)]
        out.append(tuple(map(tr,c)))
    return out


def words(V,labels,m):
    switch=defaultdict(F)
    visit=defaultdict(F)
    for x in product(range(len(V)),repeat=m):
        b=F(1,len(V))
        for t in range(m):b*=V[x[(t+1)%m]][x[t]]
        k=sum(labels[x[t]]!=labels[x[(t+1)%m]] for t in range(m))
        j=tuple(sum(labels[y]==i for y in x) for i in range(max(labels)+1))
        switch[k]+=b
        visit[j]+=b
    return switch,visit


def main():
    dense=[house([1,2,-3]),mm(house([2,1,-1,3]),house([1,3,2,-2])),
           mm(house([2,1,1,-1,3]),house([1,3,-2,2,1]))]
    result=defaultdict(int)
    for V,p in product(dense,(2,3)):
        n=len(V);labels=[j%p for j in range(n)]
        P=[diag_sector(eye(n),labels,i) for i in range(p)]
        Bs=[diag_sector(V,labels,i) for i in range(p)]
        B=zero(n)
        for b in Bs:B=add(B,b)
        C=add(V,B,-1)
        pp=[powseq(b,14) for b in Bs]
        S=[sum(hs(z[l]) for z in pp) if l else F(1) for l in range(15)]
        sw=switch_powers(B,C,12)

        for m in range(2,13):
            q=((m-2+1)//2)//2;Q=(m-2+1)//2+1
            check(abs(sw[m][2]) <= 2*m*(S[q]-S[Q]),"late two-exit bound")
            result["two_exit"]+=1
        for m in range(1,5):
            direct_switch,direct_visits=words(V,labels,m)
            check(tuple(direct_switch[j] for j in range(m+1))==sw[m],"switch polynomial")
            vv=[F(1,i+2) for i in range(p)]
            marked=[[v*vv[labels[j]] for j,v in enumerate(row)] for row in V]
            val=sum(c*product_exact(v**e for v,e in zip(vv,k)) for k,c in direct_visits.items())
            check(tr(powseq(marked,m)[m])==val,"visit polynomial")
            result["cyclic_polynomial"]+=2
        for z in (F(0),F(1,3),F(2,3),F(1)):
            W=add(B,C,z);wp=powseq(W,14);vp=powseq(V,5)
            ss=[hs(a) for a in wp]
            for l in range(10):
                X=wp[l];ZX=mm(W,X)
                A=hs(X)-hs(mm(B,X));cx=hs(mm(C,X))
                check(hs(X)-hs(ZX)==(1-z)*(A+z*cx),"loss identity")
                check(ss[l]-ss[l+1]>=ss[l+1]-ss[l+2]>=0,"monotone loss")
                result["loss"]+=2
                if z==1:continue
                for t in range(1,5):
                    diff=sum(hs(add(mm(vp[t],mm(Pi,X)),mm(Pi,wp[l+t]),-1)) for Pi in P)
                    check(diff<=t*(ss[l]-ss[l+t])/(1-z),"projected Duhamel")
                    result["duhamel"]+=1

    print(json.dumps(result,sort_keys=True))


def product_exact(xs):
    a=F(1)
    for x in xs:a*=x
    return a


if __name__=="__main__":
    main()
