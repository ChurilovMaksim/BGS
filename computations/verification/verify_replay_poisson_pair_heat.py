if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
from pathlib import Path
rng = np.random.default_rng(907)
checks = []
for N in [1, 3, 5, 7]:
    L = (N - 1) // 2
    for trial in range(3):
        theta = 2 * np.pi * (np.arange(N) + rng.uniform(-0.35, 0.35, N)) / N
        z = np.exp(1j * theta)
        a = 0.7 + 0.5 * trial
        t = 0.6 / N
        ell = np.arange(-L, L + 1)
        q = np.arange(-120, 121)
        V = z[:, None] ** ell[None, :]
        C = np.linalg.solve(V, z[:, None] ** q[None, :])
        E = C * np.exp(-t * (q[None, :] ** 2 - ell[:, None] ** 2) / (2 * N))

        def trace(d, tt):
            js = np.arange(max(-L, L + 1 - d), L + 1)
            return np.sum(C[js + L, js + d + 120] * np.exp(-tt * (d * d + 2 * d * js) / (2 * N)))
        ds = np.arange(1, 121 - L)
        s = np.array([trace(d, t) for d in ds])
        shifted = np.array([trace(d, t + 2 * a / d) for d in ds])
        base = 1 + 2 / N ** 2 * np.exp(-2 * a / N) * (1 - np.exp(-2 * a)) / (1 - np.exp(-2 * a / N)) ** 2
        predicted = base + 2 / N ** 2 * np.sum(np.exp(-2 * a * ds / N) * abs(s) ** 2 - abs(shifted) ** 2)
        M = 384
        angles = 2 * np.pi * np.arange(M) / M
        K = np.exp(1j * angles[:, None] * ell) @ E @ np.exp(-1j * q[:, None] * angles)
        rho = np.diag(K)
        g = (1 - np.exp(-2 * a / N)) / (1 - 2 * np.exp(-a / N) * np.cos(angles) + np.exp(-2 * a / N)) / N
        gcorr = np.fft.ifft(abs(np.fft.fft(g)) ** 2).real / M
        G = gcorr[(np.arange(M)[:, None] - np.arange(M)[None, :]) % M]
        direct = np.mean(g * g) * np.mean(rho) + np.mean(G * (rho[:, None] * rho[None, :] - K * K.T))
        err = abs(direct - predicted)
        if not err < 2e-10:
            raise RuntimeError((N, trial, direct, predicted, err))
        ac = np.poly(z)
        H = [1.0 + 0j]
        for d in range(1, 1000):
            H.append(-sum((ac[k] * H[d - k] for k in range(1, min(d, N) + 1))))

        def secular(d, tt):
            j = np.arange(min(d, N))
            vals = np.array([sum((ac[k] * H[d - k] for k in range(g + 1))) for g in j])
            return np.sum(vals * np.exp(-tt * d * (N + d - 1 - 2 * j) / (2 * N)))
        errhook = max((abs(secular(d, t) - trace(d, t)) for d in range(1, 81)))
        if not errhook < 1e-10:
            raise RuntimeError('original finite predicate failed at line 46')
        onshell = sum((abs(secular(d, 2 * a / d)) ** 2 for d in range(1, 1000)))
        expected = N * N * (base - 1) / 2
        if not abs(onshell - expected) < 1e-08:
            raise RuntimeError('original finite predicate failed at line 49')
        X = np.sum((1 - np.exp(-2 * a / N)) / (1 - 2 * np.exp(-a / N) * np.cos(angles[:, None] - theta) + np.exp(-2 * a / N)) / N, axis=1)
        p = z[:, None] ** np.arange(1, 1000)
        fourier = base + 2 / N ** 2 * (np.sum(np.exp(-2 * a * np.arange(1, 1000) / N) * abs(p.sum(axis=0)) ** 2) - onshell)
        if not abs(np.mean(X * X) - fourier) < 1e-10:
            raise RuntimeError('original finite predicate failed at line 54')
        checks.append(dict(N=N, trial=trial, determinant_error=float(err), hook_error=float(errhook), onshell_error=float(abs(onshell - expected)), zero_time_error=float(abs(np.mean(X * X) - fourier))))
count = 0
for N in range(1, 31, 2):
    for d in range(1, 151):
        for j in range(min(d, N)):
            for k in range(min(d, N)):
                Q = N + d - 1 - j - k
                J = N - 1 - k
                K = N - 1 - j
                if not (0 <= J < min(N, Q) and 0 <= K < min(N, Q)):
                    raise RuntimeError('original finite predicate failed at line 63')
                if not (N + Q - 1 - J - K, N - 1 - K, N - 1 - J) == (d, j, k):
                    raise RuntimeError('original finite predicate failed at line 64')
                count += 1
for N in [1, 3, 5, 7, 9]:
    d = np.arange(1, 501)
    for t in [0.1 / N, 1 / N]:
        a = 0.8
        s = 0.0
        indiv = []
        for D in d:
            j = np.arange(min(D, N))
            Q = N + D - 1 - 2 * j
            val = np.sum(np.exp(-t * D * Q / N) * (np.exp(-2 * a * D / N) - np.exp(-2 * a * Q / N)))
            s += val
            indiv.append(val)
        if not abs(s) < 1e-10:
            raise RuntimeError('original finite predicate failed at line 76')
        if N > 1:
            if not max(abs(np.asarray(indiv))) > 0.1:
                raise RuntimeError('original finite predicate failed at line 77')
result = dict(status='PASS', checks=checks, involution_count=count, haar_global_cases=10)
print(json.dumps(result, indent=2))
