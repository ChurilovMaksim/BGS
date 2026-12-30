if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
import math
cases = 0
worst = 1000
for K in [7, 11, 23, 41]:
    for M in [20, 41, 97, 211]:
        N = K * M
        h = 2 * np.pi / N
        centers = (np.arange(K) + 0.17) / K
        jitter = np.linspace(-0.4, 0.4, M) * N ** (-3)
        angles = (centers[:, None] + jitter[None, :]).ravel()
        phi = lambda x: x + N ** (-1 / 3) * np.sin(2 * np.pi * x) / (2 * np.pi)
        ta = phi(angles)
        tc = phi(centers)
        for center in tc[:min(K, 7)]:
            for off in [-0.008, 0, 0.008]:
                alpha = center + off / N
                nodes = 2 / h * np.tan(np.pi * (ta - alpha))
                for z, w in [(2j, 1j), (2.1j, 0.1 + 1j), (2j, -0.1 + 1j)]:
                    lp = np.log(np.abs(z - nodes) / np.abs(w - nodes)).sum()
                    if not lp >= M * np.log(1.7) - 10 * np.log(K):
                        raise RuntimeError('original finite predicate failed at line 20')
                    worst = min(worst, lp / M)
                    cases += 1
print({'cluster_ratio_cases': cases, 'min_log_ratio_per_cluster': worst})
