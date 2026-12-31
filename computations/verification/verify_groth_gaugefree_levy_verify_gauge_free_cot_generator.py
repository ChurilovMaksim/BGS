if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
from scipy.integrate import quad
rng = np.random.default_rng(312027)
maxdet = maxshift = maxres = maxcharacter = maxder = maxlin = maxsq = 0.0
cases = 0
for N in (3, 7, 17, 41):
    for mode in ('simple', 'cluster', 'repeated'):
        for _ in range(8):
            if mode == 'simple':
                angles = rng.uniform(-np.pi, np.pi, N)
            elif mode == 'cluster':
                angles = 0.01 * rng.normal(size=N)
            else:
                angles = np.zeros(N)
                angles[N // 2:] = 1.7
            lam = np.exp(1j * angles)
            U = np.diag(lam)
            v = rng.normal(size=N) + 1j * rng.normal(size=N)
            v /= np.linalg.norm(v)
            wt = abs(v) ** 2
            X = rng.uniform(-np.pi, np.pi)
            heights = [0.7, 1.3, 1.1, 2.4]
            shifts = [0.0, 0.0, 0.3, 0.3]
            ws = [np.exp((-h + 1j * s) / N - 1j * X) for h, s in zip(heights, shifts)]
            H = np.array([np.sum(wt * (1 + w * lam) / (1 - w * lam)) for w in ws])
            Y = H[1].imag
            Z = -(H.imag - Y) + 1j * H.real

            def one(u):
                return abs(u - Z[0]) ** 2 / abs(u - Z[1]) ** 2

            def multi(u):
                return one(u) * abs(u - Z[2]) ** 2 / abs(u - Z[3]) ** 2
            for level in (-19.0, -0.2, 0.0, 0.7, 23.0):
                phase = 2 * np.arctan2(1.0, level)
                V = (np.eye(N) + (np.exp(1j * phase) - 1) * np.outer(v, v.conj())) @ U
                det = [np.linalg.det(np.eye(N) - w * V) / np.linalg.det(np.eye(N) - w * U) for w in ws]
                actual = abs(det[0]) ** 2 / abs(det[1]) ** 2 * (abs(det[2]) ** 2 / abs(det[3]) ** 2)
                maxdet = max(maxdet, abs(actual - multi(level + Y)))

            def sym_int(f):
                return quad(lambda t: (f(t / (1 - t)) + f(-t / (1 - t)) - 2) / (1 - t) ** 2, 0, 1, epsabs=1e-08, epsrel=1e-08, limit=250)[0]
            i = sym_int(one)
            res = np.pi * ((Z[0].real - Z[1].real) ** 2 + Z[0].imag ** 2 - Z[1].imag ** 2) / Z[1].imag
            maxres = max(maxres, abs(i - res))
            for off in (0.5, -2.7):
                s = sym_int(lambda u: multi(u + off))
                base = sym_int(multi)
                maxshift = max(maxshift, abs(s - base))
            w = ws[1]
            Hp = np.sum(wt * (-2 * w * lam / N) / (1 - w * lam) ** 2)
            z0 = Z[1]

            def delta(u):
                return 2 * np.real(-1j * Hp / (u - z0))
            for level in (-2.0, 0.01, 2.0):
                z = level - Y
                phase = 2 * np.arctan2(1.0, z)
                V = (np.eye(N) + (np.exp(1j * phase) - 1) * np.outer(v, v.conj())) @ U
                ru = (np.trace(np.linalg.solve(np.eye(N) - w * U, np.eye(N) + w * U)) / N).real
                rv = (np.trace(np.linalg.solve(np.eye(N) - w * V, np.eye(N) + w * V)) / N).real
                maxder = max(maxder, abs(rv - ru - delta(level)))
            li = quad(lambda t: (delta(t / (1 - t)) + delta(-t / (1 - t))) / (1 - t) ** 2, 0, 1, epsabs=1e-08, epsrel=1e-08, limit=250)[0]
            sq = quad(lambda t: (delta(t / (1 - t)) ** 2 + delta(-t / (1 - t)) ** 2) / (1 - t) ** 2, 0, 1, epsabs=1e-08, epsrel=1e-08, limit=250)[0]
            maxlin = max(maxlin, abs(li - 2 * np.pi * Hp.real))
            maxsq = max(maxsq, abs(sq - 2 * np.pi * abs(Hp) ** 2 / z0.imag))
            cases += 1
if not (maxdet < 1e-10 and maxres < 1e-05 and (maxshift < 1e-05) and (maxder < 1e-09) and (maxlin < 1e-05) and (maxsq < 1e-05)):
    raise RuntimeError('original finite predicate failed at line 54')
for n in range(-20, 21):
    i = quad(lambda ph: 2 * (np.sin(n * ph / 2) / np.sin(ph / 2)) ** 2 / 2, 0, 2 * np.pi, epsabs=1e-10)[0]
    maxcharacter = max(maxcharacter, abs(i - 2 * np.pi * abs(n)))
if not maxcharacter < 1e-09:
    raise RuntimeError('original finite predicate failed at line 58')
print(json.dumps(dict(cases=cases, determinant_max_error=maxdet, one_ratio_residue_max_error=maxres, multi_ratio_PV_shift_max_error=maxshift, character_cases=41, character_integral_max_error=maxcharacter, density_derivative_max_error=maxder, density_PV_integral_max_error=maxlin, density_square_integral_max_error=maxsq), indent=2))
