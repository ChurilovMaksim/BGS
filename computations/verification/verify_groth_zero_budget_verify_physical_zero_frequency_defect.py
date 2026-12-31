"""Finite conditional-variance, smoothing, low-frequency and rare-cluster controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import cmath
import math
import random
import json

def run():
    rng = random.Random(631217)
    finite = smoothing = cluster = mix = defect = rare = 0
    worst = 0.0
    for P in (17, 23, 31, 43):
        for H in (2, 3, 5, 7):
            rs = [rng.randrange(P) for _ in range(P)]
            moment = [sum((cmath.exp(2j * math.pi * h * x / P) for x in rs)) / P for h in range(H + 1)]
            values = []
            for j in range(P):
                direct = sum((abs(sum((cmath.exp(2j * math.pi * k * (j - x) / P) for k in range(H)))) ** 2 / H / P for x in rs))
                four = 1 + 2 * sum(((1 - h / H) * (moment[h] * cmath.exp(-2j * math.pi * h * j / P)).real for h in range(1, H)))
                if not abs(direct - four) < 1e-12:
                    raise RuntimeError('original finite predicate failed at line 24')
                values.append(direct)
                finite += 1
            q = sum(((x - 1) ** 2 for x in values)) / P
            ref = 2 * sum(((1 - h / H) ** 2 * abs(moment[h]) ** 2 for h in range(1, H)))
            if not abs(q - ref) < 2e-13:
                raise RuntimeError('original finite predicate failed at line 28')
            if not ref <= 2 * sum((abs(moment[h]) ** 2 for h in range(1, H + 1))) + 1e-13:
                raise RuntimeError('original finite predicate failed at line 29')
            smoothing += 1
    for N in range(2, 81):
        xs = [F(rng.randrange(10), 5) for i in range(N)]
        mean = sum(xs) / N
        var = sum(((x - mean) ** 2 for x in xs)) / N
        if not var == sum((x * x for x in xs)) / N - mean * mean >= 0:
            raise RuntimeError('original finite predicate failed at line 37')
        mix += 1
        for a, b in ((1, 4), (2, 9), (-3, 6)):
            mass = F(N, 17)
            rho = F(rng.randrange(-100, 101), 100)
            val = mass * (a * a + 2 * a * b * rho + b * b)
            if not val >= 0:
                raise RuntimeError('original finite predicate failed at line 43')
            defect += 1
    for n in (257, 1021, 4099, 16411, 65537):
        R = math.isqrt(n)
        if not abs(R ** 2 / n - 1) < 2 / math.sqrt(n) + 1 / n:
            raise RuntimeError('original finite predicate failed at line 50')
        for j in (1, 2, 3, 5, 7):
            if R > 2 * j + 2:
                counts = R * (R - 1) / n
                if not (counts <= 1 and 1 - counts <= 3 / math.sqrt(n) + 1 / n):
                    raise RuntimeError('original finite predicate failed at line 56')
                rare += 1
        cluster += 1
    if not (2 * F(1, 3) == F(2, 3) and F(8, 3) * F(3, 8) == 1):
        raise RuntimeError('original finite predicate failed at line 59')
    return dict(cyclic_finite_fourier_observations=finite, exact_smoothing_variances=smoothing, exact_mixing_variances=mix, positive_defect_gram_tests=defect, finite_compensated_cluster_sizes=cluster, rare_mass_and_seams=rare)
if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True))
