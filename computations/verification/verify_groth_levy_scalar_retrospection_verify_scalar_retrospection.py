if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.chebyshev import chebval2d, chebvander
rng = np.random.default_rng(3112)
checks = {}
errs = {}

def ck(k, x, tol=1e-08):
    checks[k] = checks.get(k, 0) + 1
    errs[k] = max(errs.get(k, 0), float(abs(x)))
    if not abs(x) < tol:
        raise RuntimeError((k, x))

def le(k, x, tol=1e-08):
    checks[k] = checks.get(k, 0) + 1
    errs[k] = max(errs.get(k, 0), float(max(0, x)))
    if not x < tol:
        raise RuntimeError((k, x))

def fields(n, a, b, lam, theta):
    z = lam[None, :] * np.exp(1j * np.asarray(theta))[:, None]
    A = np.exp(-(b + a) / n)
    C = np.exp(-(b - a) / n)
    f = np.exp(-2 * a) * np.prod((1 - C * z) * (1 - C / z) / ((1 - A * z) * (1 - A / z)), axis=1)
    haar = np.exp(-2 * a) * (1 + (A - C) ** 2 * sum((C ** (2 * j) for j in range(n))) / (1 - A * A))
    recip = (1 / np.sinh(a / n) ** 2 - 1 / np.sinh(b / n) ** 2) / (4 * n * n)
    return (f, haar, recip)

def W(n, a, b, lam, grid):
    f, ha, r = fields(n, a, b, lam, grid)
    return (np.mean(f) - ha) * r
for n in (3, 7, 11):
    for lam in (np.ones(n, dtype=complex), np.exp(2j * np.pi * rng.random(n))):
        theta = 2 * np.pi * np.arange(8192) / 8192
        for a, b in ((0.3, 0.7), (0.7, 0.3), (0.5, 0.5), (0.3, 0.31)):
            for im in (0.0, 0.4, 8.0, 1000.0):
                for ax, bx in ((a + 1j * im, b), (a, b + 1j * im)):
                    w = W(n, ax, bx, lam, theta)
                    ws = W(n, bx, ax, lam, theta)
                    ck('antisymmetry_complex_real', abs(w + ws) / max(1, abs(w)), 2e-08)
                    if ax.real > bx.real:
                        ax, bx = (bx, ax)
                    f, ha, r = fields(n, ax, bx, lam, theta)
                    le('one_complex_variable_ratio_bound', max(abs(f)) - 1)
                    le('complex_reciprocal_bound', abs(r) - 0.25 * (ax.real ** (-2) + bx.real ** (-2)))
        m = 0.6
        r = m / 4
        ac = 0.6
        bc = 0.61
        degree = 28
        nodes = np.cos(np.pi * (np.arange(degree) + 0.5) / degree)
        V = chebvander(nodes, degree - 1)
        smalltheta = 2 * np.pi * np.arange(2048) / 2048
        vals = np.array([[W(n, ac + r * x, bc + r * y, lam, smalltheta) for y in nodes] for x in nodes])
        c = np.linalg.solve(V, np.linalg.solve(V, vals).T).T
        for x, y in ((0.1 + 0.2j, -0.1 + 0.3j), (0.15j, 0.25j), (0.4, -0.3j)):
            truth = W(n, ac + r * x, bc + r * y, lam, smalltheta)
            pred = chebval2d(x, y, c)
            ck('joint_local_chebyshev', abs(pred - truth), 1e-09)
for k in range(1, 15):
    for m in (0.2, 1.3, 4.0):
        val = quad(lambda v: v ** (k - 1) * (1 - v) ** (k + 1), 0, 1, epsabs=1e-14)[0] * m ** (-k - 2)
        exact = m ** (-k - 2) * math.factorial(k - 1) * math.factorial(k + 1) / math.factorial(2 * k + 1)
        ck('beta_integral', abs(val / exact - 1), 2e-09)
        le('factorial_power_bound', math.factorial(k) * math.factorial(k + 1) / math.factorial(2 * k + 1) - 1)
    for p, q in ((0.3, 1.1), (2.0, 3.0), (1.0, 0.1)):
        val = (2 * math.pi * p * q) ** k / (p + q) ** k
        exp = (2 * math.pi * p * q / (p + q)) ** k
        ck('harmonic_rate_power', abs(val / exp - 1), 2e-12)
n = 7
a = 0.4 + 1j * np.pi * n / 2
b = 0.9 - 1j * np.pi * n / 2
f, ha, r = fields(n, a, b, np.ones(n, dtype=complex), np.array([0.0]))
adverse = float(abs(f[0]))
if not adverse > 1000000.0:
    raise RuntimeError('original finite predicate failed at line 52')
print(json.dumps({'checks': checks, 'maximum_errors': errs, 'adverse_both_complex_ratio_abs': adverse, 'scope': 'finite complex ratio, Chebyshev and beta/rate algebra checks only; analytic injectivity relies on the proof and scalar semigroup'}, indent=2))
