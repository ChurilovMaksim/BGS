#!/usr/bin/env python3
"""Finite exact Laurent and cyclic-mark guards for fixed-order action filters."""
from collections import Counter
from math import comb


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def conv(a, b):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] += x*y
    return out


def powers(a, n):
    p = [Counter({0:1})]
    for _ in range(n):
        p.append(conv(p[-1], a))
    return p


def filters():
    cases = full_moments = residue_moments = polynomial_tests = 0
    for K in range(2, 26):
        f = Counter({j:K-abs(j) for j in range(1-K, K)})
        g = Counter({0:K*K})
        g.subtract(f)
        fs, gs = powers(f, 15), powers(g, 15)
        for r in range(1, 9):
            d = 2*r-1
            Fden, Hden = K**(2*r), K**(2*d)
            phi = Counter({0:Fden})
            phi.subtract(gs[r])
            h = Counter()
            budget = 0
            for b in range(r, d+1):
                a = comb(d,b)
                budget += a*2**(d-b)
                for ell, coefficient in conv(fs[b], gs[d-b]).items():
                    h[ell] += a*coefficient
            require(sum(abs(a) for a in phi.values())<=Fden*(1+2**r),"full Fourier budget")
            require(all(phi[i]==phi[-i] and abs(i)<=r*(K-1) for i in phi),"scalar support/evenness")
            require(all(h[i]==h[-i] and abs(i)<=d*(K-1) for i in h),"residue support/evenness")
            for j in range(2*r):
                full = sum(ell**j*value for ell,value in phi.items())
                require(full==(Fden if j==0 else 0),"scalar Fourier moment")
                full_moments += 1
            for a in range(K):
                lane = {ell:v for ell,v in h.items() if ell%K==a}
                require(K*sum(abs(v) for v in lane.values())<=budget*Hden,"uniform absolute residue budget")
                for j in range(2*r):
                    scaled = K*sum(ell**j*v for ell,v in lane.items())
                    require(scaled==(Hden if j==0 else 0),"residue Fourier moment")
                    residue_moments += 1
                power = 2*r-1
                eig_proxy = K*sum((3-2*ell)**power*v for ell,v in lane.items())
                require(eig_proxy==Hden*3**power,"same-level polynomial cancellation")
                polynomial_tests += 1
            cases += 1
    return cases, full_moments, residue_moments, polynomial_tests


I = (1,0,0,1)
U = (0,-1,1,0)
marks = ((2,1,3,0),(1,4,1,2),(0,3,2,-1),(1,-2,1,3),(1,0,3,1))


def mul(x, y):
    a,b,c,d=x
    p,q,r,s=y
    return a*p+b*r,a*q+b*s,c*p+d*r,c*q+d*s


def power(n):
    v=I
    for _ in range(n%4):
        v=mul(v,U)
    return v


def tr(z):
    return z[0]+z[3]


def gaps(s, p):
    if p == 0:
        if s == 0:
            yield ()
        return
    for g in range(s+1):
        for other in gaps(s-g,p-1):
            yield (g,)+other


def cyclic_mark():
    n=0
    for p in range(1,6):
        for m in range(p,14):
            for s in range(m-p+1):
                for internal in gaps(s,p-1):
                    middle=marks[0]
                    for j,g in enumerate(internal):
                        middle=mul(mul(middle,power(g)),marks[j+1])
                    independent=mul(power(-s),middle)
                    target=tr(mul(power(m-p),independent))
                    for left in range(m-p-s+1):
                        right=m-p-s-left
                        original=tr(mul(mul(power(left),middle),power(right)))
                        require(original==target,"cyclic mark and exterior allocation")
                        n+=1
    return n


if __name__=="__main__":
    cases, full, residue, poly = filters()
    n=cyclic_mark()
    print(f"PASS exact profiles={cases}; full moments={full}; residue moments={residue}; polynomial lane tests={poly}")
    print(f"PASS exact noncommuting cyclic gap allocations={n}; both Fourier budgets checked")
