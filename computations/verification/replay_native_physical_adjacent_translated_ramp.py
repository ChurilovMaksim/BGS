#!/usr/bin/env python3
"""R1-R8 finite integer controls. No finite replay proves the asymptotics."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def plus(v,w):
    return v[0]+w[0],v[1]+w[1]


def minus(v,w):
    return v[0]-w[0],v[1]-w[1]


def scale(a,v):
    return a*v[0],a*v[1]


def sig(v,w):
    return v[0]*w[1]-v[1]*w[0]


def J(v):
    return v[1],-v[0]


def L(v):
    return 3*v[0]-4*v[1],-2*v[0]+3*v[1]


def T(v,j=1):
    for _ in range(abs(j)):
        s = 1 if j>0 else -1
        v = 3*v[0]+2*s*v[1],4*s*v[0]+3*v[1]
    return v


def center(v,n):
    r = n//2
    return (v[0]+r)%n-r,(v[1]+r)%n-r


def alias(v,w,n):
    # Exponent in turns divided by 2N.
    return n*(v[0]*w[1]+v[1]*w[0]+n*w[0]*w[1])


def quotient(v,n):
    require(v[0]%n==v[1]%n==0, "integer winding")
    return v[0]//n,v[1]//n


def flight(n,k,j,v,a,b):
    # One ordered Lie shift at each flight. Each shifting sine acquires
    # precisely the exponent -sigma(d,current) on an N-multiple rebase.
    label = v
    phase = 0
    for i in range(1,k+1):
        label = T(label)
        d = (i%3-1, (i+1)%3-1)
        phase -= sig(d,label)
        label = plus(label,d)
        if i==j:
            phase -= sig(a,label)
            label = plus(a,label)
    if b is None:
        b = center(minus(label,v),n)
    phase -= sig(label,scale(-1,b))
    w = quotient(minus(minus(label,b),v),n)
    return w,b,(phase+alias(v,w,n))%(2*n)


def word_checks():
    count = 0
    for n in (3,5,7,9,15):
        for k in (3,5,6,8):
            for j in range(1,(k+1)//2):
                for v in product(range(n),repeat=2):
                    a = center((v[1]+j,2*v[0]-k),n)
                    w,b,s = flight(n,k,j,v,a,None)
                    l = (v[0]-2,v[1]+1)
                    wp,_,sp = flight(n,k,j,plus(v,scale(n,l)),a,b)
                    require(wp==plus(w,minus(T(l,k),l)) and s==sp, "R3 rebase")
                    require(J(L(v))==T(J(v)), "winding conjugacy")
                    require(alias(minus(scale(-1,b),scale(n,w)),w,n)%(2*n)
                            ==alias(b,w,n)%(2*n),"R5 surviving sign")
                    count += 1
    return count


def leq(a,b):
    # a+b*sqrt(2) <= 0, including equality, in exact arithmetic.
    if b==0:
        return a<=0
    return (a<0 and a*a>=2*b*b) if b>0 else (a<=0 or a*a<=2*b*b)


def pell(j):
    a,b = T((0,1),j)
    return b,a  # lambda^j=b+a*sqrt(2)


def strip_member(w,j):
    x,y = w
    a,b = pell(j)
    return all(leq(2*s*x-8,s*y) and leq(2*s*x-8*a,-s*y-8*b)
               for s in (-1,1))


def bare_fold():
    count = 0
    for n in (3,5,7,9,15,49):
        def phase(v):
            x,y = v
            # Bare M* coefficients, up to one common scalar.
            return n*x*y+2*(pow(4,-1,n)*y*y-pow(2,-1,n)*x*x)
        for j in range(1,8):
            subtotal = 0
            for b in product(range(n),repeat=2):
                v = center(b,n)
                if v==(0,0):
                    continue
                lifted = T(v,-j)
                d = center(lifted,n)
                w = quotient(minus(lifted,d),n)
                require(strip_member(w,j), "backward strip")
                require((phase(v)-phase(d)-alias(d,w,n))%(2*n)==0, "R6 fold")
                require(T(plus(d,scale(n,w)),j)==v, "backward lift")
                subtotal += 1
            require(subtotal==n*n-1, "centered bare normalized numerator")
            count += subtotal
    return count


def strip(j):
    a,_ = pell(j)
    # |x| <= 2+2 lambda^j <= 2+4a; |y+sqrt(2)x| <= 4 sqrt(2).
    out = []
    for x in range(-2-4*a,3+4*a):
        y0 = (-1 if x>0 else 1)*isqrt(2*x*x)
        out.extend((x,y) for y in range(y0-8,y0+9) if strip_member((x,y),j))
    return out


def key(v,d):
    a,b = pell(d)
    det = 2*a-2
    x,y = v
    # adj(T^d-I) v modulo absolute determinant.
    return ((a-1)*x-b*y)%det,(-2*b*x+(a-1)*y)%det


def quotient_checks():
    lists = {j:strip(j) for j in range(1,4)}
    for j in range(1,4):
        lists[-j] = [scale(-1,T(w,j)) for w in lists[j]]
    checks = overlaps = 0
    for k in range(4,9):
        lags = [j for j in lists if 2*abs(j)<k]
        for j in lags:
            keys = {key(v,k) for v in lists[j]}
            require(len(keys)==len(lists[j]), "distinct full representatives")
            require((0,0) in keys, "zero offset")
            checks += len(keys)
        for j,l in product(lags, repeat=2):
            if j>=l:
                continue
            d = gcd(k,l-j)
            c = Counter(key(v,d) for v in lists[j])
            h = Counter(key(v,d) for v in lists[l])
            a,_ = pell(d)
            require(sum(c[z]*h[z] for z in c)>0, "shared zero winding")
            # Spacing: |u*s| >= (lambda^d+lambda^-d-2)/2 = a-1.
            for lag,f in ((j,c),(l,h)):
                A,_ = pell(abs(lag))
                require((max(f.values())-1)*(a-1)<=128*A, "R7 thin-strip bound")
            # Explicit quotient kernel/image test by generators on finite labels.
            u = T((1,0),l-j)
            v = T((0,1),l-j)
            cols = [minus(u,(1,0)),minus(v,(0,1)),
                    minus(T((1,0),k),(1,0)),minus(T((0,1),k),(0,1))]
            require(gcd(*(abs(sig(x,y)) for x in cols for y in cols))==2*a-2,
                    "gcd image index")
            require(all(key(x,d)==(0,0) for x in cols), "gcd compatibility")
            overlaps += 1
    return checks,overlaps


def margins():
    # log 5 < log lambda < log 6 < 2; log 10 > 2.
    require(22*F(1,2)-16*11*F(1,100)>8, "long cap")
    require(75*F(1,100)*2>1, "summed far tail")
    require(F(1,10**50)>F(2,10**68), "gap versus physical modulus")
    require(9*F(1,5)+1<3 and F(1,5)*F(5,4)+2<4, "strip margin")


if __name__=="__main__":
    margins()
    words = word_checks()
    labels = bare_fold()
    reps,pairs = quotient_checks()
    require(words>3000 and labels>19000 and reps>10000 and pairs>20, "coverage")
    print("PASS exact R3 rebases=%d R6 centered folds=%d strip reps=%d lag pairs=%d"
          % (words,labels,reps,pairs))
