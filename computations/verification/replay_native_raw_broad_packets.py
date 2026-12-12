"""Exact finite tests for the broad physical and quantum packets.

Physical cosine/Laurent autocorrelation and the Weyl-plane convolution
are evaluated separately.  R8's kick-word bound and Duhamel transfer the
results to tau=10^-80.  The real chirp fixtures concern the bare linear
response.  These tests do not identify any onset of the asymptotic proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, isqrt



TAU = Q(1, 10**80)
CAP = 12


def L(x, y):
    return 3*x-4*y, -2*x+3*y


def A(x, y):
    return 3*x+2*y, 4*x+3*y


def invA(x, y):
    return 3*x-2*y, -4*x+3*y


def divmod_monic(p, q):
    a = list(p)
    out = [0]*max(0, len(a)-len(q)+1)
    assert q[-1] == 1
    for j in reversed(range(len(out))):
        t = a[j+len(q)-1]
        out[j] = t
        for i, v in enumerate(q):
            a[j+i] -= t*v
    return tuple(out), tuple(a[:len(q)-1])


@lru_cache(maxsize=None)
def cyclotomic(n):
    p = [-1]+[0]*(n-1)+[1]
    for d in range(1, n):
        if n % d == 0:
            p, rem = divmod_monic(p, cyclotomic(d))
            assert not any(rem)
    return tuple(p)


def physical(n, m, box):
    # R8 zero-kick autocorrelation: sum polynomial powers on
    # L^m-fixed n-torsion roots.  No Weyl convolution is used.
    groups = Counter()
    for x, y in product(range(n), repeat=2):
        u, v = x, y
        poly = [0]*n
        for j in range(m):
            for a, b in box:
                poly[(u*a+v*b) % n] += 1
            u, v = L(u, v)
            u, v = u % n, v % n
        if (u, v) == (x, y):
            groups[tuple(poly)] += 1
    cols = [[0]*n for j in range(CAP+1)]
    for p, mult in groups.items():
        t = [1]+[0]*(n-1)
        for col in cols:
            for i, x in enumerate(t):
                col[i] += mult*x
            t = [sum(x*t[(j-i) % n] for i, x in enumerate(p))
                 for j in range(n)]
    out = []
    for row in cols:
        _, rem = divmod_monic(row, cyclotomic(n))
        assert not any(rem[1:])
        out.append(rem[0])
    return out


def quantum(n, m, box):
    # At zero kick the ordered word is M^m W_z up to a phase.
    # The trace square is the sum over ker(A^m-I) of its character,
    # equivalently |ker| on im(A^m-I), zero elsewhere.
    image = set()
    fixed = []
    for x, y in product(range(n), repeat=2):
        u, v = x, y
        for j in range(m):
            u, v = A(u, v)
        image.add(((u-x) % n, (v-y) % n))
        if (u-x) % n == (v-y) % n == 0:
            assert (u-x) % (2*n) == (v-y) % (2*n) == 0
            fixed.append((x, y))
    assert len(fixed)*len(image) == n*n
    assert all((x*v-y*u) % n == 0 for x, y in image for u, v in fixed)
    atoms = Counter()
    for u, v in box:
        for j in range(m):
            atoms[u % n, v % n] += 1
            u, v = invA(u, v)
    assert sum(atoms.values()) == m*len(box)
    out = []
    states = {(0, 0): 1}
    for k in range(CAP+1):
        assert sum(states.values()) == (m*len(box))**k
        out.append(len(fixed)*sum(states.get(x, 0) for x in image))
        if k == CAP:
            break
        nxt = {}
        for (x, y), a in states.items():
            for (u, v), b in atoms.items():
                key = (x+u) % n, (y+v) % n
                nxt[key] = nxt.get(key, 0)+a*b
        states = nxt
    # Check the conditional Parseval cap for every possible prefix z
    # independently of the number of previous marks.
    for x, y in product(range(n), repeat=2):
        hits = sum(((x+u) % n, (y+v) % n) in image for u, v in box)
        assert len(fixed)*hits <= n*n
    return out


def exp_interval(x):
    # e^(-x) for x<=4 by Taylor with alternating decreasing tail.
    assert 0 < x <= 4
    hi = sum((-x)**j/factorial(j) for j in range(101))
    lo = hi-x**101/factorial(101)
    assert 0 < lo < hi < 1 and hi-lo < Q(1, 10**90)
    return lo, hi


def finite(n, m):
    r = isqrt(n)+1
    assert r*r > n and 2*r+1 <= n
    box = tuple(product(range(-r, r+1), repeat=2))
    size = len(box)
    p = physical(n, m, box)
    q = quantum(n, m, box)
    assert p == q
    moments = [Q(x, (m*size)**k) for k, x in enumerate(p)]
    cap = Q(n*n, size)
    assert all(0 <= x <= cap for x in moments[1:])
    # Transfer finite data to the literal coupling.  On each date all
    # four coordinates move by <=10^14 tau; |partial q_R| <= 2*pi*r.
    a, b = 1, 0
    for j in range(m):
        a, b = 3*a+4*b, 2*a+3*b
    delta = 2*(a-1)
    assert 4*n*m*TAU < Q(1, 2)
    eps = delta*(8*n*m+32*r*CAP*10**14)*TAU
    epsq = 2*Q(6, 5)*m*n**3*TAU
    assert eps+epsq < Q(1, 10**40)
    # Uniform bounds eps on individual physical moments through CAP
    # and on T_R(s), 0<=s<=4.  All k bare moments beyond CAP are in
    # [0,cap] by the same character identity and free-label Parseval.
    margins = []
    for s in (Q(1,2), Q(1), Q(2), Q(4)):
        lo, hi = exp_interval(s)
        powers = [s**j/factorial(j) for j in range(CAP+2)]
        # Exact positive Poisson weights for k>=1 and integrated
        # s*Poisson weights on [0,s].  A lower bound on a subtotal
        # gives an upper bound on its gap from the full cap and vice versa.
        for integrated in (False, True):
            w, wtot = [], Q(0)
            if integrated:
                for k in range(1, CAP+1):
                    w.append((k+1)*(1-hi*sum(powers[:k+2])))
                wtot = s*s/2-1+(1+s)*lo
            else:
                w = [lo*powers[k] for k in range(1, CAP+1)]
                wtot = 1-hi
            assert min(w)>0 and sum(w) <= wtot
            pos = sum(u*x for u, x in zip(w, moments[1:]))
            gap = sum(u*(cap-x) for u, x in zip(w, moments[1:]))
            # Perturb the full T_R(s)-exp(-s)I_0 by <=2 eps;
            # for the integrated version at most s^2 eps.
            err = (s*s if integrated else 2)*eps
            assert min(pos, gap) > err
            margins.append(min(pos, gap)-err)
    margin = min(margins)
    assert margin > Q(1, 100000)
    print("N,m,R =", n, m, r, "bare k=0,1,2 =", tuple(map(str,moments[:3])),
          "literal two-sided margin >", int(10**6*margin), "/10^6")
    return len(moments), len(margins), n*n


def chirps():
    # The bare stationary action is 1/2 sum v_i dot X_i(v)
    # in translation units. At one slot X=(I-L^m)^(-1)L^m Jv.
    # Off-diagonal slots use L^d(I-L^m)^(-1)J, 1<=d<m.
    powers = [(1, 0)]
    for j in range(64):
        a, b = powers[-1]
        powers.append((3*a+4*b, 2*a+3*b))
    checks = 0
    for m, (a, b) in enumerate(powers[1:], 1):
        # L^m=[[a,-2b],[-b,a]].
        delta = 2*(a-1)
        assert a*a-2*b*b == 1
        c = Q(2*b, delta)
        assert 2*c*c-1 == Q(4, delta)
        # c -> 1/sqrt(2) from above: correct sign of the removed chirp.
        assert c>0 and 2*c*c>1
        for d in range(1, m):
            u, v = powers[d]
            x = Q(u*(a-1)-2*v*b, delta)
            y = Q(u*b-v*(a-1), delta)
            # L^d (I-L^m)^(-1) = [[x,2y],[y,x]]
            assert max(abs(x), 2*abs(y)) <= Q(3, 5**min(d, m-d))
            checks += 1
    assert checks == 2016
    print("bare chirp signs and ordered decay checks:", 64, checks)


def main():
    chirps()
    counts = [finite(n, m) for n, m in
              ((11, 12), (13, 14), (15, 12), (17, 16), (19, 18), (23, 22))]
    print("exact moments, strict inequalities, free shifts:",
          tuple(map(sum,zip(*counts))))


if __name__ == "__main__":
    main()
