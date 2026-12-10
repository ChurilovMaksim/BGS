#!/usr/bin/env python3
"""Exact independent finite guards for the 32-clock horseshoe and dimension ceiling.
No floating point, external packages or network. This does not simulate the large-N theorem.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


@dataclass(frozen=True)
class Q:
    """a+b sqrt(2), ordered by the positive real embedding."""
    a: F = F(0)
    b: F = F(0)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __add__(self, x):
        x = self.lift(x)
        return Q(self.a + x.a, self.b + x.b)
    __radd__ = __add__

    def __sub__(self, x):
        return self + -self.lift(x)

    def __rsub__(self, x):
        return self.lift(x) + -self

    def __mul__(self, x):
        x = self.lift(x)
        return Q(self.a*x.a + 2*self.b*x.b, self.a*x.b+self.b*x.a)
    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            den = self.a*self.a - 2*self.b*self.b
            need(den != 0, "inverse nonzero")
            return Q(self.a / den, -self.b / den) ** (-n)
        r, x = self.lift(1), self
        while n:
            if n & 1:
                r = r*x
            x, n = x*x, n//2
        return r

    def sign(self):
        def s(t):
            return (t > 0) - (t < 0)
        if self.a == 0:
            return s(self.b)
        if self.b == 0 or s(self.a) == s(self.b):
            return s(self.a)
        return s(self.a) * s(self.a*self.a-2*self.b*self.b)

    def integral(self):
        return self.b == 0 and self.a.denominator == 1


def scale(c, x): return tuple(c*t for t in x)
def add(x, y): return tuple(t+u for t, u in zip(x, y))
def sub(x, y): return tuple(t-u for t, u in zip(x, y))
def eig(x):
    q, p = x
    return (p*F(1,2)+q*root*F(1,4), p*F(1,2)-q*root*F(1,4))
def coord(x):
    s, u = x
    return (root*(s-u), s+u)
def act(r, x):
    q, p = x
    sgn = 1 if r < 0 else -1
    for _ in range(abs(r)):
        q, p = 3*q+4*sgn*p, 2*sgn*q+3*p
    return (q,p)
def box(x, h):
    return all((h-t).sign() > 0 and (h+t).sign() > 0 for t in x)
def syndrome(w):
    s = 0
    for i in range(7):
        if w & (1 << i):
            s ^= i+1
    return s


root = Q(F(0), F(1))
lam, rho = 3+2*root, 3-2*root
zero, one = Q.lift(0), Q.lift(1)
y = (Q(F(1,4)), Q(F(1,8)))
ye = eig(y)
need(lam*rho == one and (lam-F(29,5)).sign() > 0, "exact eigenvalue controls")
need(coord(ye) == y and box(ye, Q(F(1,4))), "native point and eigenbasis")
need(act(2,y) != y and all(t.integral() for t in sub(act(2,y),y)), "period divides two")
need(not all(t.integral() for t in sub(act(1,y),y)), "exact period two")
n = sub(act(16,y), act(-16,y))
need(all(t.integral() for t in n), "homoclinic integer vector")
es, eu = eig(n)
z = scale(1-rho**16, y)
zu = coord((zero, eu))
need(all(t.integral() for t in sub(zu,z)), "exact unstable representative equals near digit modulo lattice")
need(all(t.integral() for t in sub(coord((-es,zero)),z)), "stable representative also congruent")
# (1+2/(1-rho^32))/4 < 1 is equivalent to 3*(1-rho^32)>2.
need((3*(1-rho**32)-2).sign() > 0, "infinite homoclinic tail bound")
need(84*5**4*40 < 3*29**4, "uniform scaled-source error <3/40")
need(F(153,400) - F(6,10**61) > F(38,100), "actual one center >0.38")
need(F(38,100)-F(3,40)>F(3,10) and F(3,40)<F(1,10), "strict detector plateaus")

small = {}
for h in range(-7,8):
    r = 32*h
    if r < 0:
        rep = (zero, lam**r*eu)
    elif r > 0:
        rep = (-lam**(-r)*es, zero)
    else:
        rep = eig(z)
    need(all(t.integral() for t in sub(coord(rep),act(r,z))), "lifted digit congruence")
    small[h] = rep

width, tested = 8, 0
for word in product((0,1), repeat=width):
    for i in range(width):
        acc = (zero,zero)
        for j, bit in enumerate(word):
            if bit:
                acc = add(acc,small[i-j])
        if word[i]:
            acc=sub(acc,ye)
        need(box(acc,rho**16), "uniform eight-bit exact torus-cell bound")
        tested += 1

code = [w for w in range(128) if syndrome(w)==0]
need(len(code)==16, "binary Hamming [7,4] code has 16 centers")
part = [[c for c in code if (w^c).bit_count()<=1] for w in range(128)]
need(all(len(s)==1 for s in part), "perfect Hamming covering radius one")
exact = sum(w==part[w][0] for w in range(128))
fuzzy = sum((w^part[w][0]).bit_count()<=1 for w in range(128))
need(exact==16 and fuzzy==128, "both decoder capacity bounds attained")
# Protect the window non-emptiness by lambda_* > 5 > sqrt 6.
need(5**2>6, "half-Lyapunov obstruction has nonempty parameter interval")

out = {
    "schema":"bgs-physical-endpoint-clock-capacity-v1",
    "arithmetic":"exact fractions in Q(sqrt(2)); positive real embedding by squares; integer Hamming geometry",
    "map_A":[[3,-4],[-2,3]], "point_y":["1/4","1/8"], "period_y":2, "homoclinic_seed_m":16,
    "homoclinic_integer_n":[int(t.a) for t in n],"symbol_clock_spacing":32,
    "finite_words":2**width,"events_per_word":width,"exact_sampled_digit_checks":tested,
    "torus_lift_congruences":len(small),"all_digits_within":"(3-2sqrt(2))^16 in eigensup metric",
    "source_Holder_guard":"84/(29/5)^4 < 3/40", "detector_plateaus":["X <= 1/10","X >= 3/10"],
    "hamming_example":{"length":7,"dimension":16,"messages":128,
        "success_exact":str(F(exact,128)),"success_within_radius_one":str(F(fuzzy,128))},
    "scope":"finite exact arithmetic only; infinite coding/capacity, area entropy, physical Egorov, and tent minimax are proved analytically",
    "replay_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
print(json.dumps(out,indent=2,sort_keys=True))
