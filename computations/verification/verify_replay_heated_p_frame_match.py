if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import functools, random, math
rng = random.Random(30122026)

@functools.lru_cache(None)
def parts(n, m=None):
    if n == 0:
        return [()]
    if m is None:
        m = n
    return [(k,) + p for k in range(min(n, m), 1 - 1, -1) for p in parts(n - k, k)]

def det(A):
    A = [list(r) for r in A]
    n = len(A)
    ans = F(1)
    for i in range(n):
        piv = next((j for j in range(i, n) if A[j][i]), None)
        if piv is None:
            return F(0)
        if piv != i:
            A[i], A[piv] = (A[piv], A[i])
            ans = -ans
        v = A[i][i]
        ans *= v
        for j in range(i + 1, n):
            q = A[j][i] / v
            for k in range(i + 1, n):
                A[j][k] -= q * A[i][k]
    return ans

def hcoef(A, C, D):
    den = [F(1)]
    num = [F(1)]
    for a in A:
        den = [(den[i] if i < len(den) else F(0)) - (a * den[i - 1] if i else F(0)) for i in range(len(den) + 1)]
    for c in C:
        num = [(num[i] if i < len(num) else F(0)) - (c * num[i - 1] if i else F(0)) for i in range(len(num) + 1)]
    h = []
    for n in range(D + 1):
        h.append((num[n] if n < len(num) else F(0)) - sum((den[j] * h[n - j] for j in range(1, min(n, len(den) - 1) + 1))))
    return h

def schur(l, h):
    n = len(l)
    return det([[h[l[i] - i + j] if l[i] - i + j >= 0 else F(0) for j in range(n)] for i in range(n)])

def frob(l):
    d = sum((k >= i + 1 for i, k in enumerate(l)))
    return [(l[i] - i - 1, sum((k >= i + 1 for k in l)) - i - 1) for i in range(d)]

def rimhook(l, m):
    if len(m) > len(l) or any((m[i] > l[i] for i in range(len(m)))):
        return None
    cells = {(i, j) for i, r in enumerate(l) for j in range(m[i] if i < len(m) else 0, r)}
    if not cells:
        return None
    for i, j in cells:
        if {(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)} <= cells:
            return None
    seen = {next(iter(cells))}
    while_new = True
    while while_new:
        new = seen | {p for i, j in seen for p in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)) if p in cells}
        while_new = new != seen
        seen = new
    if seen != cells:
        return None
    return ((-1) ** (len({i for i, j in cells}) - 1), cells)

def cas(l, N):
    return sum((r * (r + N + 1 - 2 * (i + 1)) for i, r in enumerate(l)))
hooks = coherence = cas_checks = 0
for p in [1, 2, 3]:
    for trial in range(3):
        A = [F(rng.randrange(3, 10), 10) for _ in range(p)]
        C = [F(rng.randrange(11, 17), 10) if j % 2 == 0 else F(rng.randrange(2, 9), 10) for j in range(p)]
        h = hcoef(A, C, 20)
        for n in range(0, 10):
            for l in parts(n):
                fr = frob(l)
                gh = det([[schur((a + 1,) + (1,) * b, h) for _, b in fr] for a, _ in fr])
                s = schur(l, h)
                if not gh == s:
                    raise RuntimeError('original finite predicate failed at line 54')
                if len(fr) > p:
                    if not s == 0:
                        raise RuntimeError('original finite predicate failed at line 55')
                hooks += 1
        for n in range(0, 7):
            for mu in parts(n):
                for m in range(1, 4):
                    total = F(0)
                    for la in parts(n + m):
                        rh = rimhook(la, mu)
                        if rh is None:
                            continue
                        sign, cells = rh
                        total += sign * schur(la, h)
                        N = 15
                        if not cas(la, N) - cas(mu, N) == sum((N + 2 * (j + 1 - (i + 1)) for i, j in cells)):
                            raise RuntimeError('original finite predicate failed at line 65')
                        sea = sum(((N - j - 1 - (N - 1) / 2) ** 2 for j in range(N)))
                        energ = sum((((la[j] if j < len(la) else 0) + N - j - 1 - (N - 1) / 2) ** 2 for j in range(N)))
                        if not cas(la, N) == energ - sea:
                            raise RuntimeError('original finite predicate failed at line 67')
                        cas_checks += 1
                    if not total == (sum((a ** m for a in A)) - sum((c ** m for c in C))) * schur(mu, h):
                        raise RuntimeError('original finite predicate failed at line 68')
                    coherence += 1
print({'exterior_hook_Giambelli_checks': hooks, 'annihilator_coherence_checks': coherence, 'rim_hook_Casimir_checks': cas_checks})
import numpy as np
checks = 0
worst = 0
for N in [5, 7, 9]:
    for p in [1, 2]:
        D = 13
        lam = [l for n in range(D + 1) for l in parts(n) if len(l) <= N and len(frob(l)) <= p]
        ix = {l: i for i, l in enumerate(lam)}
        rates = np.array([cas(l, N) for l in lam], dtype=float)
        for m in [1, 2, 3, 4]:
            T = np.zeros((len(lam), len(lam)))
            for j, l in enumerate(lam):
                n = sum(l)
                if n < m:
                    continue
                for mu in parts(n - m):
                    if mu not in ix:
                        continue
                    rh = rimhook(l, mu)
                    if rh is not None:
                        T[ix[mu], j] = rh[0] / np.sqrt(m)
            norm = np.linalg.norm(abs(T), 2)
            for b in [0.3, 1.2, 4.0]:
                heat = np.exp(-b * rates / (2 * N * N))
                comm = T * (heat[None, :] - heat[:, None])
                mx = np.max(np.abs(heat[None, :] - heat[:, None])[T != 0], initial=0)
                c = np.linalg.norm(comm, 2)
                if not c <= norm * mx + 1e-10:
                    raise RuntimeError('original finite predicate failed at line 91')
                if not mx <= b * m * (3 * N + 2 * D) / (2 * N * N) + 1e-12:
                    raise RuntimeError('original finite predicate failed at line 92')
                worst = max(worst, norm)
                checks += 1
print({'heated_commutator_cases': checks, 'max_absolute_annihilator_norm': worst})
