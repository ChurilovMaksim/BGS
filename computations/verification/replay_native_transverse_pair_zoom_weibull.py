"""Finite exact replay for the asynchronous cluster and transverse zoom lemmas.

Standalone stdlib.  This verifies finite identities, chart geometry and numerical
margins.  It neither approximates the literal map by floating point nor proves
the analytic pressure, coding, renewal or probabilistic-limit arguments.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import total_ordering
from itertools import product
from math import isqrt


@total_ordering
@dataclass(frozen=True, eq=False)
class R:
    """Exact a+b*sqrt(2)."""

    a: int
    b: int = 0

    @staticmethod
    def lift(x):
        return x if isinstance(x, R) else R(x)

    def __add__(self, x):
        x = self.lift(x)
        return R(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return R(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-self.lift(x))

    def __rsub__(self, x):
        return self.lift(x) - self

    def __mul__(self, x):
        x = self.lift(x)
        return R(self.a*x.a + 2*self.b*x.b, self.a*x.b + self.b*x.a)

    __rmul__ = __mul__

    def __eq__(self, x):
        z = self - x
        return z.a == 0 and z.b == 0

    def __lt__(self, x):
        z = self - x
        a, b = z.a, z.b
        if a == 0 or b == 0 or (a < 0) == (b < 0):
            return a < 0 or b < 0
        return (a < 0) if a*a > 2*b*b else (b < 0)


def rectangle_replay():
    # Coordinates are scaled by 2*sqrt(2), so a=1 and b=sqrt(2).
    o, a, b = R(0), R(1), R(0, 1)
    lam, inv = 3 + 2*b, 3 - 2*b
    assert lam*inv == 1
    assert (inv, -lam) == (3 - 2*b, -3 - 2*b)  # D U = 3 U - 2 V.
    assert (inv*b, lam*b) == (-4 + 3*b, 4 + 3*b)  # D V = -4 U + 3 V.
    boxes = [(o, a, o, b), (-b, o, o, a)]
    assert sum((r-l)*(t-s) for l, r, s, t in boxes) == 2*a*b
    # Any translated interior overlap has |i|<(a+2b)/(2a)<2,
    # |j|<(a+2b)/(2b)<2 for translation iU+jV.
    assert a + 2*b < 4*a and a + 2*b < 4*b
    for i, j in product(range(-1, 2), repeat=2):
        dx, dy = i*a + j*b, -i*a + j*b
        for h, (l, r, s, t) in enumerate(boxes):
            for k, (ll, rr, ss, tt) in enumerate(boxes):
                overlap = (max(l, ll+dx) < min(r, rr+dx) and
                           max(s, ss+dy) < min(t, tt+dy))
                assert overlap == (i == j == 0 and h == k)
    # D of a box meets a translated box only if |i+jb|<=2b,
    # |-i+jb|<=lambda*b.  The bounds below justify the finite scan.
    assert (2 + lam)*b < 12 and 2 + lam < 8
    crossings = [[0, 0], [0, 0]]
    out_area = [o, o]
    in_area = [o, o]
    for i, j in product(range(-6, 7), range(-4, 5)):
        dx, dy = i*a + j*b, -i*a + j*b
        for h, (l, r, s, t) in enumerate(boxes):
            for k, (ll, rr, ss, tt) in enumerate(boxes):
                lo, hi = max(l*inv, ll+dx), min(r*inv, rr+dx)
                bot, top = max(s*lam, ss+dy), min(t*lam, tt+dy)
                if lo < hi and bot < top:
                    assert (lo, hi) == (l*inv, r*inv)
                    assert (bot, top) == (ss+dy, tt+dy)
                    crossings[h][k] += 1
                    out_area[h] += (hi-lo)*(top-bot)
                    in_area[k] += (hi-lo)*(top-bot)
    assert out_area == in_area == [b, b]
    assert crossings == [[3, 4], [2, 3]]
    # Both boundary spines shrink in the claimed time direction.
    assert -b < -b*inv < 0 < a*inv < a
    assert 0 < (a+b)*inv < a+b
    print("lattice: 36 interior tests, full-width/height strips", crossings)


def run_stats(bits):
    n = len(bits)
    totals = [0]*(n+3)
    starts = [0]*(n+1)
    for i in range(n):
        for k in range(1, n+3):
            if not bits[(i+k-1) % n]:
                break
            totals[k] += 1
            if k <= n and not bits[i-1] and not bits[(i+k) % n]:
                starts[k] += 1
    for k in range(1, n+1):
        assert starts[k] == totals[k] - 2*totals[k+1] + totals[k+2]
    assert sum(starts) == totals[1] - totals[2]
    if all(bits):
        assert not any(starts)
        return starts, n
    assert sum(k*s for k, s in enumerate(starts)) == totals[1]
    assert sum(k*k*s for k, s in enumerate(starts)) == totals[1] + 2*sum(totals[2:])
    return starts, 0


def cyclic_replay():
    words = identities = 0
    for n in range(1, 14):
        for bits in product((False, True), repeat=n):
            run_stats(bits)
            words += 1
            identities += n
    assert words == 16382 and identities == 196610
    print("cyclic words:", words, "exact-length second differences:", identities)


def torus_replay():
    # Bare cat only.  Enumerate all (L^m-I)^(-1) Z^2/Z^2 via adjugate columns.
    def step(p, den):
        q, v = p
        return ((3*q-4*v) % den, (-2*q+3*v) % den)

    a, b, c, d = 1, 0, 0, 1
    for m in (1, 2, 3):
        a, b, c, d = 3*a-4*c, 3*b-4*d, -2*a+3*c, -2*b+3*d
        den = abs((a-1)*(d-1)-b*c)
        generators = [(d-1, -c), (-b, a-1)]
        group = {(0, 0)}
        todo = [(0, 0)]
        while todo:
            x, y = todo.pop()
            for u, v in generators:
                p = ((x+u) % den, (y+v) % den)
                if p not in group:
                    todo.append(p)
                    group.add(p)
        assert len(group) == den == (4, 32, 196)[m-1]
        cycles = {}
        near = set()
        for p in group:
            run = [p]
            for _ in range(m-1):
                run.append(step(run[-1], den))
            assert step(run[-1], den) == p
            cycles[p] = run
            # d(0,p)=(2*||p_2|| + sqrt(2)*||p_1||)/4 <= 1/(5m).
            q, v = p
            if 5*m*R(2*min(v, den-v), min(q, den-q)) <= 4*den:
                near.add(p)
        pair_hits = full_diagonals = 0
        observed = Counter()
        for x, y in product(group, repeat=2):
            for j in range(m):
                bits = []
                for i in range(m):
                    u, v = cycles[x][i]
                    p, q = cycles[y][(i+j) % m]
                    bits.append(((u-p) % den, (v-q) % den) in near)
                s, full = run_stats(bits)
                pair_hits += sum(bits)
                full_diagonals += int(full != 0)
                for k, t in enumerate(s):
                    observed[k] += t
        # Independently count the condition at date zero on differences.
        expected = Counter()
        for z in group:
            bits = [v in near for v in cycles[z]]
            if bits[0] and not bits[-1]:
                k = bits.index(False)
                expected[k] += den*m*m
        assert pair_hits == den * len(near) * m*m
        assert observed == expected
        assert pair_hits == m*full_diagonals + sum(k*t for k, t in observed.items())
        print("bare m=%d: %d root pairs, %d hits, %d full diagonals, starts %s" %
              (m, den*den, pair_hits, full_diagonals, dict(sorted(expected.items()))))


def log_bounds(q):
    assert q > 1
    y = (q-1)/(q+1)
    partial = 2*sum(y**(2*k+1)/(2*k+1) for k in range(80))
    return partial, partial + 2*y**161/(161*(1-y*y))


def arctan_bounds(d):
    def partial(n):
        return sum(Q((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(n))
    return partial(40), partial(41)


def parameter_replay():
    # Elementary interval checks.  The analytic pressure error is an INPUT.
    R0 = 10**32
    sq = isqrt(2*R0*R0)
    lo, hi = Q(sq, R0), Q(sq+1, R0)
    assert lo**2 < 2 < hi**2
    hlo = log_bounds(3+2*lo)[0]
    hhi = log_bounds(3+2*hi)[1]
    B = Q("5.829")
    lb = log_bounds(B)[1]
    assert Q("1.762") < hlo < hhi < lb < Q("1.763")
    assert Q(".56")*lb < Q(".995")
    assert Q(".04")*lb - Q(".995") < Q("-.91")
    assert Q(".25")*lb - Q(".91") < 0
    assert Q("5.96")*log_bounds(Q(5))[0] > Q("9.5")
    assert Q("1.16")*Q("1.76") == Q("2.0416")
    assert Q(".08")*hhi - Q(".50")*Q("1.76") < Q("-.70")
    floor_d = Q("1.999")
    assert 2 - Q(".995")*floor_d < Q(".012")
    assert 3 - 2*Q(".995")*floor_d < Q("-.9")
    assert 2 - Q(".70") - Q(".995")*floor_d < Q("-.6")
    assert Q(".012") - (8-Q("1.005"))*(floor_d-1) < -5
    assert B**3 < 25**2
    assert Q(1, 2) + (hlo-Q(1, 10**58))/(2*log_bounds(Q(6))[1]) > Q(".98")
    # Open boxes giving positive exact-start marks, all k by cone bounds.
    inner, outer, slope = Q(".55"), Q(".65"), Q(".1")
    assert outer*(1+slope) < 1
    assert inner*5 - outer*slope/5 > 1
    assert (outer-inner)**2*(1-slope**2) > 0
    # Protected fixed-point shear multipliers: g_qq/pi^2.
    assert 196 + Q(8, 10) + Q(392*3, 500) == Q(24894, 125)
    assert 196 + Q(8, 10) - Q(392*3, 500) == Q(24306, 125)
    a, b = arctan_bounds(5)
    c, d = arctan_bounds(239)
    pl, pu = 16*a-4*d, 16*b-4*c
    kl = Q(62677248488, 32000000)*pl**2
    ku = Q(62677248488, 32000000)*pu**2
    z = Q(1, 10**160)
    error = Q(6, 100*10**183)/(1-Q(1, 10**61))
    # p'' disk on [0,1/2] not required: jet at 1/2 and sup-norm
    # |chi_t-H|<1e-59 there by the pointwise geometric bound.
    tlo = (kl/4 - 2*error/z)/(hhi + Q(1, 10**59))
    thi = (ku/4 + 2*error/z)/(hlo - Q(1, 10**59))
    assert Q("2741.63522566766") < tlo < thi < Q("2741.63522566767")
    assert 0 < thi*z < Q(1, 10**55)
    assert 2-2*thi*z > floor_d
    # Weighted Wiener graph constants for each of the two offered exponents.
    rho = Q(1, 10**4)
    gap = 3*rho/(1+3*rho)
    assert 10**5*(1+384/gap**4) < 10**25
    for exponent in (Q(1, 2), 1-Q(1, 10**30)):
        x = (1-exponent)*hlo
        assert 100*(1+x)/x < 10**33
        assert 10**33 * 10**25 * Q(1, 10**80) < rho/4
    print("rational margins: P, T, A passed; 2741.63522566766 < t_sharp/tau^2 < 2741.63522566767")


if __name__ == "__main__":
    rectangle_replay()
    cyclic_replay()
    torus_replay()
    parameter_replay()
