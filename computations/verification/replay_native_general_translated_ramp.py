#!/usr/bin/env python3
"""U1-U4 exact finite checks for both signs of the real twist.

No scan establishes the contour bound, smallness threshold, or asymptotic law.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def apply(A,v):
    a,b,c,d = A
    x,y = v
    return a*x+b*y,c*x+d*y


def sub(v,w):
    return v[0]-w[0],v[1]-w[1]


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def J(v):
    return v[1],-v[0]


def kernel(L,Q,q):
    # Numerator in units 1/(2b).
    a,b,c,d = L
    return d*Q*Q-2*Q*q+a*q*q


def check(L,counts):
    a,b,c,d = L
    t = a+d
    T = (d,-c,-b,a)
    require(a*d-b*c==1 and t>2,"hyperbolic unimodular")
    require((a%2,b%2,c%2,d%2)==(1,0,0,1),"odd comb covariance")
    require(b!=0 and t>=4, "nonzero twist and log lambda > 1")
    counts["positive_b" if b>0 else "negative_b"] += 1
    counts["indefinite_or_singular_edges"] += int(a*d<=1)
    for Q,q,u,v in product(range(-1,2),repeat=4):
        X,Y = apply(L,(u,v))
        require(kernel(L,Q,q+u)+b*v*(2*q+u)
                == b*Y*(2*Q-X)+kernel(L,Q-X,q),"plane covariance")
        require((X*Y-u*v)%2==0,"integer lattice parity")
        require(J((X,Y))==apply(T,J((u,v))),"winding intertwiner")
        require(2*kernel(L,Q,q)+(a-d)*(Q*Q-q*q)
                == t*(Q*Q+q*q)-4*Q*q,"centered gauge")
        counts["kernel"] += 1
    # Positive Schur Gaussian with twice |b| times the exponent as variable.
    # (t+sqrt(t^2-4))*(t-sqrt(t^2-4))=4.
    require(t*t-(t*t-4)==4,"Gaussian completion")
    for x,y in product(range(-4,5),repeat=2):
        X,Y = (max(-2,min(2,z)) for z in (x,y))
        D = x*X+y*Y
        # 2|b| times real i*F on the sign(b) contour.
        s = 1 if b>0 else -1
        rotated = -abs(b)*(t*(x*s*X+y*s*Y)-2*(x*s*Y+y*s*X))//b
        require(rotated<=-(t-2)*D,"saturated sign and coercivity")
        counts["contour"] += 1
    for m in range(1,6):
        for x in product(range(-1,2),repeat=m):
            cyclic = sum(kernel(L,x[i-1],x[i]) for i in range(m))
            squares = sum(z*z for z in x)
            diff = sum((x[i]-x[i-1])**2 for i in range(m))
            require(cyclic==(t-2)*squares+diff,"signed cyclic Hessian")
            require((cyclic>0)==any(x),"definiteness incl periods 1 and 2")
            counts["cyclic"] += 1
    e1,e2 = (1,0),(0,1)
    p,q = e1,e2
    trace0,trace1 = 2,t
    lattice = {}
    for h in range(1,11):
        p,q = apply(T,p),apply(T,q)
        C,D = sub(p,e1),sub(q,e2)
        lattice[h] = (C,D)
        index = 2-trace1
        require(det(C,D)==index<0, "quotient order")
        for x,y in product(range(-2,3),repeat=2):
            if x==y==0:
                continue
            w = x*C[0]+y*D[0],x*C[1]+y*D[1]
            z = det((x,y),apply(T,(x,y)))
            require(z!=0 and det(w,apply(T,w))==index*z, "thin-strip spacing")
            counts["spacing"] += 1
        trace0,trace1 = trace1,t*trace1-trace0
    for k in range(3,11):
        H = (k-1)//2
        for x,y in product(range(-H,H+1),repeat=2):
            if not x or not y or x>=y:
                continue
            h = gcd(k,y-x)
            M = lattice[k]+lattice[y-x]
            require(gcd(*(abs(det(u,v)) for u in M for v in M))
                    ==abs(det(*lattice[h])), "compatibility lattice index")
            # Numerators in powers of lambda, gamma=H/k.
            require(h<=k//2 and min(abs(x),abs(y))+h<=H+Fraction(k,2)<k,
                    "overlap exponent")
            counts["overlap"] += 1


def main():
    counts = Counter()
    for a,d in product(range(-9,10,2),repeat=2):
        for b,c in product(range(-12,13,2),repeat=2):
            if a+d>2 and a*d-b*c==1:
                check((a,b,c,d),counts)
    require(counts["positive_b"]==counts["negative_b"]>10,"both twists")
    require(counts["indefinite_or_singular_edges"]>0,"nondefinite single edge")
    print("PASS exact general L",dict(sorted(counts.items())))


if __name__=="__main__":
    main()
