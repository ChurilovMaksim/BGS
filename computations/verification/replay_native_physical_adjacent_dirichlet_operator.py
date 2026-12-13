#!/usr/bin/env python3
"""Finite exact G1-G5 controls, not a proof of long-time asymptotics."""
from collections import Counter
from itertools import product
from math import gcd


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def advance(v, reverse=False):
    a,b = v
    t = -1 if reverse else 1
    return 3*a+2*t*b,4*t*a+3*b


def add(v,w):
    return v[0]+w[0],v[1]+w[1]


def sig(v,w):
    return v[0]*w[1]-v[1]*w[0]


def fold(v,n):
    r = n//2
    a,b = (v[0]+r)%n-r,(v[1]+r)%n-r
    i,j = (v[0]-a)//n,(v[1]-b)//n
    return (a,b),n*(a*j+b*i+n*i*j)


def lifted_paths(n):
    """Both sine monomials of each ordered reversed kick, prior to T^-1."""
    tests = 0
    k = 4*n
    for m in ((5*n+3)//4,(3*n)//2,7*n//4):
        require(5*k<=16*m<=7*k, "4N common-period range")
        for a,b in product(range(n),repeat=2):
            if a==b==0:
                continue
            v = y = fold((a,b),n)[0]
            direct = finite = 0
            for i in range(m):
                d = ((a+3*i)%5-2,(b+i)%3-1)
                for side in (-1,1):
                    raw = direct+side*sig(d,v)
                    local = finite+side*sig(d,y)
                    x = advance(add(v,d),True)
                    z,shift1 = fold(add(y,d),n)
                    h,shift2 = fold(advance(z,True),n)
                    out,shift = fold(x,n)
                    require(h==out and (raw+shift-local-shift1-shift2)%(2*n)==0,
                            "adjoint alias fold, either side of Lie product")
                    tests += 1
                    if side==(-1 if i%2 else 1):
                        keep = x,h,raw,local+shift1+shift2
                v,y,direct,finite = keep
    return tests


def dirichlet(n):
    """Use a bare modular adjoint permutation as an exact finite fixture."""
    labels = set(product(range(n),repeat=2))-{(0,0)}
    lengths = []
    while labels:
        v = start = min(labels)
        d = 0
        while True:
            labels.remove(v)
            v = tuple(x%n for x in advance(v))
            d += 1
            if v==start:
                break
        lengths.append(d)
    require(sum(lengths)==n*n-1, "traceless dimension")
    H = 7*n//4
    a,b = 1,0
    fixed = [n*n-1]
    for j in range(1,2*H+1):
        a,b = 3*a+4*b,2*a+3*b
        # T^j=[[a,b],[2b,a]]; Smith factors of T^j-I.
        d1 = gcd(a-1,b)
        d2 = (2*a-2)//d1
        require(d2%d1==0,"Smith divisibility")
        tr = gcd(d1,n)*gcd(d2,n)-1
        require(tr==sum(d for d in lengths if j%d==0), "G5 trace minus one")
        fixed.append(tr)
    square = 0
    for d in lengths:
        offsets = Counter(j%d for j in range(-H,H+1))
        require(all(offsets[j]==offsets[-j%d] for j in offsets),"self-adjoint sum")
        square += d*sum(m*m for m in offsets.values())
    require(square==sum((2*H+1-abs(j))*fixed[abs(j)] for j in range(-2*H,2*H+1)),
            "G1 Dirichlet Gram trace")
    return 2*H


if __name__=="__main__":
    paths = sum(map(lifted_paths,(3,5,7,9,15)))
    modes = sum(map(dirichlet,(3,5,7,9,15,21,25,27,49,121)))
    require(paths>30000 and modes>900,"coverage")
    print("PASS exact G1-G5 adjoint monomial folds=%d; traceless powers=%d"%(paths,modes))
