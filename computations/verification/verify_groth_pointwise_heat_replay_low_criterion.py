if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import numpy as np
import mpmath as mp
mp.mp.dps = 75
maxerr = 0.0
cases = 0
ui_cases = 0

def field(N, roots, A, a, x, theta):
    z = np.exp(-np.asarray(x) / N + 1j * theta)
    if a == 0:
        q = np.exp(-A / N) * z[..., None] * roots
        return (((1 + q) / (1 - q)).sum(axis=-1) / N, (2 * q / (1 - q) ** 2).sum(axis=-1) / N ** 2)
    qm = np.exp(-(A - a) / N) * z[..., None] * roots
    qp = np.exp(-(A + a) / N) * z[..., None] * roots
    C = len(roots) / N + (np.log1p(-qp) - np.log1p(-qm)).sum(axis=-1) / a
    D = (qm / (1 - qm) - qp / (1 - qp)).sum(axis=-1) / (a * N)
    return (C, D)

def contour(N, roots, A, a, k, b, theta):
    lo = np.zeros_like(theta) + b
    hi = np.zeros_like(theta) + b + k + np.sqrt(2 * k * N) + 2
    for j in range(60):
        mid = (lo + hi) / 2
        cr = field(N, roots, A, a, mid, theta)[0].real
        ix = mid - b - k * cr < 0
        lo = np.where(ix, mid, lo)
        hi = np.where(ix, hi, mid)
    x = (lo + hi) / 2
    C, D = field(N, roots, A, a, x, theta)
    return (x, C, D)

def coeffs(N, roots, A, a, k, P):
    mps = [mp.mpc(z) for z in roots]
    hs = [None]
    for j in range(1, P + 1):
        v = mp.mpf(a) * j / N
        hs.append(mp.mpf(2) / N * sum((z ** j for z in mps)) * mp.exp(-mp.mpf(A) * j / N) * (mp.sinh(v) / v if a else 1))
    out = []
    for p in range(1, P + 1):
        lam = -mp.mpf(k) * p / N
        g = [mp.exp(lam)]
        for n in range(1, p + 1):
            g.append(lam / n * sum((j * hs[j] * g[n - j] for j in range(1, n + 1))))
        out.append(float(abs(g[-1]) ** 2))
    return np.array(out)
Q = 2048
theta = np.arange(Q) * 2 * np.pi / Q
cases = 0
err = 0.0
for N in [3, 5]:
    for mode in [0, 1, 2]:
        roots = np.exp(2j * np.pi * (np.arange(N) / N if mode == 0 else np.arange(N) ** 2 / (N * N + 1) if mode == 1 else np.zeros(N)))
        A = 1.6
        a = 0.0
        k = 0.9
        co = coeffs(N, roots, A, a, k, 75)
        t = np.arange(1, 76) / N
        gsq = co / (k * t) ** 2
        for b in [0.15, 0.7, 1.8]:
            x, C, D = contour(N, roots, A, a, k, b, theta)
            den = 1 + k * D.real
            J = abs(1 + k * D) ** 2 / den
            left = np.mean((C.real - 1) ** 2 * J)
            left2 = 0.5 * np.sum(gsq * np.exp(-2 * b * t))
            err = max(err, abs(left - left2))
            if not abs(left - left2) < 1e-08:
                raise RuntimeError('original finite predicate failed at line 50')
            right = np.mean((field(N, roots, A, a, np.zeros(Q) + b, theta)[0].real - 1) ** 2)
            if not left <= right + 1e-10:
                raise RuntimeError((N, mode, b, left, right))
            for η in [0.35, 0.8, 1.2]:
                low = np.sum(gsq[t <= η])
                if not low <= 2 * np.exp(2 * b * η) * left + 1e-08:
                    raise RuntimeError('original finite predicate failed at line 54')
                tail = np.sum(gsq[t > η] * np.exp(-2 * b * t[t > η]))
                cap = np.sum(gsq * t)
                if not tail <= cap * np.exp(-2 * b * η) / η + 1e-10:
                    raise RuntimeError('original finite predicate failed at line 56')
                cases += 1
print('PASS', cases, 'low-frequency spectral and Littlewood variance controls, max error', err)
