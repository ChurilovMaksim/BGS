#!/usr/bin/env python3
"""Exact finite controls: canonical bare calibration and congruence period."""
from fractions import Fraction as F
from math import gcd


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def weight_ratio(m, n):
    t = F(m, n)
    return 16 * max(F(0), 1-4*abs(t-F(3, 2)))**2


def valuation(a, p):
    s = 0
    while a and a % p == 0:
        a //= p
        s += 1
    return s


def shell_sum(u):
    r = (u+6)//12
    return 32*(r-F(12*r*r,u)+F(12*r*(4*r*r-1),u*u))


def bare_compressed(e):
    n = 7**e
    total = shell_sum(7)
    for r in range(1, e):
        total += F(shell_sum(7**(r+1))-shell_sum(7**r), 7**(2*r))
    # Clocks not divisible by three have one bare fixed Weyl label.
    # Their exact arithmetic sum is tested separately in direct comparison.
    return total


def matpow(k, n):
    x = (1, 0, 0, 1)
    y = (3 % n, 4 % n, 2 % n, 3 % n)
    def mul(a,b):
        return tuple((a[2*r]*b[c]+a[2*r+1]*b[c+2]) % n
                     for r in range(2) for c in range(2))
    while k:
        if k & 1:
            x = mul(x,y)
        y = mul(y,y)
        k //= 2
    return x


def main():
    clocks = 0
    for e in range(1, 6):
        n = 7**e
        t = F(0)
        for m in range((5*n+3)//4, 7*n//4+1):
            if m%3 == 0:
                t += weight_ratio(m,n)*F(7**(2*min(e,1+valuation(m//3,7))),n*n)
            # Exact order of bare S is independent of eigenphase conventions.
            x = matpow(m,n)
            entry_gcd = gcd(gcd(gcd(gcd(n,x[0]-1),x[1]),x[2]),x[3]-1)
            require(entry_gcd == (7**min(e,1+valuation(m//3,7)) if m%3 == 0 else 1),
                    (e,m,entry_gcd))
            clocks += 1
        require(t == bare_compressed(e), (e,t,bare_compressed(e)))
    limit = (1-F(1,49))*(F(56,9)/(1-F(1,7))-F(32,7)/(1-F(1,343))
                           +(-440+F(280,7**4))/(441*(1-F(1,7**8))))
    require(limit == F(187432,114095), limit)
    for e in (5, 10, 20, 40, 100):
        require(abs(bare_compressed(e)-limit) <= F(7,7**e), e)
    period_tests = 0
    for n,period in ((81,108),(125,150),(343,147),(441,84),(735,420)):
        # Test all powers in a fixed range rather than rely on the period annotation;
        # use asymmetric coordinate fixtures and the exact modular order implication.
        for j in range(1,2*period+1):
            a,b,c,d = matpow(j,n)
            for x in range(-10,11):
                for y in range(-9,10):
                    if (x==0 and y==0 or (a*x+b*y-x)%n or (c*x+d*y-y)%n):
                        continue
                    det = x*(2*x+3*y)-y*(3*x+4*y)
                    require(det != 0, (x,y))
                    q = n//gcd(n,det)
                    require((a-1)%q==0 and b%q==0 and c%q==0 and (d-1)%q==0,
                            (n,j,x,y,q))
                    period_tests += 1
    require(period_tests > 50, period_tests)
    print(f"PASS exact bare calibration {limit}, {clocks} clocks, {period_tests} marked orders")


if __name__ == "__main__":
    main()
