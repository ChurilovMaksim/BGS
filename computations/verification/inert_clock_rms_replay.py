#!/usr/bin/env python3
"""Exact Pocklington, quadratic-torus, and clock displacement certificate."""

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from math import gcd, isqrt, prod

P = 1999999999999999999999999999999999999999784341
Q = 999999999999999999999999999999999999999892171
FACTORS = {
    Q: {2:1, 3:2, 5:1, 1061:1, 1249:1, 10103:1, 829906785131397669408675423207139:1},
    829906785131397669408675423207139: {2:1, 3:1, 7:1, 56053:1, 352517891286307121494994713:1},
    352517891286307121494994713: {2:3, 3:1, 14688245470262796728958113:1},
    14688245470262796728958113: {2:5, 11:1, 17:2, 479:1, 5021:1, 1164173:1, 51568697:1},
}

def check(test, why):
    if not test:
        raise ArithmeticError(why)


def certify(p):
    if p < 10**8:
        check(p >= 2 and all(p % d for d in range(2,isqrt(p)+1)),
              ("trial division",p))
        return 1
    factors = FACTORS[p]
    known = prod(q**e for q,e in factors.items())
    check((p-1)%known == 0 and known**2 > p, ("Pocklington coverage",p))
    count = 1
    for q in factors:
        count += certify(q)
        witness = next((a for a in range(2,100)
            if pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//q,p)-1,p)==1), None)
        check(witness is not None, ("Pocklington witness",p,q))
    return count


def mul(u,v):
    a,b=u
    c,d=v
    return (a*c+2*b*d)%P, (a*d+b*c)%P


def power(u,n):
    z=(1,0)
    while n:
        if n&1: z=mul(z,u)
        u=mul(u,u)
        n//=2
    return z



def proof():
    check(P == 2*Q-1 and P%8==5, "inert candidate")
    nodes=certify(Q)
    check(power((3,2),Q)==(P-1,0), "quadratic torus order and primality")
    root=Path(__file__).resolve().with_name("even_pell_return_certificate.py")
    ordinary=run_path(str(root))["literal_coefficients"]()
    coeff={(l,k):((-1 if l*k%2 else 1)*a,(-1 if l*k%2 else 1)*b)
           for (l,k),(a,b) in ordinary.items()}
    gA,gG=defaultdict(int),defaultdict(int)
    for (l,k),(a,b) in coeff.items():
        q=l*l-2*k*k
        gA[q]+=a
        if l>0 or l==0 and k>0: gG[q]+=abs(a)+2*abs(b)
    check(len(coeff)==32 and len(gA)==len(gG)==12,"literal support")
    check(all(abs(l)<=1 and abs(k)<=9 for l,k in coeff), "literal coordinate bounds")
    check(0 not in gA and max(gA)-min(gA)==163, "distinct nonzero conic norms")
    check(sum(abs(a)+abs(b) for a,b in coeff.values())==4744,"coefficient mass")
    for lhs,rhs in [(sum(a*a+b*b for a,b in coeff.values()),F(".65")),
                    (sum(a*a for a in gA.values()),F(".909")),
                    (sum(a*a for a in gG.values()),F(".457"))]:
        check(F(lhs,4000**2)<rhs**2,"conic norm")
    C=F(6,5); n=P+1
    check(2*12**2*C**4<25**2 and 2*12**2*C**2<415,"collision estimates")
    check((2*C*F(".909"))**2<9*n,"commutator estimate")
    t=F(P,10**80)
    lo=isqrt(n); hi=lo+1
    check(lo*lo<=n<hi*hi and F("3.464")**2<12,"sqrt enclosure")
    L=n*t*F(".909")/lo+n*t*t*(F(".65")*F(".457")*hi/F("3.464")+F(443,2))
    check(L<F(".00308") and P*(L/n)**2/16<F(1,10**8),"physical chord")
    check(2*F("3.14159")-F(22,7)**3/F(3*10**8)>F("6.283"),"short sine")
    check(L/F("6.283")<F(".000491"),"physical RMS")
    print(f"{nodes} primality-certificate nodes; L < {float(L):.12f}; RMS < {float(L/F('6.283')):.12f}")

def uniform_terminal_bounds():
    """Only the rational constants in the parameterized corollary."""
    p0=10**16
    q=1+F(1,10**6)
    root12=F("3.464")
    check(q>1+F(1,p0) and root12**2<12, "uniform root enclosures")
    d=(F(".909")*q*F(1,10**4)
       +F(".65")*F(".457")*q*q/root12
       +F(443,2)*q*F(1,10**8))/4
    check(d<F(".02147"), "uniform RMS")
    root_w=F(".085908")
    check(root_w**2>F(".00738002")+F(5,p0), "uniform bare root")
    deficit=(root_w+F("2.67")*F(".02147"))**2-(F(".0206229")-F(5,p0))
    check(deficit<-F(".0001"), "uniform band-two deficit")
    check((-F(".0002")+F(4,10**9))/25<-F("0.00000799"), "uniform clipped deficit")


if __name__ == "__main__":
    proof()
    uniform_terminal_bounds()
