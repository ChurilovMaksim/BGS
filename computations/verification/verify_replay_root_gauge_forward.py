if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
import math
rng = np.random.default_rng(20261230)
count = 0
tvchecks = 0
ratio = 0
shiftchecks = 0
for n in [21, 41, 97, 211]:
    h = 2 * np.pi / n
    for L in [2.0, 5.0, 8.0]:
        if h * L > 1:
            continue
        for _ in range(10):
            th = rng.uniform(-np.pi, np.pi, n)
            if _ % 3 == 0:
                th[:n // 4] = 0
            root = np.linspace(0, n, 30000, endpoint=False)
            a = 2 / h * np.tan((th[None, :] - h * root[:, None]) / 2)
            F = a / (1 + a * a)
            yt = np.where(abs(a) > L, F, 0).sum(axis=1)
            bound = 4 * L / (1 + L * L)
            tv = np.abs(np.diff(yt, append=yt[0])).sum() / n
            if not tv <= bound + 1e-08:
                raise RuntimeError('original finite predicate failed at line 20')
            tvchecks += 1
            for s in [0.2, 1.1]:
                xx = root + s * yt
                for k in [1, 3, 7]:
                    g = np.exp(2j * np.pi * k * xx / n)
                    if not abs(g.mean()) <= s * bound + 0.001:
                        raise RuntimeError('original finite predicate failed at line 26')
                    count += 1
            for j in [17, 241, 970]:
                aa = a[j]
                far = aa[abs(aa) > L]
                z = 0.1 + 0.4j
                w = -0.2 - 0.5j
                lhs = np.sum(np.log(1 - z / far) - np.log(1 - w / far)) if len(far) else 0
                e = lhs + (z - w) * np.sum(far / (1 + far * far))
                if not abs(e) <= 3 * np.sum(1 / (far * far)) + 1e-12:
                    raise RuntimeError('original finite predicate failed at line 32')
                ratio += 1
                u = 0.31
                loc = aa[abs(aa) <= L]
                actual = 2 / h * np.tan(np.arctan(h * loc / 2) - h * u / 2)
                if not np.max(np.abs(actual - (loc - u)), initial=0) <= h * h * (1 + L * L) * 3:
                    raise RuntimeError('original finite predicate failed at line 35')
                shiftchecks += len(loc)
print({'BV_tail_cases': tvchecks, 'pushforward_Fourier_cases': count, 'far_ratio_cases': ratio, 'local_shift_nodes': shiftchecks})
