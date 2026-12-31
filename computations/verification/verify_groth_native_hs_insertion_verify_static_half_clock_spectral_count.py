if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
from scipy.linalg import schur
rng = np.random.default_rng(41197)
checks = 0
bad = 0
maxerr = 0
for n in [3, 5, 7, 9, 13]:
    for _ in range(10):
        a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        U = np.linalg.qr(a)[0]
        r = int(rng.integers(1, n))
        T, V = schur(U[:r, :r], output='complex')
        for j in range(r):
            v = np.zeros(n, complex)
            v[:r] = V[:, j]
            lam = T[j, j]
            err = abs(np.linalg.norm(U @ v - lam * v) ** 2 - (1 - abs(lam) ** 2))
            if not err < 1e-12:
                raise RuntimeError('original finite predicate failed at line 11')
            maxerr = max(err, maxerr)
            checks += 1
        if np.linalg.norm(T - np.diag(np.diag(T))) > 1e-06:
            bad += 1
clockchecks = 0
maxdiff = 0
for N in [11, 23, 41, 97]:
    h = np.arange(2 * N + 12)
    x = 2 * h / N
    w = np.zeros(len(h))
    a, b = (1.1, 1.9)
    selected = (x > a) & (x < b)
    w[selected] = np.exp(-1 / ((x[selected] - a) * (b - x[selected])))
    for rad in [0.6, 0.99, 1]:
        for theta in [0, 0.003, 0.4, 2.4]:
            z = rad * np.exp(1j * theta)
            F = sum(w * z ** h)
            seq = w.copy()
            for k in range(1, 6):
                seq = np.r_[seq, 0] - np.r_[0, seq]
                G = sum(seq * z ** np.arange(len(seq)))
                err = abs((1 - z) ** k * F - G)
                if not err < 1e-11:
                    raise RuntimeError('original finite predicate failed at line 24')
                maxdiff = max(maxdiff, err)
                clockchecks += 1
gram = 0
maxg = 0
for n in [2, 3, 4]:
    for _ in range(4):
        k = 5
        W = []
        Z = []
        for i in range(k):
            W.append(np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0])
            Z.append(np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0])
        A = sum((np.kron(np.kron(w, w.conj()), np.kron(z, z.conj())) for w, z in zip(W, Z))) / k
        lhs = np.linalg.norm(A, 'fro') ** 2
        rhs = sum((abs(np.trace(W[i].conj().T @ W[j])) ** 2 * abs(np.trace(Z[i].conj().T @ Z[j])) ** 2 for i in range(k) for j in range(k))) / k ** 2
        err = abs(lhs - rhs)
        if not err < 1e-11:
            raise RuntimeError('original finite predicate failed at line 34')
        maxg = max(maxg, err)
        gram += 1
print(json.dumps(dict(schur_defect_checks=checks, nonnormal_control=bad, schur_maxerror=maxerr, summation_by_parts=clockchecks, max_difference_error=maxdiff, adjoint_gram_checks=gram, max_gram_error=maxg)))
