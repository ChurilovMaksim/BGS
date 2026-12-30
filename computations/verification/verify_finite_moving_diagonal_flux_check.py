if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import random, math
import mpmath as mp
import numpy as np
import scipy.integrate as si
import sympy as sp
mp.mp.dps = 65
random.seed(940287)
maxerr = mp.mpf(0)
count = 0
for N in [3, 5, 7, 9]:
    for _ in range(10):
        u = [mp.e ** (mp.j * random.uniform(0, 2 * math.pi)) for j in range(N)]
        V = mp.matrix([[z ** j for j in range(N)] for z in u])
        inv = V ** (-1)
        vectors = {l: inv * mp.matrix([z ** l for z in u]) for l in range(-2 * N, 3 * N)}
        C = [mp.mpc(1)] + [mp.mpc(0)] * N
        for z in u:
            for j in range(N, 0, -1):
                C[j] -= z * C[j - 1]
        for p in [1, 2, N - 1, N, N + 1, 2 * N - 1]:
            if p < 1:
                continue
            h = [mp.mpc(1)]
            for k in range(1, p + 1):
                h.append(-sum((C[j] * h[k - j] for j in range(1, min(k, N) + 1))))
            for s in [0.03, 0.25, 1.3]:
                kap = 4 * mp.pi ** 2 * s
                a = kap * p / (2 * N)
                T = mp.e ** (2 * a / N)
                beta = []
                for k in range(p + 1):
                    beta.append(mp.e ** (-a - a * k / N) * sum((C[j] * h[k - j] * T ** j for j in range(min(k, N) + 1))))
                rhs = abs(beta[p]) ** 2 / (4 * mp.sinh(a / N) ** 2) - sum(((p - k) * abs(beta[k]) ** 2 for k in range(p))) + max(p - N, 0)
                lhs = mp.mpc(0)
                for j in range(N):
                    if j + p < N:
                        continue
                    for k in range(N):
                        if j == k:
                            continue
                        exps = list(range(N))
                        exps[j] += p
                        exps[k] -= p
                        if len(set(exps)) < N:
                            continue
                        v1 = vectors[j + p]
                        v2 = vectors[k - p]
                        alt = v1[j] * v2[k] - v1[k] * v2[j]
                        lhs += mp.e ** (-kap * p * (p + j - k) / N ** 2) * alt
                err = abs(rhs - lhs)
                maxerr = max(maxerr, err)
                count += 1
if not maxerr < mp.mpf('1e-40'):
    raise RuntimeError(maxerr)
print('moving Blaschke heat identity all-clock cases', count, 'PASS max residual', mp.nstr(maxerr, 10))
rng = np.random.default_rng(42)
M = 2048
degrees = np.arange(M, dtype=float)
maxerr = 0
for n in [3, 5, 7]:
    for _ in range(5):
        u = np.exp(2j * np.pi * rng.random(n))
        a = 1.1
        eps = 1e-05
        make = lambda a: (np.exp(-a / n) * u[None, :]) ** degrees[:, None]
        W = make(a)
        Q = np.linalg.qr(W)[0]
        Qlo = np.linalg.qr(make(a - eps))[0]
        Qhi = np.linalg.qr(make(a + eps))[0]
        for p in [n, 2 * n, 4 * n, 8 * n]:
            cross = Q[p:] @ Q[:p].conj().T
            flux = -2 / n * np.sum((degrees[p:, None] - degrees[None, :p]) * np.abs(cross) ** 2)
            Slo = np.sum(np.abs(Qlo[p:]) ** 2)
            Shi = np.sum(np.abs(Qhi[p:]) ** 2)
            der = (Shi - Slo) / (2 * eps)
            maxerr = max(maxerr, abs(flux - der))
            if not (flux <= 1e-12 and abs(flux - der) < 1e-06):
                raise RuntimeError('original finite predicate failed at line 51')
print('radial finite projection flux checks', 15 * 4, 'PASS max finite-difference residual', maxerr)
for h in [0.1, 0.4, 1, 2, 4]:
    den = lambda y: 2 * h * math.exp(-2 * h) * math.sinh(2 * h * y) if y < 1 else 2 * h * math.sinh(2 * h) * math.exp(-2 * h * y)
    if not abs(math.exp(-2 * h) + si.quad(den, 0, 1)[0] + si.quad(den, 1, np.inf)[0] - 1) < 1e-10:
        raise RuntimeError('original finite predicate failed at line 56')
    if not abs(si.quad(lambda y: y * den(y), 0, 1)[0] + si.quad(lambda y: y * den(y), 1, np.inf)[0] - 1) < 1e-09:
        raise RuntimeError('original finite predicate failed at line 57')
    for b in [0.05, 0.3, 0.9, 1.5, 6]:
        if abs(b - h) < 1e-08:
            continue
        val = math.exp(-2 * h) + si.quad(lambda y: math.exp(-2 * b * y) * den(y), 0, 1)[0] + si.quad(lambda y: math.exp(-2 * b * y) * den(y), 1, np.inf)[0]
        target = math.exp(-2 * h) + h * h * (math.exp(-2 * h) - math.exp(-2 * b)) / (b * b - h * h)
        if not abs(val - target) < 1e-09:
            raise RuntimeError('original finite predicate failed at line 62')
print('Sine degree Laplace density and exact mean 25 numerical checks PASS')
from fractions import Fraction as F
for n in [5, 11, 21, 41]:
    ts = [F(p, n) for p in range(math.ceil(1.25 * n), math.floor(1.75 * n) + 1)]
    for t, u in zip(ts, ts[1:]):
        for z in [F(j, n) for j in range(5 * n + 1)]:
            call = lambda a: (max(F(0), a - z) + max(F(0), 4 - a - z)) / 4
            if not call(u) <= call(t):
                raise RuntimeError('original finite predicate failed at line 71')
print('abstract mean-one convex-order moving diagonal comparator PASS')
