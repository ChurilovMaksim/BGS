if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np, json
rng = np.random.default_rng(3112)

def unitary(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(a)
    return q * np.diag(r).conj() / abs(np.diag(r))

def F2(a):
    return float(np.linalg.norm(a) ** 2)
err = {}
checks = {}

def ck(k, x, tol=2e-10):
    checks[k] = checks.get(k, 0) + 1
    err[k] = max(err.get(k, 0), float(abs(x)))
    if not abs(x) < tol:
        raise RuntimeError((k, x))

def le(k, x, tol=2e-10):
    checks[k] = checks.get(k, 0) + 1
    err[k] = max(err.get(k, 0), float(max(0, x)))
    if not x < tol:
        raise RuntimeError((k, x))
for d in (2, 3, 4, 5):
    s = np.eye(d * d).reshape(d, d, d * d).transpose(1, 0, 2).reshape(d * d, d * d)
    for r in range(4):
        q = unitary(d)
        u = np.kron(q, q)
        mask = rng.integers(0, 2, size=(d, d))
        mask = np.triu(mask) + np.triu(mask, 1).T
        np.fill_diagonal(mask, 1)
        p = np.diag(mask.flatten())
        k = p @ u @ p
        es = []
        for _ in range(3):
            x, y = (unitary(d), unitary(d))
            es.extend((np.kron(x, y), np.kron(y, x)))
        a = sum(es) / len(es)
        b = (np.eye(d * d) + (a + a.conj().T) / 2) / 2
        c = np.eye(d * d) - b
        ck('swap_commutation', np.linalg.norm(s @ k - k @ s))
        ck('mean_swap_commutation', np.linalg.norm(s @ a - a @ s))
        le('positive_lazy', -np.min(np.linalg.eigvalsh(b)))
        le('lazy_contraction', np.max(np.linalg.eigvalsh(b)) - 1)
        for reverse in (False, True):
            kk = k.conj().T if reverse else k
            uu = u.conj().T if reverse else u
            x = p @ rng.normal(size=(d * d, 3))
            base = F2(x)
            loss = 0.0
            for _ in range(7):
                g = (np.eye(d * d) - p) @ uu @ x
                y = kk @ x
                loss += F2(g)
                ck('orthogonal_loss', F2(x) - F2(y) - F2(g))
                x = y
            ck('telescoped_loss', base - F2(x) - loss)
        x = p @ rng.normal(size=(d * d, 2))
        ck('quadratic_defect', np.trace(x.conj().T @ c @ x).real - sum((F2((e - np.eye(d * d)) @ x) for e in es)) / (4 * len(es)))
        h = 8
        powers = [np.linalg.matrix_power(k, i) for i in range(h + 1)]
        for t in (2, 3, 4, 5, 6):
            x, y = (powers[h - t], powers[t])
            for m in (1, 2, 5, 12):
                cm = np.eye(d * d) - np.linalg.matrix_power(b, m)
                le('power_order', np.max(np.linalg.eigvalsh(cm - m * c)))
                lhs = abs(np.trace(s @ powers[h]) - np.trace(s @ np.linalg.matrix_power(b, m) @ powers[h]))
                le('signed_insert_CS', lhs - np.sqrt(max(0, np.trace(x @ cm @ x.conj().T).real) * max(0, np.trace(y.conj().T @ cm @ y).real)))
                le('signed_insert_m_bound', lhs - m * np.sqrt(max(0, np.trace(x @ c @ x.conj().T).real) * max(0, np.trace(y.conj().T @ c @ y).real)))
        hs = F2(powers[h])
        rhs = 2 * F2(a) + 2 * np.mean([F2((np.eye(d * d) - a) @ powers[t]) for t in (2, 3, 4, 5, 6)])
        le('monotone_iteration_step', hs - rhs)
print(json.dumps({'checks': checks, 'max_error_or_positive_violation': err, 'scope': 'finite algebra checks only: synthetic unitary conforming symmetric aperture; native trajectory and scalar moments are imported exact analytic theorems'}, indent=2))
