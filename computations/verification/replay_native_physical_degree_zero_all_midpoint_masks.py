#!/usr/bin/env python3
"""Exact finite C6-C8 arithmetic only; no Fourier/asymptotic inference."""
from functools import lru_cache
from itertools import product


@lru_cache(None)
def power(j):
    x,y = 1,0
    b = 1 if j>=0 else -1
    for _ in range(abs(j)):
        x,y = 3*x+2*b*y,4*b*x+3*y
    return x,y//2


def act(j,v):
    a,b = power(j)
    x,y = v
    return a*x+b*y,2*b*x+a*y


def J(v):
    return v[1],-v[0]


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def neg(x):
    return -x[0],-x[1]


def dot(x,y):
    return x[0]*y[0]+x[1]*y[1]


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def strip(x):
    # |x_1+x_2/sqrt(2)| <= 4
    a,b = x
    def le(u,v):
        return (u>=0 and (v<=0 or v*v<=2*u*u)) or (u<0 and v<0 and v*v>=2*u*u)
    return le(4-a,b) and le(4+a,-b)


def check(N,k):
    h = k//2
    pts = list(product(range(-3,4),repeat=2))
    labels = [J(act(h,p)) for p in pts]
    for i,r in enumerate(labels):
        for s in labels[:i]:
            require(max(map(abs,add(r,neg(s))))>k**8,"large separation")
    count = 0
    for j in (1,7,k//4):
        for p,r in zip(pts,labels):
            require(neg(act(-h,J(r)))==p,"character sign")
            seen = set()
            for n in product((-N//2+1,-1,0,1,N//2),repeat=2):
                y = add(act(-j,add(n,p)),neg(p))
                z = tuple((x+N//2)%N-N//2 for x in y)
                a = tuple((x-t)//N for x,t in zip(y,z))
                require(strip(a) and strip(act(-j,(a[0],-a[1]))),"both strip axes")
                require(z not in seen,"partial permutation")
                seen.add(z)
                # Reconstruct the exact integer lift with v=-T^(-j)(n+p).
                v = neg(act(-j,add(n,p)))
                lhs = add(act(k,v),neg(v))
                rhs = add(add((N*a[0],N*a[1]),add(z,p)),neg(act(k-j,add(n,p))))
                require(lhs==rhs,"shifted R3 equality")
                require(dot(r,act(h,J(n)))==dot(p,n),"midpoint duality")
                count += 1
    return count


if __name__=="__main__":
    print("PASS exact midpoint strip lifts=%d" % (check(343,516)+check(343,517)))
