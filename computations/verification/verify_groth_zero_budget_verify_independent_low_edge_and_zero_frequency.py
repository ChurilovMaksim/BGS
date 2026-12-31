"""Independent polynomial summation of the exact 32 low-band certificates and pair normalization."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math
import cmath
import json
import random

def main():
    rng = random.Random(310556)

    def poly_sum(f, d, lo, hi):
        if hi < lo:
            return 0
        n = hi - lo + 1
        if n < d + 1:
            return sum((f(i) for i in range(lo, hi + 1)))
        difs = [f(lo + i) for i in range(d + 1)]
        ans = 0
        for k in range(d + 1):
            ans += math.comb(n, k + 1) * difs[0]
            difs = [difs[t + 1] - difs[t] for t in range(len(difs) - 1)]
        return ans

    def numerator(n, h=None):
        ramp = lambda x: max(0, n - abs(4 * x - 6 * n)) ** 2
        cuts = {0, 2 * n + 1}
        for p in (5, 6, 7):
            cuts.add(p * n // 4 + 1)
            if h is not None:
                cuts.add(p * n // 4 + 1 - h)
        cuts = sorted((c for c in cuts if 0 <= c <= 2 * n + 1))
        f = (lambda x: ramp(x) * ramp(x + h)) if h is not None else ramp
        return sum((poly_sum(f, 4 if h is not None else 2, x, y - 1) for x, y in zip(cuts, cuts[1:])))
    direct = 0
    for n in (41, 43, 59, 101, 41 ** 2):
        vals = [max(0, n - abs(4 * i - 6 * n)) ** 2 for i in range(2 * n + 1)]
        if not sum(vals) == numerator(n):
            raise RuntimeError('original finite predicate failed at line 35')
        for h in sorted({0, 1, n // 8, n // 3, n // 2, *[rng.randrange(n) for _ in range(11)]}):
            if not numerator(n, h) == sum((a * b for a, b in zip(vals, vals[h:]))):
                raise RuntimeError('original finite predicate failed at line 37')
            direct += 1
    bounds = []
    delta = F(965, 10 ** 7)
    for lev in range(1, 33):
        n = 41 ** lev
        T = 5 * n // 41
        norm = numerator(n)
        lb = sum((F(2 * n * numerator(n, j * T), norm ** 2) * (1 - 2 * F(22, 7) * j * delta) ** 2 for j in range(1, 5)))
        if not (lb > F(461, 100) and lb > 51 * F(5, 56)):
            raise RuntimeError('original finite predicate failed at line 42')
        bounds.append(lb)
    if not 4 * F(1, 4) * (F(1, 8) - F(1, 28)) == F(5, 56):
        raise RuntimeError('original finite predicate failed at line 44')
    if not (2 * F(36, 4) * F(1, 5) == F(18, 5) and F(18, 5) - F(5, 56) == F(983, 280)):
        raise RuntimeError('original finite predicate failed at line 45')
    pairs = 0
    worst = 0.0
    spectral = 0
    for n in (7, 9, 13, 17, 25, 41):
        raw = [max(0, n - abs(4 * m - 6 * n)) ** 2 for m in range(2 * n + 1)]
        weights = [s / sum(raw) for s in raw]
        aut = [sum((a * b for a, b in zip(weights, weights[h:]))) for h in range(len(weights))]
        for trial in range(10):
            xs = [0.0] * n if trial == 0 else [i for i in range(n)] if trial == 1 else [rng.randrange(n * 3) / 3 for _ in range(n)]
            trace = lambda h: sum((cmath.exp(2j * math.pi * h * x / n) for x in xs))
            L = sum((2 * aut[h] * abs(trace(h)) ** 2 / n for h in range(1, len(weights))))
            phi = lambda y: sum((w * cmath.exp(2j * math.pi * m * y / n) for m, w in enumerate(weights)))
            pair = sum((abs(phi(x - y)) ** 2 / n for i, x in enumerate(xs) for j, y in enumerate(xs) if i != j))
            err = abs(pair - (L + n * aut[0] - 1))
            worst = max(worst, err)
            pairs += 1
            if not err < 1e-10:
                raise RuntimeError('original finite predicate failed at line 57')
            for eta in (0.14, 0.29, 0.49):
                k = int(eta * n)
                M = 2 * k + 3
                coeff = {h: (1 - abs(h) / (eta * n)) * trace(h) / n for h in range(-k, k + 1)}
                vals = [sum((a * cmath.exp(2j * math.pi * v * h / M) for h, a in coeff.items())) for v in range(M)]
                lhs = sum((abs(v - 1) ** 2 for v in vals)) / M
                if not abs(lhs - 2 * sum((abs(coeff[h]) ** 2 for h in range(1, k + 1)))) < 1e-10:
                    raise RuntimeError('original finite predicate failed at line 63')
                spectral += 1
    print(json.dumps({'native_32_certificates': len(bounds), 'minimum_lower': float(min(bounds)), 'minimum_level': bounds.index(min(bounds)) + 1, 'exact_direct_piece_checks': direct, 'labelled_pair_identity_cases': pairs, 'max_pair_err': worst, 'zero_frequency_variance_checks': spectral, 'benchmarks': ['5/56', '18/5', '983/280']}, sort_keys=True))
if __name__ == '__main__':
    main()
