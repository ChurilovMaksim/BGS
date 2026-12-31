if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import random, numpy as np
rng = random.Random(30122026)

def mul(a, b, D):
    c = [Q(0)] * (D + 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:D + 1 - i]):
            c[i + j] += x * y
    return c

def compose(f, g, D):
    out = [Q(0)] * (D + 1)
    power = [Q(1)] + [Q(0)] * D
    for a in f:
        out = [x + a * y for x, y in zip(out, power)]
        power = mul(power, g, D)
    return out

def inv(a, D):
    out = [1 / a[0]]
    for n in range(1, D + 1):
        out.append(-sum((a[j] * out[n - j] for j in range(1, min(n, len(a) - 1) + 1))) / a[0])
    return out
checks = 0
for _ in range(60):
    D = 9
    F = [Q(1, 2)] + [Q(rng.randrange(-3, 4), 17) for j in range(4)]
    g = [Q(rng.randrange(-5, 6), 19) for j in range(5)]
    psi = [Q(0)] * (D + 2)
    for j in range(D + 1):
        psi = [Q(0)] + compose(F, psi, D)
    phi = psi[1:]
    deriv = [Q(0)] + [j * phi[j] for j in range(1, D + 1)]
    quot = mul(deriv, inv(phi, D), D)
    quot[0] += 1
    rhs = mul(compose(g, psi, D), quot, D)
    powF = [Q(1)] + [Q(0)] * D
    for p in range(D + 1):
        lhs = mul(g, powF, D)[p]
        if not lhs == rhs[p]:
            raise RuntimeError('original finite predicate failed at line 30')
        checks += 1
        powF = mul(powF, F, D)
print({'exact_multiplier_Lagrange_cases': checks})
rg = np.random.default_rng(42)
cases = 0
worst = 0
for n in [11, 23, 41]:
    for _ in range(3):
        th = rg.uniform(-np.pi, np.pi, n)
        if _ % 3 == 0:
            th[:n // 3] = 0
        k = 0.5
        A = 2.0
        ps = np.arange(max(1, n // 4), n + 1)
        rho = 0.997
        grid = 2048
        zz = rho * np.exp(2j * np.pi * np.arange(grid) / grid)
        v, w = np.polynomial.legendre.leggauss(8)
        w = w / 2
        eps = 0.03
        total = 0
        for p in ps:
            a = k * p / n
            C = np.zeros(grid, complex)
            for vv, ww in zip(v, w):
                z = zz[:, None] * np.exp(-(A + a * vv) / n + 1j * th[None, :])
                C += ww * np.mean((1 + z) / (1 - z), axis=1)
            g = eps * (1 + zz) / 2
            coef = np.fft.fft(g * np.exp(-k * p * C / n))[p] / grid / rho ** p
            total += abs(coef) ** 2
        worst = max(worst, total / eps ** 2)
        if not total / eps ** 2 < 20:
            raise RuntimeError('original finite predicate failed at line 49')
        cases += 1
print({'moving_multiplier_spectral_cases': cases, 'max_normalized_band_mass': worst})
