if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, json, numpy as np
from scipy.integrate import quad
from scipy.special import gammaincc, gamma
rng = np.random.default_rng(625)
gauss = []
frac = []
seam = []
signed = []
wrong = 0
for _ in range(220):
    p, q = np.exp(rng.uniform(-4, 3, 2))
    t = float(np.exp(rng.uniform(-4, 3)))
    s = p + q
    d = p - q
    lam = 2 * np.pi * p * q / s
    center = np.pi * t * d / s
    scale = np.sqrt(2 * np.pi * t / s)

    def f(y):
        x = center + scale * y
        return np.exp(-p * (x - np.pi * t) ** 2 / (2 * np.pi * t) - q * (x + np.pi * t) ** 2 / (2 * np.pi * t))
    val = np.sqrt(s / (2 * np.pi * np.pi * t)) * scale * quad(f, -10, 10, epsabs=1e-13)[0]
    ref = np.exp(-t * lam)
    err = abs(val - ref)
    if not err < 2e-11:
        raise RuntimeError('original finite predicate failed at line 15')
    gauss.append(err)
    w = lambda y: np.exp(-s * (np.pi * t + scale * y - np.pi * t) ** 2 / (2 * np.pi * t))
    bad = np.sqrt(s / (2 * np.pi * np.pi * t)) * scale * quad(w, -10, 10, epsabs=1e-13)[0]
    wrong += abs(bad - ref) > 1e-05
    f2 = lambda y: 2 * -np.expm1(-s * y * y) / y ** 2 if y else 2 * s
    val2 = quad(f2, 0, np.inf, epsabs=1e-11)[0] / (2 * np.sqrt(np.pi))
    err2 = abs(val2 - np.sqrt(s))
    if not err2 < 2e-10:
        raise RuntimeError('original finite predicate failed at line 24')
    frac.append(err2)

def G(a, rho):
    return gamma(2.5) * gammaincc(2.5, a * rho) / a ** 2.5 - rho * gamma(1.5) * gammaincc(1.5, a * rho) / a ** 1.5
for _ in range(120):
    a = float(np.exp(rng.uniform(-2, 3)))
    lam = np.array([0, *np.exp(rng.uniform(-3, 3, 3))])
    w = rng.dirichlet(np.ones(4))

    def dval(a):
        return (w @ np.exp(-2 * a * lam) - np.exp(-2 * a)) / (4 * a * a)

    def gval(a):
        return (w @ np.array([G(a, 2 * l) for l in lam]) - G(a, 2)) / 4
    val = 2 / np.sqrt(np.pi) * quad(lambda y: gval(a + y * y), 0, np.inf, epsabs=1e-11)[0]
    err = abs(val - dval(a))
    if not err < 2e-09:
        raise RuntimeError('original finite predicate failed at line 35')
    seam.append(err)
for _ in range(60):
    a, b = sorted(np.exp(rng.uniform(-2, 0.8, 2)))
    t = float(np.exp(rng.uniform(-2, 2)))
    p = np.exp(rng.uniform(-3, 2, 7))
    q = p + rng.uniform(0.15, 2, 7)
    coef = rng.normal(size=7)
    ref = np.sum(coef * np.exp(-2 * np.pi * t * p * q / (p + q)) * (np.exp(-p * a - q * b) - np.exp(-q * a - p * b)))

    def Gf(A, B):
        return np.sum(coef * np.sqrt(p + q) * (np.exp(-p * A - q * B) - np.exp(-q * A - p * B)))

    def half(sign):
        threshold = -sign * np.sqrt(np.pi * t / 2)

        def f(y):
            if sign > 0:
                A = a + y * y
                B = b + (y + np.sqrt(2 * np.pi * t)) ** 2
            else:
                A = a + (y - np.sqrt(2 * np.pi * t)) ** 2
                B = b + y * y
            return Gf(A, B) / np.sqrt(np.pi)
        return quad(f, threshold, np.inf, epsabs=1e-10)[0] if sign > 0 else quad(f, -np.inf, threshold, epsabs=1e-10)[0]
    val = half(1) + half(-1)
    err = abs(val - ref)
    if not err < 2e-09:
        raise RuntimeError('original finite predicate failed at line 50')
    signed.append(err)
print(json.dumps(dict(gaussian=len(gauss), gaussian_error=max(gauss), wrong_same_shift_rejected=int(wrong), half_multiplier=len(frac), half_error=max(frac), density_seam_inversion=len(seam), seam_error=max(seam), signed_wedges=len(signed), signed_error=max(signed), pass_all=True), indent=2))
