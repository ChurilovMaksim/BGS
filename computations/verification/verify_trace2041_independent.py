#!/usr/bin/env python3
"""Independent finite controls for exact broad opposite-source escape (TRACE2041).
No magnitude lower bound on the physical algebraic pin is inferred.
"""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from math import sqrt,sin,pi,log
import random

def main():
    def T(a):return 3*a[0]+2*a[1],4*a[0]+3*a[1]
    def TI(a):return 3*a[0]-2*a[1],-4*a[0]+3*a[1]
    def mod(a,n):return tuple(x%n for x in a)
    def add(a,b):return tuple(x+y for x,y in zip(a,b))
    def sub(a,b):return tuple(x-y for x,y in zip(a,b))
    def det(a,b):return a[0]*b[1]-a[1]*b[0]
    def star(a):return abs(a[0])+abs(a[1])/sqrt(2)
    b=(0,1);bb=(0,-1)
    assert det(b,T(b))==-2
    support=set(product(range(-9,10),range(-1,2)))
    assert {a for a in support if (a[1]**2-2*a[0]**2-1)%41==0}=={b,bb}
    for N in (41,41**2,41**3):
        q=5*(N//41);u=b
        hits=[]
        for j in range(q):
            if u in {mod(a,N) for a in (b,bb)}:hits.append((j,u))
            u=mod(T(u),N)
            if u==b:assert j+1==q
        assert u==b and hits==[(0,b)]
    def gp(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def gpow(z,n):
        r=(1,0)
        while n:
            if n&1:r=gp(r,z)
            z=gp(z,z);n//=2
        return r
    assert gp((-3,-4),(-3,-4))==(-7,24)
    for n in (1,2,3):
        assert gpow((-7,24),41**n)[1]!=0
    raw=0; mixed=0
    rng=random.Random(2041)
    for N in (9,41,41**2):
        h=pow(2,-1,N)
        def phase(a,x):return a[0]*(x+h*a[1])%N
        def rawmult(u,v,x):
            return (phase(u,x)+phase(v,(x+u[1])%N)-phase(add(u,v),x))%N
        def r(a,z):return 2*sin(2*pi*((-h*det(a,z))%N)/N)
        for it in range(500):
            a=(rng.randrange(N),rng.randrange(N));c=(rng.randrange(N),rng.randrange(N));x=rng.randrange(N)
            assert rawmult(a,c,x)==(-h*det(a,c))%N
            assert rawmult(c,a,x)==(h*det(a,c))%N
            raw+=1
            d=(rng.randrange(N),rng.randrange(N));bb2=sub(a,d);ap=add(a,b)
            assert abs(r(b,bb2)-r(b,add(bb2,b)))<1e-14
            assert abs(r(bb,ap)+r(b,a))<1e-14
            # Both opposite-sign shifts land on precisely one same output tensor.
            assert (a,add(bb2,b))==(sub(ap,b),sub(ap,d))
            # Under bare T, the shifted offset remains part of the base label.
            q=(rng.randrange(N),rng.randrange(N))
            assert mod(T(add(sub(q,a),d)),N)==mod(add(sub(T(q),T(a)),T(d)),N)
            mixed+=1
    # Exact finite arithmetic exit tests. Floating star comparison is only used
    # for integral points far from the chosen aperture boundaries; no analytic
    # phase or physical tape evaluated.
    tested=0
    for N,R in [(41**2,9),(41**2,30),(41**2,80),(41**3,13)]:
        H=1
        while (3+2*sqrt(2))**H<=2*R*R:H+=1
        assert 8*sqrt(2)*R<N and 2*H+1<5*(N//41)
        G={(a,c) for a in range(-R,R+1) for c in range(-int(sqrt(2)*R)-1,int(sqrt(2)*R)+2) if star((a,c))<=R}
        Gmod={mod(a,N):a for a in G}
        assert len(G)==len(Gmod) and b in G
        for a in G-{(0,0)}:
            for F in (T,TI):
                y=a
                for j in range(1,H+1):
                    y=F(y);p=mod(y,N)
                    if p not in Gmod:break
                    assert y==Gmod[p]
                else:raise AssertionError((N,R,a))
                tested+=1
        for center in (H,H+1):
            for F,sign in ((T,1),(TI,-1)):
                y=b
                for off in range(1,H+1):
                    y=F(y);j=center+sign*off;assert 0<=j<=2*H+1
                    assert mod(y,N) not in {mod(a,N) for a in support}
                    if mod(y,N) not in Gmod:break
                else:raise AssertionError((N,R,center))
    print(f'PASS isolated native carrier periods through 41^3; raw midpoint product signs={raw}; opposite-source coincidence and moving-offset covariance={mixed}; nonwrapping directional exits={tested}; both central source dates; exact Gaussian integer phase powers.')

if __name__ == "__main__":
    main()
