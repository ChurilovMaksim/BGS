if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math, random, itertools
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from fractions import Fraction as F
rng = random.Random(310554)
counts = {}
maxima = {}

def check(name, err, tol=0.0):
    if err > tol:
        raise AssertionError((name, err, tol))
    counts[name] = counts.get(name, 0) + 1
    maxima[name] = max(maxima.get(name, 0.0), float(err))
wrong = 0
for j in range(1200):
    b = F(rng.randrange(0, 200), 17)
    y = F(rng.randrange(-200, 200), 23)
    L = F(rng.randrange(1, 100), 13)
    nom = b * b + y * y + L * b
    den = b * b + y * y + 2 * L * b + L * L
    check('half_threshold_exact', abs(2 * nom - den - (b * b + y * y - L * L)), 0)
    if b * b + y * y >= L * L:
        check('positive_real_tail', max(F(0), F(1, 2) - nom / den), 0)
    wrong += int((nom / den >= F(2, 3)) != (b * b + y * y >= L * L))
for case in range(75):
    N = rng.choice([3, 5, 7, 13, 41])
    h = 10 ** rng.uniform(-0.45, 1.3)
    H = h + 10 ** rng.uniform(-0.4, 0.7)
    a = (H - h) / 2
    phases = np.array([rng.uniform(-math.pi, math.pi) for _ in range(N)])
    if case % 7 == 0:
        phases[:max(2, N // 2)] = phases[0]
    v = np.array([rng.expovariate(1) for _ in range(N)])
    v /= sum(v)
    roots = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
    z = np.exp(1j * (phases[None, :] + roots[:, None]))
    rh = math.exp(-h / N)
    rH = math.exp(-H / N)
    hh = (1 + rh * z) / (1 - rh * z)
    HH = (1 + rH * z) / (1 - rH * z)
    Hv = hh @ v
    Av = HH @ v
    logF = -2 * a + np.sum(np.log(abs(1 - rh * z) ** 2) - np.log(abs(1 - rH * z) ** 2), axis=1)
    f = np.exp(logF)
    check('positive_ratio', max(0.0, float(max(f)) - 1), 1e-10)
    for L in [2, 3, 7, 30, 125]:
        mean = float(np.mean(np.real(Av / (Av + L))))
        check('analytic_mean', abs(mean - 1 / (1 + L)), 2e-06)
        prob = float(np.mean(abs(Av.imag) >= L))
        check('weak_tail_probability', max(0.0, prob - 2 / (1 + L)), 0.001)
        Y = Av.imag
        b = Av.real
        Zc = -(Hv.imag - Y) + 1j * Hv.real
        Za = 1j * b
        delta = Zc - Za
        da = delta.real
        db = delta.imag
        W = np.maximum(abs(Zc), abs(Za))
        cst = abs(delta) ** 2 + 2 * b * db
        B = f * np.pi * cst / b
        lo = Y - L
        hi = Y + L
        trunc = f * (-da * np.log((hi * hi + b * b) / (lo * lo + b * b)) + cst / b * (np.arctan(hi / b) - np.arctan(lo / b)))
        good = (abs(Y) <= L / 2) & (W <= L / 4)
        rhs = f * (W * abs(Y) / L + W * W / L)
        if np.any(good):
            check('good_pv_tail', max(0.0, float(np.max(abs(B[good] - trunc[good]) - 200 * rhs[good]))), 1e-09)
        rhs_all = 200 * f * (1 + W) * math.log(2 + L)
        check('shifted_interval_envelope', max(0.0, float(np.max(abs(trunc) - rhs_all))), 1e-08)
        check('origin_average_pv_tail', max(0.0, float(np.mean(abs(B - trunc))) - 500 * math.log(2 + L) / math.sqrt(L)), 1e-08)
G = list(itertools.permutations(range(3)))
idx = {g: i for i, g in enumerate(G)}

def mul(a, b):
    return tuple((a[b[i]] for i in range(3)))
idn = (0, 1, 2)
trans = [g for g in G if g != idn and mul(g, g) == idn]
cyc = [g for g in G if g != idn and g not in trans]
Lmat = {g: np.eye(6)[[idx[mul(g, u)] for u in G]] for g in G}
I = np.eye(6)
for case in range(100):
    scales = [10 ** rng.uniform(-1.5, 1.0), 10 ** rng.uniform(-1.5, 1.0)]
    weights = {g: scales[0] / len(trans) for g in trans}
    weights.update({g: scales[1] / len(cyc) for g in cyc})
    J = sum((weights[g] * (Lmat[g] - I) for g in weights))
    t = 10 ** rng.uniform(-1.4, 1.2)
    P = expm(t * J)
    f = np.array([rng.random() for _ in G])
    pf = P @ f
    gam = lambda u, subset: sum((weights[g] * (Lmat[g] @ u - u) ** 2 for g in subset))
    var = P @ (f * f) - pf * pf
    check('reverse_poincare', max(0.0, float(np.max(t * gam(pf, trans) - var))), 2e-11)
    check('reverse_poincare_full', max(0.0, float(np.max(t * gam(pf, weights) - var))), 2e-11)
    J_L = sum((weights[g] * (Lmat[g] - I) for g in trans))
    check('central_commutation', float(np.max(abs(P @ J_L - J_L @ P))), 2e-12)
    integ = np.array([quad(lambda s: (expm(s * J) @ gam(expm((t - s) * J) @ f, weights))[k], 0, t, epsabs=1e-09)[0] for k in range(6)])
    check('variance_identity', float(np.max(abs(integ - var))), 2e-08)
    lhs = sum((weights[g] * (P @ (Lmat[g] @ f - f)) ** 2 for g in trans))
    check('signed_mixture_level_l2', max(0.0, float(np.max(t * lhs - var))), 2e-11)
print(json.dumps({'status': 'PASS', 'counts': counts, 'worst_excess_or_error': maxima, 'wrong_threshold_controls_rejected': wrong}, sort_keys=True))
