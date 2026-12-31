import numpy as np
import math
from scipy.linalg import expm
if not __debug__:
    raise RuntimeError('original finite predicate failed at line 4')
rng = np.random.default_rng(20261231)

def norm(a):
    return np.linalg.norm(a, 2)

def hermitian(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2
maxratio = 0
count = 0
for n in (3, 5, 8, 13):
    for _ in range(120):
        angles = np.r_[rng.uniform(-0.0009, 0.0009, n // 2), rng.uniform(0.02, 0.6, n - n // 2)]
        V = np.diag(np.exp(1j * angles))
        G = np.diag((abs(angles) < 0.0015).astype(float))
        P = np.diag((abs(angles) < 0.001).astype(float))
        shift = 10 ** rng.uniform(-7, -3.3)
        A = hermitian(n)
        A /= max(norm(A), 1)
        S = expm(1j * shift * A)
        U = S @ V @ S.conj().T
        w, Z = np.linalg.eig(U)
        Q = Z[:, abs(w - 1) >= 0.005]
        Q = Q @ np.linalg.pinv(Q) if Q.size else np.zeros((n, n), complex)
        eps = norm(U - V)
        gap = 0.005 - 0.002 - eps
        if not gap > 0:
            raise RuntimeError('original finite predicate failed at line 19')
        X = Q @ G
        lhs = gap * norm(X)
        rhs = norm(U @ G - G @ U)
        if not lhs <= rhs + 1e-12:
            raise RuntimeError('original finite predicate failed at line 21')
        if not norm(Q @ P) <= norm(X) + 1e-12:
            raise RuntimeError('original finite predicate failed at line 22')
        if rhs > 1e-13:
            maxratio = max(maxratio, lhs / rhs)
        count += 1
print('spectral separation', count, 'max ratio', maxratio)

def fun(U, func):
    w, Z = np.linalg.eig(U)
    return Z @ np.diag(func(w)) @ np.linalg.inv(Z)

def log_small(w):
    th = np.angle(w) / (2 * np.pi)
    return np.clip(th, -0.01, 0.01)

def bad(U):
    return fun(U, lambda w: (abs(w - 1) >= 0.005).astype(float))
maxratio = 0
count = 0
pairs = [(3, -2), (-4, 3), (3, 2), (4, 3)]
for n in (3, 5, 8):
    for _ in range(80):
        theta = np.r_[rng.uniform(-0.0005, 0.0005, n - 1), rng.uniform(0.03, 0.5, 1)]
        phi = np.r_[rng.uniform(-0.0005, 0.0005, n - 1), rng.uniform(-0.5, -0.03, 1)]
        U = np.diag(np.exp(1j * theta))
        V0 = np.diag(np.exp(1j * phi))
        A = hermitian(n)
        A /= max(norm(A), 1)
        angle = 10 ** rng.uniform(-8, -3)
        S = expm(1j * angle * A)
        V = S @ V0 @ S.conj().T
        x = rng.normal(size=n) + 1j * rng.normal(size=n)
        x[-1] *= rng.uniform(0, 0.01)
        x /= norm(x)
        for a, c in pairs:
            Op = np.linalg.matrix_power(U, a) @ np.linalg.matrix_power(V, c)
            E = hermitian(n)
            E /= max(norm(E), 1)
            Up = expm(1j * angle * E) @ Op
            eta = max(norm(U @ V - V @ U), norm(Up - Op))
            tails = sum((norm(bad(z) @ x) for z in (U, V, Up)))
            lhs = norm((fun(Up, log_small) - a * fun(U, log_small) - c * fun(V, log_small)) @ x)
            if not lhs <= 20 * (eta + tails) + 1e-12:
                raise RuntimeError('original finite predicate failed at line 46')
            maxratio = max(maxratio, lhs / max(eta + tails, 1e-20))
            count += 1
print('log recurrence fixtures', count, 'max ratio', maxratio)
L = np.array([[3.0, -4.0], [-2.0, 3.0]])
lam = 3 + 2 * math.sqrt(2)
I = np.eye(2)
Ps = (lam * I - L) / (lam - 1 / lam)
Pu = I - Ps
for J in (1, 2, 4, 8, 12):
    for _ in range(100):
        seq = rng.normal(size=(2 * J + 1, 2, 4))
        e = seq[1:] - np.einsum('ab,tbc->tac', L, seq[:-1])
        center = lam ** (-J) * (Ps @ seq[0] + Pu @ seq[-1])
        for j in range(-J, 0):
            center += lam ** (j + 1) * Ps @ e[j + J]
        for j in range(0, J):
            center -= lam ** (-j - 1) * Pu @ e[j + J]
        if not np.max(abs(center - seq[J])) < 1e-12:
            raise RuntimeError('original finite predicate failed at line 57')
print('two-sided Green fixtures PASS')
V = np.diag([1, np.exp(0.1j)])
r = 0.001
S = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]])
U = S @ V @ S.T
P = np.diag([1.0, 0.0])
Q = S[:, 1:2] @ S[:, 1:2].T
if not (norm(Q @ P) > 0 and norm(U @ V - V @ U) > 0):
    raise RuntimeError('original finite predicate failed at line 61')
print('noncommuting leakage adverse PASS')
