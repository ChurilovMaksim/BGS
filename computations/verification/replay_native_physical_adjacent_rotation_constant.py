#!/usr/bin/env python3
"""D8-D12 exact rational enclosure and finite Weyl controls.

No finite test establishes an Egorov estimate or the limiting argument.
"""
from fractions import Fraction as F
from itertools import product


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def enclosure():
    a, b = 1, 0
    q = F(1)
    err = F(1250, 5**50)
    for r in range(1, 51):
        a,b = 3*a+4*b, 2*a+3*b
        require(a*a-2*b*b == 1 and a+1 <= 2*b, "bare area reduction")
        q += F(1,b)
        err += 2*(F(1,10**67)+F(18*8**r,10**78))
    center = F("1.60057764229914422383586211494")
    require(err < F(1,10**29), "comparison plus cone tail")
    require(abs(q-center)+err < F(1,10**28), "physical enclosure")
    require(17**2 * 4 * 2 < 2500, "fixed-basis slicing constant")
    # ||(L-I)^-1||_2 <= ||(L-I)^-1||_F = sqrt(7/4).
    require(F(7,4) < F(3,2)**2 and F(3,2)/(1-F(3,2*10**70)) < 2,
            "lifted inverse Lipschitz bound")
    require(4/(4-F(1,10**68))-1 < F(1,10**67), "area density")
    print("PASS rational lag enclosure:", str(center), "radius 1e-28")


def J(v):
    return v[1],-v[0]


def T(v):
    return 3*v[0]+2*v[1],4*v[0]+3*v[1]


def minus(v,w):
    return v[0]-w[0],v[1]-w[1]


def plus(v,w):
    return v[0]+w[0],v[1]+w[1]


def sigma(v,w):
    return v[0]*w[1]-v[1]*w[0]


def alias(v,m,n):
    return n*(v[0]*m[1]+v[1]*m[0]+n*m[0]*m[1])


def moments(n):
    count = 0
    for v in product(range(n),repeat=2):
        for d in product(range(-1,2),repeat=2):
            for l in product(range(-2,3),repeat=2):
                k = J(l)
                # Fourier coefficient at E_v after conjugating E_d E_(v-d).
                label, phase = (0,0), 0
                for w in ((-k[0],-k[1]),d,minus(v,d),k):
                    phase -= sigma(label,w)
                    label = plus(label,w)
                target = 2*(l[0]*v[0]+l[1]*v[1])-sigma(d,v)
                require(label == v and phase == target, "D10 left coefficient")
                m = (l[0]-1,d[1]+1)
                lifted = plus(v,(n*m[0],n*m[1]))
                change = alias(minus(v,d),m,n)-alias(v,m,n)-sigma(d,minus(lifted,v))
                require(change%(2*n)==0, "D10 alias cancellation")
                # Bare Egorov trace mode T(d-Jl)+Jl vs d+(L^t-I)Jl.
                u = plus(T(minus(d,k)),k)
                LT_u = (3*u[0]-2*u[1], -4*u[0]+3*u[1])
                LT_k = (3*k[0]-2*k[1], -4*k[0]+3*k[1])
                require(LT_u == plus(minus(d,k),LT_k), "D11 mode sign")
                count += 1
    return count


def bare(n):
    """Exact finite overlap; not substituted for the physical limiting value."""
    R = (n-1)//2
    box = range(-R,R+1)
    # Complete the bare M* ordinary Weyl chirp over shifted lattice lifts.
    half, qtr, eighth = (pow(a,-1,n) for a in (2,4,8))
    def phase(k,l):
        return 2*(qtr*l*l-half*k*k)+n*k*l
    if n <= 49:
        for i,j,x in product(box,repeat=3):
            k,l = i+n,j-2*n
            y = x+l
            raw = 2*eighth*(3*x*x-2*x*y+3*y*y)-k*(2*x+l)
            shifted = x+half*l-k
            require((raw-phase(k,l)-2*half*shifted**2)%(2*n)==0,
                    "bare chirp and ordinary seam")
    a,b = 1,0
    tests = 0
    for _ in range(6):
        a,b = 3*a+4*b,2*a+3*b
        count = 0
        for x,y in product(box,repeat=2):
            X,Y = a*x+b*y,2*b*x+a*y
            require((phase(X,Y)-phase(x,y))%(2*n)==0,"T-invariant bare field")
            if max(abs(X),abs(Y))<=R:
                count += 1
        congruences = sum((u-a*y)%(2*b)==0 for u,y in product(box,repeat=2))
        require(count==congruences, "integer intersection geometry")
        require(abs(F(count-1,n*n)-F(1,2*b))<=F(n+1,n*n),
                "bare centered overlap area discrepancy")
        tests += n*n
    return tests


if __name__ == "__main__":
    enclosure()
    phases = sum(moments(n) for n in (3,5,7,9,15))
    labels = sum(bare(n) for n in (3,5,7,9,15,49,121,343))
    require((phases,labels)==(87525,810480), "coverage")
    print("PASS exact D10-D11 moments=%d; bare lag labels=%d" % (phases,labels))
