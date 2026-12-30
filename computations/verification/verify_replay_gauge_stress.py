if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, itertools, json
from pathlib import Path
rng = np.random.default_rng(1285)
res = []
p = 3
H = np.array([1.7, 1.9, 2.1])
h = np.array([0.45, 0.6, 0.75])
s = np.array([-0.02, 0.001, 0.02])
inds = list(itertools.combinations(range(2 * p), p))
for N in [11, 101, 1001]:
    A = np.exp((-H + 1j * s) / N)
    C = np.exp((-h + 1j * s) / N)
    cand = np.r_[C, 1 / np.conj(C)]
    for mode in ['clock', 'cluster', 'mixed', 'irregular']:
        if mode == 'clock':
            theta = 2 * np.pi * np.arange(N) / N
        elif mode == 'cluster':
            theta = np.zeros(N)
        elif mode == 'mixed':
            theta = np.r_[np.zeros(N // 2), 2 * np.pi * np.arange(N - N // 2) / (N - N // 2)]
        else:
            theta = rng.uniform(-np.pi, np.pi, N)
        x = np.r_[np.linspace(-15, 15, 101), np.linspace(-N / 2, N / 2, 101)]
        z = np.exp(2j * np.pi * x / N)[:, None] * np.exp(1j * theta)[None, :]
        w = np.exp(-1 / N) * z
        Cref = np.mean((1 + w) / (1 - w), axis=1)
        P = (1 - np.exp(-2 / N)) / abs(1 - w) ** 2
        grad2 = np.sum(abs(2j / N * w / (1 - w) ** 2) ** 2, axis=1) / N ** 2
        grad_ratio = np.max(grad2 / Cref.real)
        if not grad_ratio < 3:
            raise RuntimeError('original finite predicate failed at line 22')
        max_raw = -np.inf
        max_g = -np.inf
        for I in inds:
            sig = (sum((s[i % p] for i in I)) - sum(s)) / 2
            T = sorted(((j + p) % (2 * p) for j in range(2 * p) if j not in I))
            sigT = (sum((s[i % p] for i in T)) - sum(s)) / 2
            if not abs(sig + sigT) < 1e-14:
                raise RuntimeError('original finite predicate failed at line 28')
            if not sum((i >= p for i in I)) == sum((i >= p for i in T)):
                raise RuntimeError('original finite predicate failed at line 29')
            ell = sum((np.log(abs(1 - c * z)).sum(axis=1) for c in cand[list(I)])) - sum((np.log(abs(1 - a * z)).sum(axis=1) for a in A))
            max_raw = max(max_raw, float(np.max(ell)))
            max_g = max(max_g, float(np.max(ell - sig * Cref.imag + 0.01 * Cref.real)))
        if not max_g < 15:
            raise RuntimeError((N, mode, max_g))
        res.append(dict(N=N, mode=mode, gradient_ratio=float(grad_ratio), max_ungauged_log=float(max_raw), max_gauged_damped_log=float(max_g)))
gauss = []
for N in [11, 31]:
    for mode in ['clock', 'cluster', 'mixed']:
        if mode == 'clock':
            theta = 2 * np.pi * np.arange(N) / N
        elif mode == 'cluster':
            theta = np.zeros(N)
        else:
            theta = np.r_[np.zeros(N // 2), 2 * np.pi * np.arange(N - N // 2) / (N - N // 2)]
        U = np.diag(np.exp(1j * theta))
        values = []
        for trial in range(120):
            M = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))) / np.sqrt(2 * N)
            G = (M + M.conj().T) / np.sqrt(2)
            lam, Q = np.linalg.eigh(G)
            V = Q * np.exp(1j * np.sqrt(0.8 / N) * lam) @ Q.conj().T @ U
            roots = np.linalg.eigvals(V)
            z = roots * np.exp(2j * np.pi * (np.sqrt(N) / 3) / N)
            w = np.exp(-1 / N) * z
            values.append(np.mean((1 + w) / (1 - w)))
        Cvals = np.array(values)
        X = Cvals.real
        Y = Cvals.imag
        pair_bound = max((np.mean(np.exp(sigma * (Y - Y.mean()) - 0.01 * X)) for sigma in [-0.03, 0.03]))
        if not pair_bound < 2:
            raise RuntimeError('original finite predicate failed at line 53')
        gauss.append(dict(N=N, mode=mode, mean_X=float(X.mean()), variance_Y=float(Y.var()), centered_damped_exp=float(pair_bound)))
out = dict(status='PASS', pointwise_stress=res, static_gaussian_diagnostic=gauss)
print(json.dumps(out, indent=2))
