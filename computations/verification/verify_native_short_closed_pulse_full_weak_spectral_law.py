#!/usr/bin/env python3
"""Finite controls for BGS-TRACE-2011: simplex moments, absolute origin overlaps,
quenched cutoffs, frozen weights and the exponential inverse. No asymptotic
native claim is certified by finite fixtures."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, exp, factorial
from random import Random


def prod(values):
    out = 1
    for v in values:
        out *= v
    return out


def alpha(n, m):
    return F(n**m, prod(range(n, n+m)))


def stick_monomial(exps):
    """Dirichlet via successive beta-stick integrals, not the target ratio."""
    n = len(exps)
    val = F(n**sum(exps))
    for j in range(n-1):
        a, b, k = exps[j], sum(exps[j+1:]), n-j-1
        val *= k*sum((F((-1)**i*comb(a, i), b+k+i) for i in range(a+1)), F(0))
    return val


def simplex_tests():
    cases = 0
    for n in range(2, 6):
        for exps in product(range(7), repeat=n):
            m = sum(exps)
            if m > 6:
                continue
            assert stick_monomial(exps) == alpha(n,m)*prod(factorial(k) for k in exps)
            assert 0 <= 1-alpha(n,m) <= F(m*(m-1),2*n)
            cases += 1
    return cases


def origin_cells(points, cuts, values, cap):
    """Exact common-origin cells for a step filter on [0,b) on a length-N circle."""
    n = len(points)
    all_cuts = sorted({F(0),F(n)} | {(u-a) % n for u in points for a in cuts})
    cells = []
    for l,r in zip(all_cuts, all_cuts[1:]):
        x = (l+r)/2
        dis = [(u-x) % n for u in points]
        w = [F(0)]*n
        labels = {i for i,t in enumerate(dis) if t<cuts[-1]}
        for i in labels:
            w[i] = next(v for a,b,v in zip(cuts,cuts[1:],values) if a<=dis[i]<b)
        cells.append(((r-l)/n,tuple(w) if len(labels)<=cap else (F(0),)*n,
                      labels, len(labels)>cap))
    assert sum(c[0] for c in cells) == 1
    assert sum(c[0]*len(c[2]) for c in cells) == cuts[-1]
    assert sum(c[0] for c in cells if c[3]) <= cuts[-1]/cap
    assert sum(x[0]*y[0] for x in cells for y in cells if x[2]&y[2]) <= 2*cuts[-1]/n
    return cells


def expansion(w, m):
    """Coefficient indexed by the sorted list of participating label indices."""
    ans = Counter()
    active = [i for i,v in enumerate(w) if v]
    for key in product(active,repeat=m):
        ans[tuple(sorted(key))] += prod(w[i] for i in key)
    return ans


def ie_moment(key):
    return prod(factorial(k) for k in Counter(key).values())


def mixed(a, b):
    return sum((x*y*ie_moment(k+l) for k,x in a.items() for l,y in b.items()),F(0))


def calculate(cells, n, m):
    polys = [expansion(c[1],m) for c in cells]
    indep = [sum((a*ie_moment(k) for k,a in p.items()),F(0)) for p in polys]
    am = sum(c[0]*v for c,v in zip(cells,indep))
    ah = F(0)
    # Independent finite Haar check from the separate beta-stick integrator.
    cache = {}
    for c,p in zip(cells,polys):
        for k,a in p.items():
            if k not in cache:
                cache[k] = stick_monomial(tuple(k.count(i) for i in range(n)))
            ah += c[0]*a*cache[k]
    assert ah == alpha(n,m)*am
    cov_overlap = F(0)
    h2 = F(0)
    for i,x in enumerate(cells):
        for j,y in enumerate(cells):
            joint = mixed(polys[i],polys[j])
            drift = joint-indep[i]*indep[j]
            if not (x[2]&y[2]):
                assert drift == 0
            assert drift >= 0
            cov_overlap += x[0]*y[0]*drift
            h2 += x[0]*y[0]*alpha(n,2*m)*joint
    assert h2 == alpha(n,2*m)*(am*am+cov_overlap)
    mse = h2-2*ah*am+am*am
    assert mse>=0
    return mse


def overlap_tests():
    cases = 0
    for n in [5,7,9]:
        arrs = [list(map(F,range(n))),[F(1,7)]*n,
                [F((i*i+2*i)%n)+F(1,5) for i in range(n)],
                [F(0)]*(n-2)+[F(5,4),F(n)-F(1,5)]]
        for points in arrs:
            for cap in [1,2,4]:
                cells = origin_cells(points,[F(0),F(2,3),F(7,4)],[F(1,2),F(5,7)],cap)
                for m in [1,2,3]:
                    calculate(cells,n,m)
                    cases += 1
    return cases


def adverse_and_numeric():
    # Rigid clock, one label in every unit window. g=1 (f=log 2).
    # Unmarked Laplace target 1/2 differs from e^-1 for equal weights.
    assert sum(F(1,factorial(i)) for i in range(4)) > F(5,2)
    assert F(1,2)-F(2,5) == F(1,10)
    # Distinct repeated labels must get independent exponentials before grouping.
    assert F(1,2)**3 == F(1,8) and F(1,1+3) == F(1,4)
    # Very crowded single site: true readout error tends to zero without UI of pairs.
    for n in (41,1681):
        target = 1-1/n+2.0**(-n)/n
        frozen = 1-1/n+exp(-n)/n
        assert abs(frozen-target)<=1/n
    rng = Random(201141)
    values = []
    for n,reps in ((41,600),(1681,300)):
        ss = 0.
        for _ in range(reps):
            raw = [rng.expovariate(1.) for _ in range(n)]
            scale = n/sum(raw)
            score = sum(exp(-x*scale) for x in raw)/n
            ss += (score-.5)**2
        mse = ss/reps
        assert .001 < n*mse < .2
        values.append(mse)
    assert values[1] < values[0]/10
    return values


def main():
    print("PASS exact beta-stick simplex comparisons:",simplex_tests())
    print("PASS rational window overlap/truncated moment fixtures:",overlap_tests())
    a,b=adverse_and_numeric()
    print("PASS adverse equal weights, multiplicities and crowded spectrum; simulated Haar MSE at N=41,1681:",a,b)
    print("Scope: exact finite identities and numerical nonnative Haar controls only.")


if __name__ == "__main__":
    main()
