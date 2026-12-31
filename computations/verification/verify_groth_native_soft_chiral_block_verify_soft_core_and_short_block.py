if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, math
import numpy as np
from fractions import Fraction as Q
rng = np.random.default_rng(3112)
checks = {}
errs = {}

def ck(k, x, tol=3e-10):
    checks[k] = checks.get(k, 0) + 1
    errs[k] = max(errs.get(k, 0), float(abs(x)))
    if not abs(x) < tol:
        raise RuntimeError((k, x))

def le(k, x, tol=3e-10):
    checks[k] = checks.get(k, 0) + 1
    errs[k] = max(errs.get(k, 0), float(max(0, x)))
    if not x < tol:
        raise RuntimeError((k, x))

def unitary(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(a)
    return q * np.diag(r).conj() / abs(np.diag(r))

def herm(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2
op = lambda a: np.linalg.norm(a, 2)
f2 = lambda a: np.linalg.norm(a) ** 2
rr = {0: Q(1), 1: Q(1, 2), -1: Q(1, 2), 6: Q(-1, 4), -6: Q(-1, 4), 8: Q(-1, 4), -8: Q(-1, 4), 7: Q(-1, 2), -7: Q(-1, 2)}
g = lambda k: rr.get(k, Q(0))
co = {}
for k in range(-9, 10):
    co[k, 0] = (Q(int(abs(k) == 7), 2) + g(k) / 10 - Q(int(k == 0), 10), -(g(k - 1) - g(k + 1)) / 200)
    if k in rr:
        sign = -1 if k % 2 else 1
        co[k, 1] = (sign * rr[k] * Q(-3, 1000), sign * rr[k] * Q(-4, 1000))
        co[k, -1] = (sign * rr[k] * Q(-3, 1000), sign * rr[k] * Q(4, 1000))
coeff = sum(((abs(a) + abs(b)) * (abs(x) + abs(y)) for (a, b), (x, y) in co.items()))
if not coeff == Q(7491, 1000):
    raise RuntimeError('original finite predicate failed at line 22')
lam = 3 + 2 * np.sqrt(2)
Lp = np.array([[3.0, -4.0], [-2, 3.0]])
Ps = (lam * np.eye(2) - Lp) / (lam - 1 / lam)
Pu = np.eye(2) - Ps
ck('projection_norm', op(Ps) - 3 / (2 * np.sqrt(2)))
ck('projection_norm', op(Pu) - 3 / (2 * np.sqrt(2)))
if not 2 * np.pi * float(coeff) * max(op(Ps), op(Pu)) * (1 + lam) / (lam - 1) < 80:
    raise RuntimeError('original finite predicate failed at line 25')
for n in (3, 5, 8, 11):
    for _ in range(10):
        a = herm(n)
        b = herm(n)
        r = herm(n)
        scale = 1.2
        s = 0.3
        da, ua = np.linalg.eigh(a)
        db, ub = np.linalg.eigh(b)
        pa = ua[:, da >= s]
        pb = ub[:, db <= -s]
        if pa.shape[1] and pb.shape[1]:
            le('Sylvester_flux', op(pb.conj().T @ r @ pa) - op(b @ r - scale * r @ a) / ((1 + scale) * s))
        l = unitary(n) * 0.8
        h = 9
        aa = herm(n)
        e = aa @ l - scale * l @ aa
        lhs = aa @ np.linalg.matrix_power(l, h) - scale ** h * np.linalg.matrix_power(l, h) @ aa
        rhs = sum((scale ** j * np.linalg.matrix_power(l, j) @ e @ np.linalg.matrix_power(l, h - 1 - j) for j in range(h)))
        ck('geometric_telescope', op(lhs - rhs))
        le('geometric_bound', op(np.linalg.matrix_power(l, h) @ aa) - scale ** (-h) * op(aa) - op(e) / (scale - 1))
for d in (2, 3, 4, 5):
    p = d * (d + 1) // 2
    m = d * (d - 1) // 2
    for _ in range(5):
        t = rng.normal(size=(m, p)) + 1j * rng.normal(size=(m, p))
        w = rng.normal(size=(m, p)) + 1j * rng.normal(size=(m, p))
        a = np.block([[np.zeros((p, p)), t.conj().T], [t, np.zeros((m, m))]])
        b = np.block([[np.zeros((p, p)), w.conj().T], [w, np.zeros((m, m))]])
        _, _, vh = np.linalg.svd(t + 1j * w, full_matrices=True)
        v = vh[m:].conj().T
        v = np.vstack([v, np.zeros((m, d))])
        ck('chiral_kernel', op((a + 1j * b) @ v))
        ck('chiral_energy', f2(a @ v) + f2(b @ v) + np.trace(v.conj().T @ (1j * (a @ b - b @ a)) @ v).real, 1e-08)
        le('chiral_near_null', op(v.conj().T @ (a @ a + b @ b) @ v) - op(a @ b - b @ a))
for d in (2, 3, 4):
    s = np.eye(d * d).reshape(d, d, d * d).transpose(1, 0, 2).reshape(d * d, d * d)
    for _ in range(5):
        u = unitary(d)
        q = np.kron(u, u)
        p = np.diag(np.ones(d * d))
        k = q * 0.95
        b = herm(d * d)
        b = (b + s @ b @ s) / 2
        evals, v = np.linalg.eigh(b)
        r = v * (0.8 + 0.2 * np.sin(evals)) @ v.conj().T
        c = np.eye(d * d) - r
        l = r @ k @ r
        a, b0, ell = (7, 9, 5)
        h = a + b0 + ell
        kp = [np.linalg.matrix_power(k, j) for j in range(h + 1)]
        lp = [np.linalg.matrix_power(l, j) for j in range(ell + 1)]
        D = sum((np.trace(kp[b0 + j].conj().T @ c @ kp[b0 + j]).real + np.trace(kp[a + j] @ c @ kp[a + j].conj().T).real for j in range(ell + 2)))
        total = np.trace(s @ kp[h]) - np.trace(s @ kp[a] @ lp[ell] @ kp[b0])
        rhs = 0j
        for j in range(ell):
            t = np.trace(s @ kp[a] @ lp[j] @ (c @ k + r @ k @ c) @ kp[b0 + ell - 1 - j])
            rhs += t
            le('short_block_term_bound', abs(t) - (3 + 4 * np.sqrt(j)) * D)
        ck('short_block_trace_telescope', abs(total - rhs))
        le('short_block_total_bound', abs(total) - sum((3 + 4 * np.sqrt(j) for j in range(ell))) * D)
print(json.dumps({'exact_symbol_sum': str(coeff), 'checks': checks, 'max_error_or_positive_violation': errs, 'scope': 'exact rational symbol and synthetic finite algebra, flux and chiral index checks only; physical core proof depends on exact native holonomy and trajectory theorems'}, indent=2))
