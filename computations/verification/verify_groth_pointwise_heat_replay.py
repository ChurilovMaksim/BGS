if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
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
Q = 4096
theta = np.arange(Q) * 2 * np.pi / Q
for N in [2, 3, 5]:
    for mode in [0, 1, 2]:
        roots = np.exp(2j * np.pi * (np.arange(N) / N if mode == 0 else np.arange(N) ** 2 / (N * N + 1) if mode == 1 else np.zeros(N)))
        for a in [0.0, 0.35]:
            A = 1.6
            k = 0.9
            P = 75
            co = coeffs(N, roots, A, a, k, P)
            t = np.arange(1, P + 1) / N
            for b in [0.15, 0.7, 1.8]:
                x, C, D = contour(N, roots, A, a, k, b, theta)
                den = 1 + k * D.real
                J = abs(1 + k * D) ** 2 / den
                obs = k * k * np.mean(abs(D) ** 2 / den)
                lhs = np.sum(co * np.exp(-2 * b * t))
                err = max(abs(np.mean(J) - 1), abs(obs - lhs), abs(obs - (np.mean(1 / den) - 1)), np.max(abs(x - b - k * C.real)))
                maxerr = max(maxerr, err)
                cases += 1
                if not err < 1e-08:
                    raise RuntimeError((N, mode, a, b, err))
                if not (np.min(den) >= 0 and np.max(k * k * abs(D) ** 2 / den - x / b) < 1e-10):
                    raise RuntimeError('original finite predicate failed at line 54')
            x0, C, D = contour(N, roots, A, a, k, 0, theta)
            err = abs(np.sum(co / t) - (2 * k - 2 * np.mean(x0)))
            maxerr = max(maxerr, err)
            if not err < 1e-08:
                raise RuntimeError((N, mode, a, 'weighted mass', err))
            bad = roots[:1]
            delta = len(bad) / N
            B = 2.1
            xb, _, _ = contour(N, bad, A, a, k, B, theta)
            deficit = np.exp(-2 * B / N) - np.mean(np.exp(-2 * xb / N))
            if not -1e-10 <= deficit <= 2 * k * delta / N + 1e-10:
                raise RuntimeError('original finite predicate failed at line 62')
            ui_cases += 1
print('PASS', cases, 'radial Jacobian/Laplace/derivative controls,', ui_cases, 'weighted mass and bad-area controls; max error', maxerr)
