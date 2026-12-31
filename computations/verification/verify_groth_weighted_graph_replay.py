if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as it, math
from fractions import Fraction as F
import numpy as np
import sympy as sp

def trees(k):
    if k == 1:
        return [[]]
    if k == 2:
        return [[(0, 1)]]
    out = []
    for seq in it.product(range(k), repeat=k - 2):
        deg = [1] * k
        for x in seq:
            deg[x] += 1
        edges = []
        for x in seq:
            leaf = next((i for i, d in enumerate(deg) if d == 1))
            edges.append((leaf, x))
            deg[leaf] -= 1
            deg[x] -= 1
        edges.append(tuple((i for i, d in enumerate(deg) if d == 1)))
        out.append(edges)
    return out
trcases = 0
for N in [3, 5]:
    coords = np.array(list(it.product(range(N), repeat=2))) / N
    D = len(coords)
    B = np.array([[3, -4], [-2, 3]])
    nxt = coords @ B.T % 1
    d = coords[:, None, :] - nxt[None, :, :]
    d = (d + 0.5) % 1 - 0.5
    E = np.exp(-N * np.sum(d * d, axis=2))
    for γ in [0.5, 1.0]:
        V = E ** γ + (E ** γ).T
        R = V.sum(axis=1).max()
        for k in range(1, 5):
            ts = trees(k)
            tot = 0.0
            for inds in it.combinations(range(D), k):
                tot += sum((math.prod((V[inds[i], inds[j]] for i, j in tr)) for tr in ts))
            ref = D * R ** (k - 1) * len(ts) / math.factorial(k)
            if not tot <= ref * (1 + 1e-10):
                raise RuntimeError((N, γ, k, tot, ref))
            trcases += 1
coefcases = 0
graphcases = 0
A = F(3, 5)
C = F(7, 10)
Ts = C / A
flat = F(1, 7)
for k in [1, 2, 3]:
    pairs = list(it.product(range(k), repeat=2))
    E = [[F(1 + i + j, 2 * k + 1) for j in range(k)] for i in range(k)]
    ts = trees(k)
    for m in range(1, 6):
        total = F(0)
        for inds in it.combinations_with_replacement(range(k * k), m):
            M = [[0] * k for _ in range(k)]
            for idx in inds:
                i, j = pairs[idx]
                M[i][j] += 1
            n = list(map(sum, M))
            cols = [sum((row[j] for row in M)) for j in range(k)]
            if n != cols:
                continue
            S = [i for i in range(k) if n[i]]
            P = sp.Matrix([[sp.Rational(M[i][j], n[i]) for j in S] for i in S])
            det = F((sp.eye(len(S)) - sp.Rational(Ts.numerator, Ts.denominator) * P).det())
            c = F(math.prod((math.factorial(x) for x in n)), math.prod((math.factorial(x) for row in M for x in row)))
            total += abs(A ** m * c * det * flat ** m)
            coefcases += 1
            if len(S) != k:
                continue
            adj = [[bool(M[i][j] or M[j][i]) for j in range(k)] for i in range(k)]
            seen = {0}
            for _ in range(k):
                seen |= {j for i in seen for j in range(k) if adj[i][j]}
            if len(seen) != k:
                continue
            G = sum((math.prod((E[i][j] + E[j][i] for i, j in tr)) for tr in ts))
            prod = math.prod((E[i][j] ** M[i][j] for i, j in pairs))
            if not prod <= G:
                raise RuntimeError('original finite predicate failed at line 57')
            graphcases += 1
        q = k * flat
        ref = (C - A) * C ** (m - 1) * q ** m
        if not total <= ref:
            raise RuntimeError((k, m, total, ref))
rng = np.random.default_rng(42)
rankcases = 0
for N in [3, 5]:
    D = N * N
    X = rng.normal(size=(D, N)) + 1j * rng.normal(size=(D, N))
    J = np.linalg.qr(X)[0]
    U = np.linalg.qr(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))[0]
    K = J @ U @ J.conj().T
    a = 0.3
    b = 1
    ra = np.exp(-(b + a) / N)
    rc = np.exp(-(b - a) / N)
    for inds in [list(range(D)), list(range(N + 2)), list(range(0, D, 2)), [0]]:
        Q = K[np.ix_(inds, inds)]
        if not np.linalg.matrix_rank(Q, tol=1e-10) <= N:
            raise RuntimeError('original finite predicate failed at line 70')
        for z in [1, np.exp(1j * 0.7), 0.4j]:
            val = abs(np.linalg.det(np.eye(len(Q)) - rc * z * Q) / np.linalg.det(np.eye(len(Q)) - ra * z * Q))
            if not val <= np.exp(a) + 1e-10:
                raise RuntimeError('original finite predicate failed at line 73')
            rankcases += 1
print('PASS', trcases, 'weighted support-tree sums,', coefcases, 'Eulerian coefficients,', graphcases, 'connected tree factors,', rankcases, 'rank completion controls')
