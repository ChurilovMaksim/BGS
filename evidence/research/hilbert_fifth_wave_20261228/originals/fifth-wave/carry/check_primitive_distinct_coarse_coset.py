#!/usr/bin/env python3
"""Exact finite controls for primitive fused pairs on a quotient coset.
No approximation to the actual analytic W6 amplitude or asymptotic asserted."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter, defaultdict
from itertools import product
from math import lcm
import random


def add(x,y,D):return tuple((a+b)%D for a,b in zip(x,y))
def mul(c,x,D):return tuple(c*a%D for a in x)
def L(x,D):return ((3*x[0]-4*x[1])%D,(-2*x[0]+3*x[1])%D)
def Lt(x,t,D):
    for _ in range(t):x=L(x,D)
    return x

def gadd(x,y):return (x[0]+y[0],x[1]+y[1])
def gmul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def gs(xs):
    a=(0,0)
    for x in xs:a=gadd(a,x)
    return a

def e(x):return x[0]*x[0]+x[1]*x[1]

def true_roots(m):
    # Adjugate generators on (Z/|det(L^m-I)|)^2 give the exact toral group.
    a,b,c,d=1,0,0,1
    for _ in range(m):a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
    a-=1;d-=1;D=abs(a*d-b*c)
    todo=[(0,0)];seen=set(todo);g=((d%D,-c%D),(-b%D,a%D))
    while todo:
        x=todo.pop()
        for y in g:
            z=add(x,y,D)
            if z not in seen:seen.add(z);todo.append(z)
    assert len(seen)==D and all(Lt(x,m,D)==x for x in seen)
    return D,seen


def true_toral():
    controls=nonzero=0
    for m,h,k in ((3,1,2),(4,1,3),(5,1,2)):
        roots=[true_roots(a) for a in (m,h,k)];D=lcm(*(q for q,_ in roots))
        R,A,B=[{mul(D//q,x,D) for x in X} for q,X in roots]
        # Two-dimensional equation carrier, hidden columns not in pair.
        K={add(mul(2,x,D),mul(-3,y,D),D) for x,y in product(A,B)}
        for t in range(m):
            for a,b in ((1,-1),(1,1),(2,-3),(1,0)):
                F=lambda x:add(mul(a,x,D),mul(b,Lt(x,t,D),D),D)
                hist=Counter(F(x) for x in R);ker=hist[(0,0)]
                kerQ=sum(v for z,v in hist.items() if z in K)
                assert kerQ==ker*len(K&set(hist))
                nonzero+=int(len(K&set(hist))>1)
                controls+=1
    assert nonzero
    print(f"True toral quotient kernel: {controls} exact fused-map kernel-index identities ({nonzero} nontrivial intersections).")


def exact_fourier():
    rng=random.Random(1906);n=4;G=tuple(product(range(n),repeat=2));root=((1,0),(0,1),(-1,0),(0,-1));checks=noninj=0
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))%n
    for m in range(1,7):
        R=[x for x in G if Lt(x,m,n)==x]
        for t in range(m):
            for K in [{(0,0)}, {(x,0) for x in range(n)}, {(x,x) for x in range(n)},set(G)]:
                dual=[u for u in G if all(dot(u,k)==0 for k in K)]
                c1,c2=rng.randrange(-2,3),rng.randrange(-2,3)
                F=lambda x:add(mul(c1,x,n),mul(c2,Lt(x,t,n),n),n)
                f={x:(rng.randrange(-2,3),rng.randrange(-2,3)) for x in R}
                hist=defaultdict(list)
                for x in R:
                    z=min(add(F(x),k,n) for k in K);hist[z].append(f[x])
                kerQ=sum(F(x) in K for x in R)
                assert set(map(len,hist.values()))=={kerQ}
                pe=sum(e(gs(v)) for v in hist.values());assert pe<=kerQ*sum(e(z) for z in f.values())
                ft=sum(e(gs(gmul(w,root[-dot(u,F(x))%n]) for x,w in f.items())) for u in dual)
                assert ft==len(dual)*pe
                checks+=1;noninj+=int(kerQ>1)
    print(f"Exact quotient pushforward Parseval/Cauchy: {checks} complex Gaussian integer checks ({noninj} noninjective).")


def margins():
    count=0
    for H in range(1,50):
        for kappa in range((H-1)//3+1):
            for aN in (1,5,11):
                for m in (aN,aN+1,2*aN):
                    for hidden in (0,(aN*(H-kappa))//4):
                        assert -2*m*H+4*m*kappa+4*hidden<=-aN*(H-3*kappa)<0
                        count+=1
    print(f"Strict quotient-pair margin: {count} exact integer denominator-cleared controls.")

if __name__=='__main__':true_toral();exact_fourier();margins()
