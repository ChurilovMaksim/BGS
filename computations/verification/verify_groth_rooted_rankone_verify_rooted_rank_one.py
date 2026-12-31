"""Finite/non-native controls only. Does not verify weak-limit theorem or BGS."""
if not __debug__:
    raise RuntimeError('Assertions required')
import json, math
from fractions import Fraction as Q
import numpy as np
import mpmath as mp
from scipy.optimize import brentq
rng = np.random.default_rng(20261231)
pi = np.pi

def cot(x):
    return 1 / np.tan(pi * x)

def qp(x, r):
    return 2 * r * np.sin(2 * pi * x) / (1 - 2 * r * np.cos(2 * pi * x) + r * r)

def dqp(x, r):
    z = 2 * pi * x
    den = 1 - 2 * r * np.cos(z) + r * r
    return 4 * pi * r * np.cos(z) / den - 8 * pi * r * r * np.sin(z) ** 2 / den ** 2

def prof(a, kind):
    return [(Q(1, 3), 1 - a), (Q(1, 3), Q(1)), (Q(1, 3), 1 + a)] if kind == 'A' else [(Q(1, 3), 1 - a), (Q(1, 6), Q(1)), (Q(1, 3), 1 + a), (Q(1, 6), Q(1))]

def quantile(p, k):
    vals = []
    for j in range(k):
        u = Q(2 * j + 1, 2 * k)
        c = Q(0)
        t = Q(0)
        for dt, r in p:
            if u <= c + dt * r:
                vals.append(t + (u - c) / r)
                break
            c += dt * r
            t += dt
    if not (len(vals) == k and len(set(vals)) == k):
        raise RuntimeError('original finite predicate failed at line 29')
    return vals

def density_cdf(p, t):
    c = Q(0)
    lo = Q(0)
    for dt, r in p:
        if t < lo + dt:
            return (r, c + (t - lo) * r)
        c += dt * r
        lo += dt
    raise ValueError(t)

def hilbert(p, t):
    b = 0.0
    ans = 0.0
    for dt, r in p:
        t1 = b + float(dt)
        ans += float(r) * (np.log(np.abs(np.sin(pi * (t - b)))) - np.log(np.abs(np.sin(pi * (t - t1))))) / pi
        b = t1
    return ans
counts = {}
maxerr = {}
num = 0
err = 0.0
for a in [Q(1, 5), Q(1, 3), Q(1, 2)]:
    for kind in ['A', 'B']:
        p = prof(a, kind)
        if not sum((t for t, r in p)) == sum((t * r for t, r in p)) == 1:
            raise RuntimeError('original finite predicate failed at line 52')
        if not all((sum((t for t, r in p if r == v)) == Q(1, 3) for v in [1 - a, Q(1), 1 + a])):
            raise RuntimeError('original finite predicate failed at line 53')
        for k in [3, 7, 17, 41]:
            s = quantile(p, k)
            for m in [3, 7, 17]:
                N = k * m
                pts = [(i + x) / m for i in range(m) for x in s]
                gaps = [b - a1 for a1, b in zip(pts, pts[1:] + [pts[0] + 1])]
                if not (min(gaps) >= 1 / ((1 + a) * N) and max(gaps) <= 1 / ((1 - a) * N)):
                    raise RuntimeError('original finite predicate failed at line 59')
                num += len(gaps)
                theta = np.array(pts, float)
                err = max(err, max((abs(np.exp(2j * pi * q * theta).sum()) for q in range(1, m))) / N)
if not err < 3e-14:
    raise RuntimeError('original finite predicate failed at line 63')
counts['exact_gap_labels'] = num
maxerr['normalized_short_trace'] = err
num = 0
err = 0.0
bad_level = 0
for n in [3, 5, 11, 23]:
    for rep in [False, True]:
        for _ in range(6):
            th = np.sort(rng.uniform(0, 1, n))
            if rep:
                th[1] = th[0]
                th[-1] = th[-2]
            E = rng.exponential(size=n)
            w = E / E.sum()
            v = np.sqrt(w) * np.exp(2j * pi * rng.uniform(size=n))
            z = np.exp(2j * pi * th)
            for phi in [0.2, 1.3, pi, 5.6]:
                V = (np.eye(n) + (np.exp(1j * phi) - 1) * np.outer(v, v.conj())) @ np.diag(z)
                eig = np.linalg.eigvals(V)
                lev = 1 / np.tan(phi / 2)
                uniq, mult = np.unique(th, return_counts=True)
                roots = []
                for t, mul in zip(uniq, mult):
                    roots.extend([t] * (mul - 1))
                for x, y in zip(uniq, np.r_[uniq[1:], uniq[0] + 1]):
                    fun = lambda u: float(w @ cot(u - th) - lev)
                    roots.append(brentq(fun, x + 1e-13, y - 1e-13, xtol=1e-15, rtol=1e-14))
                    if phi != pi and abs(w @ cot(roots[-1] - th) + lev) > 0.0001:
                        bad_level += 1
                expected = np.exp(2j * pi * np.array(roots))
                d = abs(eig[:, None] - expected[None, :])
                err = max(err, d.min(axis=0).max(), d.min(axis=1).max())
                num += n
if not (err < 2e-10 and bad_level > 500):
    raise RuntimeError('original finite predicate failed at line 88')
counts['rank_one_eigenlabels'] = num
maxerr['rank_one_spectrum'] = err
counts['wrong_level_sign_rejected'] = bad_level
num = 0
err = 0.0
for n in [7, 41, 401]:
    for R in [0.2, 1.0, 3.0, 15.0]:
        r = np.exp(-2 * pi * R / n)
        for x in [-2.3, -0.17, 0.23, 1.9]:
            if abs(x / n % 1) < 1e-10:
                continue
            lhs = (cot(x / n) - qp(x / n, r)) / n
            t = x + n * np.arange(-300, 301, dtype=float)
            rhs = np.sum(R * R / (pi * t * (R * R + t * t)))
            err = max(err, abs(lhs - rhs))
            num += 1
if not err < 5e-08:
    raise RuntimeError('original finite predicate failed at line 101')
counts['periodization_cases'] = num
maxerr['periodization_max'] = err
bounds = []
for n in [31, 101, 401]:
    for R in [0.3, 0.7, 1.3, 3.0]:
        r = np.exp(-2 * pi * R / n)
        xx = np.linspace(-0.5, 0.5, 200001)
        L1 = np.trapezoid(abs(dqp(xx, r)), xx) * (1 - r)
        L2 = np.trapezoid(dqp(xx, r) ** 2, xx) * (1 - r) ** 3
        Q2 = np.trapezoid(qp(xx, r) ** 2, xx) * (1 - r)
        bounds.append((L1, L2, Q2))
        if not (L1 < 10 and L2 < 100 and (Q2 < 2)):
            raise RuntimeError('original finite predicate failed at line 110')
counts['conjugate_kernel_integral_cases'] = len(bounds)
maxerr['derivative_scaled_sup'] = np.max(bounds, axis=0).tolist()
errs = {}
num = 0
reject = 0
for k in [101, 1001, 10001]:
    emax = 0.0
    for a in [Q(1, 5), Q(1, 2)]:
        for kind in ['A', 'B']:
            p = prof(a, kind)
            s = np.array(quantile(p, k), dtype=float)
            for T in [Q(1, 19), Q(1, 9), Q(2, 7), Q(2, 5), Q(3, 5), Q(7, 8), Q(18, 19)]:
                den, cdf = density_cdf(p, T)
                S = float((k * cdf - Q(1, 2)) % 1)
                for u in [-0.3, 0.07, 0.45]:
                    if abs(np.sin(pi * (float(den) * u + S))) < 0.15:
                        continue
                    F = np.mean(cot(float(T) + u / k - s))
                    near = float(den) * cot(float(den) * u + S)
                    far = hilbert(p, float(T))
                    emax = max(emax, abs(F - near - far))
                    num += 1
                    if k == 10001 and abs(far) > 0.04 and (abs(F - near) > 0.03):
                        reject += 1
    errs[k] = emax
if not (errs[10001] < 0.003 and errs[10001] < errs[101] / 10 and (reject > 30)):
    raise RuntimeError('original finite predicate failed at line 127')
counts['local_far_splits'] = num
maxerr['cot_near_far_by_K'] = errs
counts['missing_far_rejected'] = reject
mp.mp.dps = 75
mperr = mp.mpf('0')
num = 0
for a in [Q(1, 5), Q(1, 3), Q(1, 2)]:
    for kind in ['A', 'B']:
        p = prof(a, kind)
        jump = 2 * a if kind == 'A' else a

        def H(t):
            b = mp.mpf(0)
            ans = mp.mpf(0)
            for dt, r in p:
                t1 = b + mp.mpf(dt.numerator) / dt.denominator
                ans += mp.mpf(r.numerator) / r.denominator * (mp.log(abs(mp.sin(mp.pi * (t - b)))) - mp.log(abs(mp.sin(mp.pi * (t - t1))))) / mp.pi
                b = t1
            return ans
        pred = mp.mpf(jump.numerator) / jump.denominator / mp.pi
        for D in [16, 32, 64]:
            val = (abs(H(mp.exp(-2 * D))) - abs(H(mp.exp(-D)))) / D
            mperr = max(mperr, abs(val - pred))
            num += 1
if not mperr < mp.mpf('4e-6'):
    raise RuntimeError('original finite predicate failed at line 146')
counts['endpoint_log_slopes'] = num
maxerr['log_slope_max'] = float(mperr)
L = 96
ns = 6000
j = np.arange(-L, L + 1)
E = rng.exponential(size=(ns, len(j)))
eta = E - 1
stats = {}
for level in [8, 16, 32, 64, 128]:
    a0 = np.full(ns, 1e-12)
    b0 = np.full(ns, 1 - 1e-12)
    for _ in range(42):
        x = (a0 + b0) / 2
        val = cot(x) + np.sum(eta / (x[:, None] - j), axis=1) / pi
        mask = val > level
        a0 = np.where(mask, x, a0)
        b0 = np.where(mask, b0, x)
    x = (a0 + b0) / 2
    d = 1 - abs(np.mean(np.exp(2j * pi * x)))
    stats[level] = {'level2_dispersion': level * level * d, 'scaled_root_mae': float(np.mean(abs(level * x - E[:, L] / pi))), 'empirical_scaled_var': float(np.var(level * x))}
if not (1.65 < stats[128]['level2_dispersion'] < 2.35 and stats[128]['scaled_root_mae'] < 0.01):
    raise RuntimeError('original finite predicate failed at line 159')
if not stats[128]['scaled_root_mae'] < stats[8]['scaled_root_mae'] / 5:
    raise RuntimeError('original finite predicate failed at line 160')
counts['marked_lattice_roots'] = ns * len(stats)
print(json.dumps({'scope': 'finite arithmetic, floating comparisons, 75-digit endpoint slopes, seeded finite-lattice empirical stress; no asymptotic/native proof', 'counts': counts, 'max_observed': maxerr, 'marked_lattice': stats}, sort_keys=True, indent=2))
