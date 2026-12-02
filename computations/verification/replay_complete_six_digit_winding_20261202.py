#!/usr/bin/env python3
"""Finite exact replay for the complete six-digit winding cover."""
from collections import deque
from fractions import Fraction as F
from itertools import product


def need(v, msg):
    if not v:
        raise ArithmeticError(msg)


def add(x,y,d):
    return tuple((a+b)%d for a,b in zip(x,y))


def bmul(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)


def power(m):
    a,b,c,d=1,0,0,1
    for _ in range(m):
        a,b,c,d=3*a+4*c,3*b+4*d,2*a+3*c,2*b+3*d
    return a,b,c,d


def residue_groups(m):
    a,b,c,d=power(m)
    mod=b*c-(a-1)*(d-1)
    # D_m^{-1} maps an integer generator to this numerator over mod.
    u=(1-d,c); v=(b,1-a)
    full={(0,0)}
    q=deque(full)
    while q:
        x=q.popleft()
        for w in (u,v):
            y=add(x,w,mod)
            if y not in full:
                full.add(y); q.append(y)
    need(len(full)==mod,"fixed group count")
    vectors=[v]
    for _ in range(m-1):
        p,q=vectors[-1]
        vectors.append(((3*p+4*q)%mod,(2*p+3*q)%mod))
    image={(0,0)}
    for w in vectors:
        image={add(x,(i*w[0],i*w[1]),mod) for x in image for i in range(-3,3)}
    g=2 if m%2 else 4
    need(len(image)*g==mod,"image index")
    cover=set()
    for r in range(g):
        part={add(x,(r*u[0],r*u[1]),mod) for x in image}
        need(not cover&part,"disjoint seeds")
        cover|=part
    need(cover==full,"complete cover")
    return mod


def energy(x, M):
    m=len(x)
    a=[[F(M[i][j]) for j in range(m)]+[F(x[i])] for i in range(m)]
    for i in range(m):
        d=a[i][i]; need(d>0,"positive pivot")
        a[i]=[u/d for u in a[i]]
        for k in range(m):
            if k!=i:
                g=a[k][i]
                a[k]=[u-g*v for u,v in zip(a[k],a[i])]
    return sum(u*a[i][-1] for i,u in enumerate(x))


def reduce(x,M):
    x=list(x); esum=energy(x,M); count=0
    while True:
        bad=next((i for i,a in enumerate(x) if a>2 or a< -3),None)
        if bad is None:
            return x,count
        d=-1 if x[bad]>0 else 1
        n=[a+d*M[i][bad] for i,a in enumerate(x)]
        new=energy(n,M)
        need(new==esum+6+2*d*x[bad],"quadratic carry cost")
        need((new,sum(n))<(esum,sum(x)),"descending carry")
        x=n; esum=new; count+=1


def main():
    labels=tests=steps=0
    for m in range(3,7):
        labels+=residue_groups(m)
        M=[[6 if i==j else -int((i-j)%m in (1,m-1)) for j in range(m)]
           for i in range(m)]
        for a,b,c in product(range(-7,8,2),repeat=3):
            x=[a,b,c]+[0]*(m-3)
            y,n=reduce(x,M)
            need(all(-3<=t<=2 for t in y),"return signed alphabet")
            steps+=n; tests+=1
    print(f"PASS {labels} direct periodic labels; {tests} carry inputs; {steps} exact descent steps.")


if __name__=="__main__":
    main()
