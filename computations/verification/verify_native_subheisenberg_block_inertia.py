#!/usr/bin/env python3
"""Exact finite filter, Hermitian compression, inertia, and adverse checks.
Complex pairs, Laurent coefficients, congruences, and voids use Fraction.
No simulation of an asymptotic native design or sine-process evaluation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import comb, prod


def ca(z, w):
    return z[0] + w[0], z[1] + w[1]


def cm(z, w):
    return z[0] * w[0] - z[1] * w[1], z[1] * w[0] + z[0] * w[1]


def scale(x, z):
    return x*z[0], x*z[1]


def power(z, m):
    if m < 0:
        assert z[0]**2 + z[1]**2 == 1
        return power((z[0], -z[1]), -m)
    out = (F(1), F(0))
    for _ in range(m):
        out = cm(out, z)
    return out


def conv(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            c[i+j] = c.get(i+j, 0) + x*y
    return c


def poly(n, l, s, cutoff):
    fejer = {i: F(l-abs(i), l*l) for i in range(-l+1, l)}
    a = {0: F(1)}
    for _ in range(s):
        a = conv(a, fejer)
    assert sum(a.values()) == 1 and min(a.values()) > 0
    a = conv(a, {-1: F(n*n, 2), 0: -n*n*cutoff, 1: F(n*n, 2)})
    assert max(map(abs, a)) == s*(l-1)+1
    assert sum(map(abs, a.values())) <= 2*n*n
    return a


def symbol(n, l, s, t, z):
    g = (F(0), F(0))
    for j in range(l):
        g = ca(g, power(z, j))
    return n*n*(z[0]-t)*(F(1,l*l)*(g[0]*g[0]+g[1]*g[1]))**s


def inertia(mat):
    """Exact symmetric congruence; counts positive/negative/zero eigenvalues."""
    a = [row[:] for row in mat]
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    pos = neg = null = 0
    while a:
        n = len(a)
        pivot = next((i for i in range(n) if a[i][i]), None)
        if pivot is not None:
            p = a[pivot][pivot]
            pos += p > 0
            neg += p < 0
            ids = [i for i in range(n) if i != pivot]
            a = [[a[i][j]-a[i][pivot]*a[pivot][j]/p for j in ids] for i in ids]
        else:
            e = next(((i,j) for i in range(n) for j in range(i) if a[i][j]), None)
            if e is None:
                null += n
                break
            i, j = e
            p = a[i][j]
            ids = [h for h in range(n) if h not in e]
            a = [[a[u][v]-(a[u][i]*a[j][v]+a[u][j]*a[i][v])/p
                  for v in ids] for u in ids]
            pos += 1
            neg += 1
    return pos, neg, null


def case(q, l, s, cap):
    # First r Walsh columns give an exact isometry S/sqrt(n).
    n, r = 8, 7
    z = [(F(1),F(0)), (F(24,25),F(7,25)), (F(24,25),F(7,25)), (F(4,5),F(3,5))][:q]
    z += [(F(-3,5),F(4,5)) if i % 2 else (F(-4,5),F(-3,5)) for i in range(n-len(z))]
    step = F(17,20)
    signs = [[(-1)**((i & j).bit_count()) for j in range(r)] for i in range(n)]
    assert all(sum(signs[i][j]*signs[i][k] for i in range(n)) == n*(j==k)
               for j in range(r) for k in range(r))
    c = poly(n,l,s,step)
    vals = [symbol(n,l,s,step,u) for u in z]
    # Compare independently assembled signed matrix from the actual finite returns.
    phases = {(i,m): power(z[i],m) for i in range(n) for m in c}
    h = []
    for j in range(r):
        row = []
        for k in range(r):
            entry = (F(0),F(0))
            for m, coeff in c.items():
                g = (F(0), F(0))
                for i in range(n):
                    g = ca(g, scale(F(signs[i][j]*signs[i][k],n), phases[i,m]))
                entry = ca(entry, scale(F(n,r)*coeff, g))
            assert entry == (sum(vals[i]*signs[i][j]*signs[i][k] for i in range(n))/r, 0)
            row.append(entry[0])
        h.append(row)
    # Gershgorin condition on the complete near Gram and conservative tail.
    gramoff = max(sum(abs(F(sum(signs[i][k]*signs[j][k] for k in range(r)),r))
                      for j in range(q) if j != i) for i in range(q))
    assert gramoff <= F(1,2)
    positive = [v for i,v in enumerate(vals) if i < q and z[i][0] > step]
    tail = F(n,r)*max(abs(v) for v in vals[q:])
    assert min(positive)*(1-gramoff)-tail > F(1,n)+cap
    assert cap < F(1,n)
    for noise in (-cap, F(0), cap):
        b = [[h[i][j]+(noise-F(1,n))*(i==j) for j in range(r)] for i in range(r)]
        assert inertia(b)[0] == len(positive)
    return 3


def void_mass(r, L, offsets):
    n = r*L
    xs = sorted(r*k+x for k in range(L) for x in offsets)
    gaps = [b-a for a,b in zip(xs, xs[1:]+[xs[0]+n])]
    assert all(g>0 for g in gaps)
    return sum(max(g-1,0) for g in gaps)/n


def main():
    checks = sum(case(q,l,s,F(1,64)) for q in (2,3,4) for l in (2,3) for s in (4,5))
    # Oversubscribed/oblivious subspace can lose positive multiplicity.
    assert inertia([[F(-1),F(0)],[F(0),F(-1)]]) == (0,2,0)
    assert inertia([[F(0),F(1)],[F(1),F(0)]]) == (1,1,0)
    # Without a positive threshold, even a zero compression yields fake counts.
    assert inertia([[F(1,4096)]])[0] == 1
    assert inertia([[F(1,4096)-F(1,128)]])[0] == 0
    moment_cases = 0
    for n,r in ((5,2),(41,13),(41,40),(1681,101),(1681,800)):
        for k in range(1,7):
            f = lambda j: F(n,r)**j*F(prod(range(r,r+j)),prod(range(n,n+j)))
            centered = sum(comb(2*k,j)*(-1)**(2*k-j)*f(j) for j in range(2*k+1))
            assert centered >= 0
            if k==1:
                assert centered == F(n-r, r*(n+1))
            moment_cases += 1
    for r,L in ((3,2),(5,7),(41,41),(41,3),(7,41)):
        # In a length-L cyclic block both signed clocks move its input out of
        # slot zero before one full circuit. Phases do not affect that support.
        for m in range(1-L,L):
            assert (m % L == 0) == (m == 0)
        assert void_mass(r,L,[F(j) for j in range(r)]) == 0
        assert void_mass(r,L,[F(j,2) for j in range(r)]) == F(r-1,2*r)
    print("PASS exact signed Laurent/direct-return compression and threshold inertia:",checks)
    print("PASS exact beta moments:",moment_cases,"; tied spectra, tail, nullspace noise, deterministic block-prefix void obstruction")
    print("Scope: finite rational kernels and adversarial examples; not the native design asymptotic or BGS.")


if __name__ == "__main__":
    main()
