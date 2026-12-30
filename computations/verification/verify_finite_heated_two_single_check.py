if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random, math
import scipy.integrate as si
random.seed(2333811)
checks = 0
for N in [3, 5, 11, 41, 101]:
    for _ in range(120):
        d = random.randint(1, 2 * N)
        k = random.randint(0, N)
        L = random.randint(0, N - 2)
        brute = sum((1 for r in range(d) for s in range(d) if r + s + k == L))
        b = lambda ell: max(0, min(ell + 1, 2 * d - 1 - ell))
        if not brute == b(L - k):
            raise RuntimeError('original finite predicate failed at line 12')
        if not abs(b(L - k) - b(L)) <= k:
            raise RuntimeError('original finite predicate failed at line 13')
        checks += 1
print('exact angular multiplicity and shift checks', checks, 'PASS')
Cminus = F(5, 2704)
Cplus = F(11, 10368)
Pconst = F(7, 185856)
Qconst = F(16, 49)
if not F(1, 8) * F(40, 169) * F(1, 16) == Cminus:
    raise RuntimeError('original finite predicate failed at line 18')
if not F(11, 16) * F(1, 16) * 4 * F(8, 81) * F(1, 16) == Cplus:
    raise RuntimeError('original finite predicate failed at line 19')
if not F(1, 32) * F(1, 16) * F(21, 32) * F(32, 1089) == Pconst:
    raise RuntimeError('original finite predicate failed at line 20')
if not F(8, 3) * F(12, 49) * F(1, 2) == Qconst:
    raise RuntimeError('original finite predicate failed at line 21')
if not F(25, 16) - F(187, 128) == F(13, 128):
    raise RuntimeError('original finite predicate failed at line 22')
if not 4 * 9 * 3 * F(13, 128) > 10:
    raise RuntimeError('original finite predicate failed at line 23')
if not F(5, 2) ** 10 > Qconst / Pconst:
    raise RuntimeError('original finite predicate failed at line 24')
print('rational persistent-sign and crossover certificates PASS')
w = lambda t: 16 * (4 * t - 5) ** 2 if 1.25 <= t <= 1.5 else 16 * (7 - 4 * t) ** 2 if 1.5 < t <= 1.75 else 0
g = lambda t: (t - 1) / t ** 2
for s in [0, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2, 3]:
    c = 4 * math.pi ** 2 * s
    P = si.quad(lambda q: w(q) * si.quad(lambda v: (1 - v) * g(q - v) * math.exp(-c * (q - v) * q), 0, q - 1, epsabs=1e-180)[0], 1.25, 1.75, points=[1.5], epsabs=1e-160)[0]
    Q = si.quad(lambda q: w(q) * g(q) * si.quad(lambda v: (1 - v) * math.exp(-c * q * (q + v)), 0, 1, epsabs=1e-180)[0], 1.25, 1.75, points=[1.5], epsabs=1e-160)[0]
    if s == 0:
        if not P < Q:
            raise RuntimeError('original finite predicate failed at line 33')
    if s == 3:
        if not P > Q:
            raise RuntimeError('original finite predicate failed at line 34')
    print('s', s, 'A_s', P - Q)
