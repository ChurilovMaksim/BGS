#!/usr/bin/env python3
"""Independent exact common time-shift exponents incl. arbitrary Weyl insertions."""
from random import Random
from itertools import product
from math import prod
def verify(x):
    if not x: raise ArithmeticError("block shift Ward error")
def exponent(N,x,inserts):
    h2=pow(2,-1,N)
    h8=pow(8,-1,N)
    f=0
    for i,edge in enumerate(inserts):
        d=0
        for ell,k in edge:
            f+=k*(x[i]+d+h2*ell)
            d+=ell
        a=x[i]+d
        b=x[i-1]
        f-=h8*(3*a*a-2*a*b+3*b*b)
    return f%N
def frequencies(N,x,y,ins,jn):
    m=len(x)
    d=[a-b for a,b in zip(x,y)]
    nu=[-6*d[i]+d[i-1]+d[(i+1)%m] for i in range(m)]
    v=nu[:]
    size=0
    for sign,patterns in ((1,ins),(-1,jn)):
        for i,E in enumerate(patterns):
            for l,k in E:
                v[i]+=sign*(4*k-3*l)
                v[i-1]+=sign*l
                size+=1
    dist=lambda t:min(t%N,(-t)%N)
    verify(sum(map(dist,nu))<=36*size+sum(map(dist,v)))
    return v,nu,size
rng=Random(149409); totals=[0,0,0]
for N in (3,5,7,9,15,21,35):
    for m in (1,2,3,7,13):
        for trial in range(75):
            x=[rng.randrange(N) for _ in range(m)];y=[rng.randrange(N) for _ in range(m)]
            ins=[[ (rng.randrange(-1,2),rng.randrange(-8,9)) for _ in range(rng.randrange(4))] for i in range(m)]
            jn=[[ (rng.randrange(-1,2),rng.randrange(-8,9)) for _ in range(rng.randrange(4))] for i in range(m)]
            v,nu,k=frequencies(N,x,y,ins,jn)
            f0=(exponent(N,x,ins)-exponent(N,y,jn))%N
            for _ in range(8):
                u=[rng.randrange(N) for _ in range(m)]
                xx=[a+4*b for a,b in zip(x,u)];yy=[a+4*b for a,b in zip(y,u)]
                actual=exponent(N,xx,ins)-exponent(N,yy,jn)
                verify((actual-f0-sum(a*b for a,b in zip(v,u)))%N==0)
                totals[0]+=1
            if N<=7 and m<=2:
                counts=[0]*N
                for u in product(range(N),repeat=m):
                    xx=[a+4*b for a,b in zip(x,u)];yy=[a+4*b for a,b in zip(y,u)]
                    counts[(exponent(N,xx,ins)-exponent(N,yy,jn)-f0)%N]+=1
                from math import gcd
                step=gcd(N,*v)
                verify(counts==[step*N**(m-1) if r%step==0 else 0 for r in range(N)])
                totals[1]+=1
                totals[2]+=step>1
print(*totals)
