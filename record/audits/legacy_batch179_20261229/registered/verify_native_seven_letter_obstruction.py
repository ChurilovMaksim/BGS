"""Finite exact replay of the seven-letter block and tensor obstruction.

Uses raw symbol Fourier coefficients and direct bare kernel multiplication in
split prime fields, not trigonometric floating-point zero tests. The proof of
the all-real-coupling result uses block functional calculus, not exponentiating
over a finite field. Rational Gram checks are done in characteristic zero.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def root_of_order(n):
    p = 4*n + 1
    while any(p % k == 0 for k in range(2, isqrt(p)+1)) or p == 5:
        p += 4*n
    ds = [d for d in range(1, n) if n % d == 0]
    root = next(r for r in range(2, p) if pow(r, n, p) == 1
                and all(pow(r, d, p) != 1 for d in ds))
    return p, [pow(root, k, p) for k in range(n)]


def raw_replay(n, b):
    h = n // 7
    assert n == 7*h and n % 2 == 1
    p, e = root_of_order(n)
    v = pow(2, -1, n)
    w = pow(8, -1, n)
    def phase(t):
        return e[t % n]
    # Four times the raw Fourier coefficients of r(q) in the a=+1 row.
    # The nonzero common native momentum factor cannot change any vanishing.
    coeff = {0:4, 1:2, -1:2, 6:-1, -6:-1, 7:-2, -7:-2, 8:-1, -8:-1}
    bonds = [sum(a*phase(d*(x+v)) for d, a in coeff.items()) % p for x in range(n)]
    cuts = {x for x in range(n) if bonds[x] == 0}
    assert cuts == {x for x in range(n) if (x+v) % h == 0}
    # Recover the block labels directly by walking from a measured cut.
    start = (min(cuts)+1) % n
    label = {x:(x-start)%n//h for x in range(n)}
    assert all((label[x] != label[(x+1)%n]) == (x in cuts) for x in range(n))
    assert all(list(label.values()).count(j) == h for j in range(7))
    # Direct M Z^b D Z^-b M^-1; do not assume the Egorov shift when assembling.
    def m(x,y):
        return -w*(3*x*x-2*x*y+3*y*y)
    P = [[phase(m(x,y)+b*y) for y in range(n)] for x in range(n)]
    Pi = [[phase(-m(y,x)-b*x)*pow(n,-1,p) % p for y in range(n)] for x in range(n)]
    DPi = [[phase(h*x)*entry % p for entry in row] for x,row in enumerate(Pi)]
    cols = list(zip(*DPi))
    D = [[sum(a*c for a,c in zip(row,col)) % p for col in cols] for row in P]
    for x in range(n):
        for y in range(n):
            target = phase(3*h*(x+4*h*v)) if y == (x+4*h)%n else 0
            assert D[x][y] == target
            if D[x][y]:
                assert label[x] == (label[y]-4)%7
    # The measured nonzero bonds and arbitrary diagonal generate only block
    # words; multiplication by a diagonal Z^h cannot connect different blocks.
    for x in range(n):
        if bonds[x]:
            assert label[x] == label[(x+1)%n]
    # Independent normalized trace/Gram calculation over Q, using position counts.
    size = sum(label[x] == label[y] for x in range(n) for y in range(n))
    trace_swap = sum(label[x] == label[x] for x in range(n))
    norm, cross = Fraction(size, n*n), Fraction(trace_swap, n*n)
    off = Fraction(1,n)
    a = (norm-off*cross)/(1-off*off)
    bproj = (cross-off*norm)/(1-off*off)
    assert a == Fraction(n*n-7, 7*(n*n-1))
    assert bproj == Fraction(6*n, 7*(n*n-1))
    assert norm-(norm*a+cross*bproj) == Fraction(6*(n*n-7), 49*(n*n-1)) >= Fraction(3,28)
    return p


def orbit_replay(r):
    tuples = list(product(range(7),repeat=r))
    seen = set()
    for ds in product(range(7),repeat=r-1):
        for t in range(7):
            x = (t,)+tuple((t+d)%7 for d in ds)
            assert x not in seen
            seen.add(x)
            xp = tuple((j-4)%7 for j in x)
            assert xp == ((t-4)%7,)+tuple((t-4+d)%7 for d in ds)
            for m in range(7):
                assert m*t % 7 == (4*m + m*xp[0]) % 7
    assert len(seen) == 7**r and seen == set(tuples) and gcd(4,7) == 1


def main():
    for h in (1,3,5,7,9,11):
        n = 7*h
        b = (13*h+2)%n
        p = raw_replay(n, b)
        print(f"PASS raw F_{p}: N={n}, b={b}, seven cuts and direct conjugate, rational distance.")
    for r in range(1,6):
        orbit_replay(r)
    print("PASS exact balanced tensor orbit/character enumeration through degree 5.")
    print("Scope: two observations; no assertion of a third-time obstruction or of BGS.")


if __name__ == "__main__":
    main()
