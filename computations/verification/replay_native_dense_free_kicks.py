#!/usr/bin/env python3
"""Exact arithmetic and sparse bracket replay for the dense kick theorem.
The residue Lie lift and topological conclusion are analytic.
"""
from math import gcd


def require(c,label):
    if not c:
        raise RuntimeError(label)


def mul(a,b,q):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%q
                 for i in range(2) for j in range(2))


def mpow(a,m,q):
    r=(1,0,0,1)
    while m:
        if m&1:
            r=mul(r,a,q)
        a=mul(a,a,q)
        m//=2
    return r


def binom5(n,k):
    table=((1,), (1,1), (1,2,1), (1,3,3,1), (1,4,1,4,1))
    out=1
    while n or k:
        a,b=n%5,k%5
        if b>a:
            return 0
        out=out*table[a][b]%5
        n//=5;k//=5
    return out


def ad_power(F,k,N):
    out={}
    for (u,v),f in F.items():
        low=max(0,k-u); high=min(k,N-1-v)
        for a in range(low,high+1):
            b=binom5(k,a)
            if a%2: b=-b
            r,c=u-k+a,v+a
            out[r,c]=(out.get((r,c),0)+b*f)%5
    return {key:v for key,v in out.items() if v}


def bracket(X,Y):
    out={}
    for (i,j),x in X.items():
        for (u,v),y in Y.items():
            if j==u:out[i,v]=(out.get((i,v),0)+x*y)%5
            if v==i:out[u,j]=(out.get((u,j),0)-x*y)%5
    return {key:v for key,v in out.items() if v}


def main():
    C=(3,2,4,3)
    require(mpow(C,5,41**3)==tuple((a+41*b)%(41**3) for a,b in zip((1,0,0,1),(82,58,116,82))), 'C^5 quotient')
    require(pow(5,10,41)==40 and pow(5,4,41)==10 and pow(5,20,41**2)==288, 'order lift constants')
    require([pow(5,k,41) for k in (0,12,14,1)]==[1,16,31,5] and gcd(15,41)==1,'sparse Vandermonde progression')
    for n in range(2,17):
        N=41**n; j=5*41**(n-2)
        a,b,c,d=mpow(C,j,N)
        require(a==d==1 and b%(N//41)==c%(N//41)==0 and b and c, 'lower-rung label shift')
        labels=[(u,v) for u in range(-9,10) for v in (-1,0,1) if (c*u+v)%N==1]
        require(labels==[(0,1)],'unique raw shift-one axis')
        costs=[(3*((4*u+3*v)%N)+8*(v==-1),(u,v)) for u in range(-9,10) for v in (-1,0,1)
               if (4*u+3*v)%N]
        require(min(costs)==(9,(0,1)) and sum(x==9 for x,y in costs)==1,'unique consecutive shift-three valuation cost')
    costs=[(3*((4*u+3*v)%41)+8*(v==-1),(u,v)) for u in range(-9,10) for v in (-1,0,1)
           if (4*u+3*v)%41]
    require(min(costs)==(9,(0,1)) and sum(x==9 for x,y in costs)==1,'first-level consecutive shift valuation')
    for N in (41,41**2):
        k=N-4
        require(k%2==1 and k%5==2,'bracket parity')
        # Field-independent polynomial identity checked at every F5 triple at n=1,
        # and a representative nonzero subset on the actual first full level.
        vals=[(a,b,c) for a in range(1,5) for b in range(5) for c in range(1,5)]
        if N>41: vals=[(1,1,1),(1,2,3),(4,1,2),(4,4,4)]
        for f0,f1,f2 in vals:
            F={(N-3,0):f0,(N-2,1):f1,(N-1,2):f2}
            F={k:v for k,v in F.items() if v}
            H=ad_power(F,k,N)
            G=bracket(F,H)
            H2=ad_power(G,k,N)
            corner=bracket(F,H2)
            v=(f0*f2*(4*f1-k*(f0+f2)))%5
            require(corner==({(N-1,0):v} if v else {}),'corner bracket coefficient')
    print('PASS: 15 lower-rung levels, Frobenius progression, consecutive-cost and sparse double-bracket identities')


if __name__=='__main__':
    main()
