if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
rng = np.random.default_rng(20261230)
cases = 0
worst = 0
for n in [7, 17, 41, 97, 211]:
    for _ in range(20):
        a = rng.random(n)
        if _ % 3 == 0:
            a[:n // 3] = 0
        b = max(1, int(rng.integers(1, 4)))
        M = 2 * b * n + 2
        mm = np.arange(1, b * n + 1)
        p = np.exp(2j * np.pi * mm[:, None] * a).sum(axis=1)
        V = (np.abs(p) ** 2).sum() / n ** 2
        d = a[:, None] - a[None, :]
        F = (M + 1) * (np.sinc((M + 1) * d) / np.sinc(d)) ** 2
        bound = 2 * F.sum() / n ** 2
        if not V <= bound + 1e-08:
            raise RuntimeError('original finite predicate failed at line 15')
        worst = max(worst, V / bound)
        cases += 1
print({'Fejer_majorant_cases': cases, 'max_ratio': worst})
