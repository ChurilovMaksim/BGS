#!/usr/bin/env python3
"""Exact finite tests for L2-L5; no stationary-phase or asymptotic inference."""
from itertools import product


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def flight(x,y,j=1):
    for _ in range(j):
        x,y = 3*x+2*y,4*x+3*y
    return x,y


def symbols(n):
    # All exponents in units of 1/(2n). Direct matrix entry of E_(a,b)
    # at row x has exponent a*(2*x+b), column x+b.
    q = 2*n
    def bare(x,y):
        return -2*pow(8,-1,n)*(3*x*x-2*x*y+3*y*y)
    labels = list(product(range(q),repeat=2))
    marks = [(0,0),(1,0),(0,-1),(-1,1),(n//2,1-n//2)]
    checks = 0
    for a,b in marks:
        c,d = flight(a,b)
        for x,y in product(range(n),repeat=2):
            require((bare(x,y-b)+a*(2*y-b)-c*(2*x+d)-bare(x+d,y))%q==0,
                    "literal M E = E_T M")
        for x,y in labels:
            require(a*b+x*(2*b+y)-(a+x)*(b+y)==x*b-y*a,
                    "left product = shift by Jd/(2n)")
        for j in (0,1,7):
            for h,k in labels:
                u,v = flight(h,k,j)
                # Compare E_(x,y)^* E_(u,v) E_(a,b) with marked L4.
                # All four supported first modes on the 2n grid.
                support = set()
                for r,s in product(range(2),repeat=2):
                    x,y = (u+a-n*r)%q,(v+b-n*s)%q
                    support.add((x,y))
                    direct = x*y+u*(v-2*y)+a*(b+2*v-2*y)
                    dft = n*(n*r*s+x*s-y*r)-(u*b-v*a)
                    require((direct-dft)%q==0,"marked 2n fold phase")
                    checks += 1
                require(support=={(x,y) for x in range((u+a)%n,q,n)
                                  for y in range((v+b)%n,q,n)},
                        "exact trace support")
    return checks


def reduce_at_root(a):
    # Phi_3 and Phi_(21*7^r)(X)=Phi_21(X^(7^r)).
    t = len(a)
    if t==3:
        p = [1,1,1]
    else:
        step = t//21
        p = [0]*(12*step+1)
        p[::step] = [1,-1,0,1,-1,0,1,0,-1,1,0,-1,1]
    b = a[:]
    for i in range(t-len(p),-1,-1):
        lead = b[i+len(p)-1]
        for j,z in enumerate(p):
            b[i+j] -= lead*z
    return b


def block_test(n,u,t,shore,period,seeds):
    # Integer test matrix D, not a physical kick. Use simultaneous orbits
    # to compute the commutant projection of C_r D C_r without eigenvectors.
    def D(x,y):
        return (17*x+31*y+2*x*y)%11-5
    powers = [pow(u,j,n) for j in range(t)]
    # f_m = Tr(M^(-m) D C_r) for the phase-free permutation.
    f = [sum(D((a*y)%n,y) for y in shore) for a in powers]
    norm = sum(x*x for x in f)
    comm = (t//period)*sum(sum(D((a*x)%n,(a*y)%n) for a in powers[:period])**2
                           for x in seeds for y in shore)
    require(norm<=2*comm,"shell trace versus projected block norm")
    corr = [sum(f[j]*f[(j+h)%t] for j in range(t)) for h in range(t)]
    total = [0]*t
    for l in range(t):
        poly = [0]*t
        for h,z in enumerate(corr):
            poly[(l*h)%t] += z
        if l*period%t:
            require(not any(reduce_at_root(poly)),"absent spectral block")
        total = [x+y for x,y in zip(total,poly)]
    total[0] -= t*norm
    require(not any(reduce_at_root(total)),"exact clock Parseval")


def shells():
    root = 3
    tests = 0
    for k in range(1,7):
        n = 7**k
        t = 3*n//7
        root = next(r for r in range(root,n,n//7) if (r*r-2)%n==0)
        u = (3+2*root)%n
        scale = pow(-2*root,-1,n)
        for x,y,w in [(1,root,u),(scale,-scale*root,pow(u,-1,n))]:
            a,b = flight(x,y)
            require((a-w*x)%n==0 and (b-w*y)%n==0,"split basis")
        for r in range(k+1):
            b = 7**r
            shore = [x for x in range(0,n,b) if r==k or x%(7*b)]
            period = 1 if r==k else t//b
            require(len(shore)==period*(1 if r==k else 2),"shell size")
            seeds = []
            remaining = set(shore)
            while remaining:
                x = min(remaining)
                seeds.append(x)
                y = x
                for _ in range(period):
                    remaining.remove(y)
                    y = u*y%n
                require(y==x,"permutation cycle")
            # n times the finite Fourier coefficients of the subgroup
            # indicator difference. The ordinary-half sign preserves l1.
            row = [n//b if m%(n//b)==0 else 0 for m in range(n)]
            if r<k:
                for m in range(0,n,n//(7*b)):
                    row[m] -= n//(7*b)
            require(sum(map(abs,row))==(n if r==k else 12*n//7)
                    and row[0]==len(shore),"valuation Weyl mass")
            if k<=3:
                block_test(n,u,t,shore,period,seeds)
                tests += 1
    return tests


if __name__=="__main__":
    count = sum(symbols(n) for n in (3,5,7,9,15,49))
    print("PASS exact marked 2N phases=%d, shells through 7^6, Parseval blocks=%d"
          % (count,shells()))
