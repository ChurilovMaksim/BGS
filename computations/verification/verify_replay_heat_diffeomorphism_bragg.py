if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite high-precision pair dissipativity and clock heat Bragg diagnostic replay.
No native asymptotic inference or simulated many-body dynamics."""
import numpy as np, mpmath as mp, json
rng = np.random.default_rng(20261230)
mp.mp.dps = 70

def pair_checks():
    ncases = 0
    worst = mp.mpf('-inf')
    ratio = mp.mpf('0')
    for N in [11, 101, 1001]:
        for delta0 in [0.01, 0.0001, 1e-07]:
            delta = mp.mpf(str(delta0))
            freq = 7

            def phi(x):
                return x + delta * N / (2 * mp.pi * freq) * mp.sin(2 * mp.pi * freq * x / N)

            def dphi(x):
                return 1 + delta * mp.cos(2 * mp.pi * freq * x / N)

            def k(r):
                return mp.pi / N * mp.cot(mp.pi * r / N)
            for i in range(90):
                b = mp.mpf(str(rng.random())) * N
                if i % 3 == 0:
                    r = N * mp.mpf(10) ** (-int(rng.integers(1, 35)))
                elif i % 3 == 1:
                    r = N - N * mp.mpf(10) ** (-int(rng.integers(1, 35)))
                else:
                    r = N * mp.mpf(str(rng.uniform(0.001, 0.999)))
                tt = phi(b + r) - phi(b)
                d = min(tt, N - tt)
                p = (dphi(b + r) + dphi(b)) / 2
                if i % 4 == 0:
                    s = tt + delta * d * mp.mpf(str(rng.uniform(-2, 2)))
                elif i % 4 == 1:
                    s = N * mp.mpf(10) ** (-int(rng.integers(1, 35)))
                elif i % 4 == 2:
                    s = N - N * mp.mpf(10) ** (-int(rng.integers(1, 35)))
                else:
                    s = N * mp.mpf(str(rng.uniform(0.001, 0.999)))
                a = s - tt
                distortion = abs(k(tt) - p * k(r)) * d / delta
                if not distortion < 10:
                    raise RuntimeError('original finite predicate failed at line 28')
                ratio = max(ratio, distortion)
                physical = a * (k(s) - k(tt))
                pred = -abs(a) ** 2 / (d * (d + abs(a)))
                if not physical - pred <= mp.mpf('1e-22') * max(1, abs(physical)):
                    raise RuntimeError('original finite predicate failed at line 31')
                combined = a * (k(s) - p * k(r))
                scaled = combined / delta ** 2
                if not scaled < 50:
                    raise RuntimeError('original finite predicate failed at line 33')
                worst = max(worst, scaled)
                ncases += 1
    return {'high_precision_cases': ncases, 'max_distortion_scaled': float(ratio), 'max_absorbed_pair_upper_scaled': float(worst)}

def coeff(r, s, d):
    a = -2 * np.pi ** 2 * s * r * r
    den = 2j * np.pi * d - 4 * np.pi ** 2 * s * r
    if abs(den) < 1e-15:
        return 1 + 0j
    return (np.exp(a + 0.5 * den) - np.exp(a - 0.5 * den)) / den

def clock_checks():
    rep = []
    for s in [0.03, 0.2, 1.0, 5.0, 20.0]:
        R = max(7, int(np.ceil(np.sqrt(65 / (2 * np.pi ** 2 * s))) + 4))
        rs = np.arange(-R, R + 1)
        amp = np.real(np.array([coeff(r, s, 0.0) for r in rs]))
        a1 = amp[R + 1]
        exact = (1 - np.exp(-4 * np.pi ** 2 * s)) / (4 * np.pi ** 2 * s)
        if not abs(a1 - exact) < 1e-12:
            raise RuntimeError('original finite predicate failed at line 50')
        errs = []
        for N in [101, 401, 1601]:
            L = (N - 1) // 2
            v = np.arange(-L, L + 1) / N
            finite = np.mean(np.exp(-2 * np.pi ** 2 * s * (rs[:, None] ** 2 + 2 * rs[:, None] * v[None, :])), axis=1)
            errs.append(float(np.max(abs(finite - amp))))
        if not (errs[-1] < errs[0] and errs[-1] < 0.002):
            raise RuntimeError('original finite predicate failed at line 57')
        persistent = float(np.sum(amp ** 2) - 1)
        for n in [10, 100, 1000, 10000]:
            cross = sum((coeff(r, s, n) * coeff(-r, s, -n) for r in rs))
            root_pair = 1 + persistent - float(np.real(cross))
            if abs(cross) < 0.25 * persistent:
                break
        if not (root_pair > 1 + 0.5 * persistent and abs(np.imag(cross)) < 1e-10):
            raise RuntimeError('original finite predicate failed at line 64')
        rep.append({'s': s, 'r_cut': R, 'first_Bragg': float(a1), 'persistent_pair_excess': persistent, 'integer_separation': n, 'root_pair_intensity': root_pair, 'finite_diagonal_max_errors': errs})
    return rep
print(json.dumps({'scope': 'finite high-precision cotangent pair bounds and explicit clock limit kernel; not native heated Sine proof', 'pair': pair_checks(), 'clock': clock_checks()}, indent=2))
