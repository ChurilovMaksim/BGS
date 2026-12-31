if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
rng = np.random.default_rng(12831)
checks = 0
low = 0
maxerr = 0
wrong = 0
for N in [2, 3, 5, 7, 9]:
    for j in range(24):
        h = float(rng.uniform(0.8, 5.1))
        eig = np.exp(1j * rng.uniform(-np.pi, np.pi, N))
        if N >= 3:
            eig[1] = eig[0]
        w = rng.dirichlet(np.ones(N))
        v = np.sqrt(w) * np.exp(1j * rng.uniform(-np.pi, np.pi, N))
        P = np.outer(v, v.conj())
        U = np.diag(eig)
        M = int(np.ceil(19 * N / h))
        L = 2 ** int(np.ceil(np.log2(M + 1)))
        z = np.exp(2j * np.pi * np.arange(L) / L)
        matrices = (np.eye(N)[None, :, :] + (z[:, None, None] - 1) * P[None, :, :]) @ U
        spec = np.linalg.eigvals(matrices)
        ms = np.arange(1, M + 1)
        samples = (spec[:, :, None] ** ms[None, None, :]).sum(axis=1) / N
        coefs = np.fft.fft(samples, axis=0) / L
        prods = []
        for m in ms:
            c = coefs[:m + 1, m - 1]
            deriv = np.arange(m + 1) @ c
            if not abs(deriv - m * (w @ eig ** m) / N) < 2e-08:
                raise RuntimeError('original finite predicate failed at line 22')
            val = 4 * np.pi * np.sum(abs(np.cumsum(c[1:][::-1])) ** 2)
            prods.append(val)
        lhs = 2 * np.dot(np.exp(-2 * h * ms / N), prods)
        origin = np.exp(2j * np.pi * np.arange(2048) / 2048)
        R = np.exp(-h / N) * eig[None, :] * origin[:, None]
        H = (1 + R) / (1 - R) @ w
        der = -2 * R / (N * (1 - R) ** 2) @ w
        rhs = float(np.mean(2 * np.pi * abs(der) ** 2 / H.real))
        err = abs(lhs - rhs)
        if not err < 3e-07 * (1 + rhs):
            raise RuntimeError('original finite predicate failed at line 33')
        maxerr = max(maxerr, err)
        if not lhs <= 2 * np.pi / h ** 2 * (1 + 1e-08):
            raise RuntimeError('original finite predicate failed at line 35')
        wrong += abs(lhs / 2 - rhs) > 1e-07
        eta = 1 / h
        T = min(int(eta * N), M)
        if not sum(prods[:T]) <= np.pi * np.e ** 2 * eta ** 2 * (1 + 1e-08):
            raise RuntimeError('original finite predicate failed at line 39')
        checks += 1
        low += T > 0
print(json.dumps(dict(quadratic_parseval=checks, positive_lowband=low, max_error=maxerr, wrong_one_sided_rejected=int(wrong), pass_all=True), indent=2))
