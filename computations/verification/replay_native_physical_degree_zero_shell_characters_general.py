#!/usr/bin/env python3
"""Exact raw-Weyl shell-character tests, split 7, inert 3 and mixed CRT.

For F=T^m use B_F=sum_x D(Fx) D(-x), a nonzero scalar multiple
of the implementer (intertwining by reindexing; the identity coefficient
is |ker(F-I)|). Test trace against each scaled shell projector directly.
No p-adic inverse or phase-vanishing formula is used in the test.
"""
from collections import Counter
from itertools import product
from math import gcd, lcm, prod


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def order(p,e):
    return 1 if e<=0 else (3 if p==7 else 4)*p**(e-1)


def shells(factors):
    # P_h is the raw average at valuation >= e-h. The scaled fresh
    # projector at level h has coefficient p^2 on that subgroup minus
    # one on the next; the terminal projector has only its positive part.
    for hs in product(*(range(e//2+1) for p,e in factors)):
        q,period,rank,den = 1,1,1,1
        edges = []
        for (p,e),h in zip(factors,hs):
            d = e-2*h
            fresh = int(d>=2)
            period = lcm(period,order(p,d-1))
            den *= p**(2*(h+fresh))
            q *= p**(e-h-fresh)
            rank *= p**d-(p**(d-2) if fresh else 0)
            if fresh:
                edges.append((p**(e-h),p*p))
        yield q,edges,period,rank,den


def trace_polynomial(n,a,b,q,edges):
    # F=[[a,b],[2b,a]]. Scaled trace divided by n, in Z[X]/(X^n-1).
    # D(Fx)D(-x) has exponent sigma(Fx,x)/2=b(y^2-2x^2)/2.
    # Only frequencies (F-I)x divisible by q survive. Solve the first
    # coordinate congruence by gcd, then test the second independently.
    g = gcd(b,q)
    step = q//g
    inv = pow(b//g,-1,step)
    half_b = b*pow(2,-1,n)
    poly = Counter()
    for x in range(n):
        rhs = (1-a)*x
        if rhs%g:
            continue
        for y in range((inv*(rhs//g))%step,n,step):
            v = 2*b*x+(a-1)*y
            if v%q:
                continue
            u = b*y-rhs
            coeff = 1
            for modulus,p2 in edges:
                coeff *= p2-1 if u%modulus==v%modulus==0 else -1
            poly[(half_b*(y*y-2*x*x))%n] += coeff
    return poly


def check(factors):
    n = prod(p**e for p,e in factors)
    period = lcm(*(order(p,e) for p,e in factors))
    families = list(shells(factors))
    require(sum(s[3] for s in families)==n,"shell rank partition")
    a,b = 1,0
    count = 0
    for m in range(period):
        require((a*a-2*b*b)%n==1,"symplectic")
        require(m==0 or (a,b)!=(1,0),"minimal order")
        for q,edges,r,rank,den in families:
            require(period%r==rank%r==0,"shell support divides rank and clock")
            if m and m%r==0:
                continue
            poly = trace_polynomial(n,a,b,q,edges)
            if m:
                require(not any(poly.values()),"coefficientwise character cancellation")
                count += 1
            else:
                require(poly=={0:n*rank*den},"projector normalization")
        a,b = (3*a+4*b)%n,(2*a+3*b)%n
    require((a,b)==(1,0),"scalar return")
    return count


if __name__=="__main__":
    cases = [[(p,e)] for p,max_e in [(3,5),(7,3)] for e in range(1,max_e+1)]
    cases += [[(3,i),(7,j)] for i,j in [(1,1),(2,1),(1,2),(2,2)]]
    print("PASS exact split/inert CRT dimensions=%d, forbidden shell clocks=%d"
          % (len(cases),sum(check(case) for case in cases)))


def mm(a,b,n=None):
    vals=tuple(a[2*i]*b[j]+a[2*i+1]*b[j+2] for i in range(2) for j in range(2))
    return vals if n is None else tuple(x%n for x in vals)


def ramified():
    base=(1,2,6,13)  # trace 14; discriminant 192 divisible by 3
    eye=(1,0,0,1)
    p=3
    a=base
    dp=1
    while tuple(x%p for x in a)!=eye:
        a=mm(a,base)
        dp+=1
        require(dp<=24,dp)
    det=(a[0]-1)*(a[3]-1)-a[1]*a[2]
    c=0
    while det and det%p==0:
        det//=p
        c+=1
    require(c>0 and det!=0,c)
    cases=0
    for e in range(2,7):
        n=p**e
        F=tuple(x%n for x in base)
        m=1
        while F!=eye:
            F=mm(F,base,n)
            m+=1
        period=m
        require(period % (p**max(0,e-c))==0,(e,period,c))
        for m in range(1,period):
            F=mm(F,base,n)
            a,b,c0,d=F
            for j in range(e//2):
                r=p**max(0,e-2*j-1-c)
                if m%r==0:
                    continue
                q=p**(e-j-1)
                dq=q*p
                g=gcd(b,q)
                step=q//g
                inv=pow(b//g,-1,step)
                half=pow(2,-1,n)
                poly=Counter()
                for x in range(n):
                    rhs=(1-a)*x
                    if rhs%g:
                        continue
                    for y in range((inv*(rhs//g))%step,n,step):
                        v=c0*x+(d-1)*y
                        if v%q:
                            continue
                        u=b*y-rhs
                        coeff=p*p-1 if u%dq==v%dq==0 else -1
                        poly[(half*(b*y*y-c0*x*x+(a-d)*x*y))%n]+=coeff
                require(not any(poly.values()),(e,j,m))
                cases+=1
    require(cases>1,cases)
    return cases


if __name__=="__main__":
    print(f"PASS exact ramified prime forbidden shell clocks={ramified()}")
