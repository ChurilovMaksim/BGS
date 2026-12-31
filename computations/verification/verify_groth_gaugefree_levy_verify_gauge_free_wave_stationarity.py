if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
import sympy as sp
from scipy.integrate import quad_vec
rng = np.random.default_rng(312030)
r, H, h, y, z = sp.symbols('r H h y z', positive=True)
k = H - h
A = (H + h) / (r * r - h * h)
C = (H - r) / (2 * r * (r + h))
B = A - 2 * C
L = (H * H - h * h) / (r * r - h * h) ** 2
M = (r * r - H * H) / (r * r - h * h)
checks = [(H + z) / ((h - z) * (r - z) * (r + z)) - A / (h - z) - (C - A) / (r - z) - C / (r + z), (H * H + y * y) / ((h * h + y * y) * (r * r + y * y) ** 2) - L / (h * h + y * y) + L / (r * r + y * y) - M / (r * r + y * y) ** 2, 4 * C * (C - A) - M / r ** 2, B - (r * r + H * h) / (r * (r * r - h * h))]
f = r * A * A / H
g = 2 * r * A * B / H
j = r * B * B / H
l = 2 * r * L / (H * h)
m = (2 * L - M / r ** 2) / H
w = 1 / (r * r - h * h) ** 2
fac = r * (H + h) ** 2 / H
checks += [f - fac * w, l - sp.diff(g, r) - fac * (2 * sp.diff(w, h) + 2 * w / h), sp.diff(j, r, 2) - sp.diff(m, r) - fac * (sp.diff(w, h, 2) + 2 * sp.diff(w, h) / h), k * k * g.subs(r, H) - 2, k * k * j.subs(r, H) - 1, k * k * (sp.diff(j, r) - m).subs(r, H) + (3 * H * H + h * h) / (H * (H * H - h * h))]
if not all((sp.factor(c) == 0 for c in checks)):
    raise RuntimeError('original finite predicate failed at line 11')
for lam in (sp.Rational(0), sp.Rational(1, 2), sp.Rational(1), sp.Rational(3)):
    W = (sp.exp(-lam * (H - h)) / (H - h) ** 2 - sp.exp(-lam * (H + h)) / (H + h) ** 2) / (4 * h * H)
    T = -H * W
    if not sp.simplify(sp.diff(T, H, 2) - sp.diff(T, h, 2) - 2 / h * sp.diff(T, h)) == 0:
        raise RuntimeError('original finite predicate failed at line 17')

def obs(N, pts, h, r):
    roots = np.arange(4096) * N / 4096
    cos = np.cos(2 * np.pi * (pts[None, :] - roots[:, None]) / N)

    def vals(u):
        S = np.sinh(u / N)
        C0 = np.cosh(u / N)
        den = C0 - cos
        x = np.sum(S / den, axis=1) / N
        xp = np.sum((1 - C0 * cos) / den ** 2, axis=1) / N ** 2
        return (den, x, xp)
    dh, xh, xhp = vals(h)
    dr, xr, xrp = vals(r)
    F = np.exp(np.sum(np.log(dh) - np.log(dr), axis=1))
    return np.array([F.mean(), (F * xh).mean(), (-F * xr).mean(), (F * (xh * xh + xhp)).mean(), (-F * xh * xr).mean(), (F * (xr * xr - xrp)).mean()])
err = 0.0
cases = []
for N, pts in [(3, np.array([0.0, 1.0, 2.0])), (5, np.array([0.0, 0.03, 0.12, 3.0, 4.0])), (7, np.array([0.0, 0.0, 0.03, 0.12, 3.0, 4.0, 6.0]))]:
    for h, H in [(0.5, 1.3), (1.2, 2.1), (2.0, 4.0)]:
        Z = obs(N, pts, h, H)

        def fun(r):
            kk = H - h
            A = (H + h) / (r * r - h * h)
            C = (H - r) / (2 * r * (r + h))
            L = (H * H - h * h) / (r * r - h * h) ** 2
            M = (r * r - H * H) / (r * r - h * h)
            z, zh, zr, zhh, zhr, zrr = obs(N, pts, h, r)
            first = r / H * kk * kk * (A * A * (zhh + 2 * zhr + zrr) - 4 * A * C * (zhr + zrr) + 4 * C * C * zrr + 2 * L / h * zh + (2 * L / r - M / r ** 3) * zr)
            ww = (r * r - h * h) ** (-2)
            wp = 4 * h / (r * r - h * h) ** 3
            wpp = 4 * (r * r + 5 * h * h) / (r * r - h * h) ** 4
            second = r * (ww * zhh + (2 * wp + 2 / h * ww) * zh + (wpp + 2 / h * wp) * z)
            return np.array([first, second])
        ints = quad_vec(fun, H, 130, epsabs=1e-08, epsrel=1e-07)[0]
        direct = 2 * (Z[1] + Z[2]) + ints[0]
        wh = Z[2] / (H * H - h * h) ** 2 - 4 * H * Z[0] / (H * H - h * h) ** 3
        w0 = Z[0] / (H * H - h * h) ** 2
        wave = (H * H - h * h) ** 2 / H * (H * wh + w0 + ints[1])
        err = max(err, abs(direct - wave))
        cases.append(dict(N=N, h=h, H=H, J_over_pi=direct, error=abs(direct - wave)))
if not err < 1e-07:
    raise RuntimeError('original finite predicate failed at line 48')
print(json.dumps(dict(symbolic_rational_identities=len(checks), wave_characteristic_cases=4, periodic_nonstationary_cases=cases, max_wave_error=err), indent=2))
