if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
from pathlib import Path
rng = np.random.default_rng(9071)
checks = []
for N in [1, 3, 5, 7]:
    L = (N - 1) // 2
    for trial in range(3):
        theta = 2 * np.pi * (np.arange(N) + rng.uniform(-0.45, 0.45, N)) / N
        z = np.exp(1j * theta)
        a = 0.3 + 0.1 * trial
        c = a + 0.55
        t = 0.65 / N
        A = np.exp(-(c + a) / N)
        C = np.exp(-(c - a) / N)
        k = (A - C) ** 2 * (1 - A * C) ** 2 / (A * C * (1 - A * A) * (1 - C * C))
        base = np.exp(-2 * a) * (1 + (A - C) ** 2 * (1 - C ** (2 * N)) / ((1 - A * A) * (1 - C * C)))
        ell = np.arange(-L, L + 1)
        q = np.arange(-150, 151)
        V = z[:, None] ** ell[None, :]
        coeff = np.linalg.solve(V, z[:, None] ** q[None, :])
        E = coeff * np.exp(-t * (q[None, :] ** 2 - ell[:, None] ** 2) / (2 * N))

        def trace(d, tt):
            js = np.arange(max(-L, L + 1 - d), L + 1)
            return np.sum(coeff[js + L, js + d + 150] * np.exp(-tt * (d * d + 2 * d * js) / (2 * N)))
        d = np.arange(1, 151 - L)
        s1 = np.array([trace(D, t + 2 * a / D) for D in d])
        s2 = np.array([trace(D, t + 2 * c / D) for D in d])
        prediction = base + k * np.sum(np.exp(-2 * c * d / N) * abs(s1) ** 2 - np.exp(-2 * a * d / N) * abs(s2) ** 2)
        M = 512
        ang = 2 * np.pi * np.arange(M) / M
        T = C / A
        v0 = (A - C) * (1 - A * C) / (A * (1 - A * A))
        r = q[:, None] - ell[None, :]
        fourier = T * (r == 0) + v0 * A ** abs(r)
        direct = np.exp(-2 * a) * np.mean([np.linalg.det(E @ (fourier * np.exp(-1j * r * u))) for u in ang])
        er = abs(direct - prediction)
        if not er < 3e-10:
            raise RuntimeError((N, trial, prediction, direct, er))
        ac = np.poly(z)
        H = [1.0 + 0j]
        for D in range(1, 2000):
            H.append(-sum((ac[j] * H[D - j] for j in range(1, min(D, N) + 1))))

        def secular(D, tt):
            j = np.arange(min(D, N))
            vals = np.array([sum((ac[g] * H[D - g] for g in range(J + 1))) for J in j])
            return np.sum(vals * np.exp(-tt * D * (N + D - 1 - 2 * j) / (2 * N)))
        d = np.arange(1, 2000)
        s1 = np.array([secular(D, 2 * a / D) for D in d])
        s2 = np.array([secular(D, 2 * c / D) for D in d])
        pred0 = base + k * np.sum(np.exp(-2 * c * d / N) * abs(s1) ** 2 - np.exp(-2 * a * d / N) * abs(s2) ** 2)
        zgrid = np.exp(1j * ang[:, None]) * z[None, :]
        direct0 = np.exp(-2 * a) * np.mean(np.prod(abs((1 - C * zgrid) / (1 - A * zgrid)) ** 2, axis=1))
        if not abs(pred0 - direct0) < 3e-10:
            raise RuntimeError('original finite predicate failed at line 45')
        h = a
        R = c + 0.7
        r = np.exp(-h / N)
        beta2 = 4 * np.sinh(h / N) ** 2 * abs(s1) ** 2
        lhs = np.exp(-2 * h) + np.sum(beta2 * np.exp(-2 * R * d / N))
        product = np.exp(-2 * h) * np.prod(abs((1 - np.exp(-(R - h) / N) * zgrid) / (1 - np.exp(-(R + h) / N) * zgrid)) ** 2, axis=1)
        p = (z[:, None] ** d).sum(axis=0)
        expo = -2 * h - 2 * np.real(np.exp(1j * ang[:, None] * d) @ (p / d * (np.exp(-(R - h) * d / N) - np.exp(-(R + h) * d / N))))
        if not np.max(abs(np.exp(expo) - product)) < 1e-10:
            raise RuntimeError('original finite predicate failed at line 54')
        if not abs(lhs - np.mean(product)) < 1e-10:
            raise RuntimeError('original finite predicate failed at line 55')
        h2 = h + 0.02
        B1 = np.conj(ac[-1]) * np.exp(-h) * np.prod((1 - np.exp(h / N) * zgrid) / (1 - np.exp(-h / N) * zgrid), axis=1)
        B2 = np.conj(ac[-1]) * np.exp(-h2) * np.prod((1 - np.exp(h2 / N) * zgrid) / (1 - np.exp(-h2 / N) * zgrid), axis=1)
        if not np.max(abs(abs(B1) - 1)) < 1e-12:
            raise RuntimeError('original finite predicate failed at line 59')
        radial = float(np.mean(abs(B1 - B2) ** 2))
        if not radial <= 40 * 0.02:
            raise RuntimeError('original finite predicate failed at line 61')

        def gram(D, Q):
            vals = [sum((ac[g] * H[D - g] for g in range(J + 1))) for J in range(min(D, N))]
            return sum((v * np.conj(w) for j, v in enumerate(vals) for k_, w in enumerate(vals) if j + k_ == N + D - 1 - Q))
        sea = np.arange(N)
        den = np.linalg.det(z[:, None] ** sea[None, :])
        max_gram = 0.0
        gram_count = 0
        for M_ in range(2, 2 * N + 5):
            for n in range(max(1, M_ - N + 1), M_):
                G = gram(M_, n) - gram(n, M_)
                Eblock = 0j
                for i in range(N - (M_ - n)):
                    j = i + M_ - n
                    if i + M_ >= N and i - n < 0:
                        ex = sea.copy()
                        ex[i] = i + M_
                        ex[j] = i - n
                        Eblock += np.linalg.det(z[:, None] ** ex[None, :]) / den
                max_gram = max(max_gram, abs(G - Eblock))
                gram_count += 1
        if not max_gram < 2e-10:
            raise RuntimeError('original finite predicate failed at line 78')
        checks.append(dict(N=N, trial=trial, heated_ratio_error=float(er), zero_ratio_error=float(abs(pred0 - direct0)), radial_identity_error=float(abs(lhs - np.mean(product))), radial_modulus=radial, gram_error=float(max_gram), gram_count=gram_count))
res = dict(status='PASS', checks=checks)
print(json.dumps(res, indent=2))
