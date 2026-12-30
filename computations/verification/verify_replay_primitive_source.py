if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
rng = np.random.default_rng(20261230)
cases = 0
ratios = 0
worst = 0
for n in [5, 11, 23, 41, 97]:
    for _ in range(20):
        x = rng.uniform(-np.pi, np.pi, n)
        if _ % 3 == 0:
            x[:max(1, n // 3)] = 0
        U = np.diag(np.exp(1j * x))
        eps = 1 / n ** 2
        E = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        E *= eps / np.linalg.norm(E, 2)
        B = U + E
        from scipy.linalg import schur
        T, V = schur(B, output='complex')
        D = np.diag(np.diag(T) / np.abs(np.diag(T)))
        W = V @ D @ V.conj().T
        err = np.linalg.norm(W - U, 'fro')
        worst = max(worst, err / (eps * np.sqrt(n)))
        if not err <= 5 * eps * np.sqrt(n):
            raise RuntimeError('original finite predicate failed at line 14')
        cases += 1
        R = D.conj().T @ T
        chol = np.linalg.cholesky(T.conj().T @ T).conj().T
        if not np.linalg.norm(R - chol, 'fro') < 1e-10:
            raise RuntimeError('original finite predicate failed at line 16')
        alpha = rng.uniform(-np.pi, np.pi)
        h = 2 * np.pi / n
        d = 2 * np.tan((x - alpha) / 2)
        for ui, vi in [(0.2 + 0.7j, -0.8 - 0.8j), (0.5 + 0.2j, 0.5 + 0.9j), (-0.2 - 0.3j, 0.3 - 0.4j)]:
            zu = np.exp(-1j * alpha) * (2j + h * ui) / (2j - h * ui)
            zv = np.exp(-1j * alpha) * (2j + h * vi) / (2j - h * vi)
            left = np.prod((h * ui - d) / (h * vi - d))
            right = ((h * ui - 2j) / (h * vi - 2j)) ** n * np.prod((1 - zu * np.exp(1j * x)) / (1 - zv * np.exp(1j * x)))
            if not abs(left - right) <= 1e-08 * max(1, abs(left)):
                raise RuntimeError('original finite predicate failed at line 21')
            ratios += 1
print({'Cholesky_phase_cases': cases, 'max_scaled_HS_error': worst, 'Möbius_ratio_cases': ratios})
