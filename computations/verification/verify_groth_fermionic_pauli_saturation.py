if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools
import numpy as np
rng = np.random.default_rng(312016)

def unitary(d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return np.linalg.qr(a)[0]

def basis(d, n):
    return list(itertools.combinations(range(d), n))

def compound(a, n):
    bs = basis(len(a), n)
    return np.array([[np.linalg.det(a[np.ix_(i, j)]) for j in bs] for i in bs])

def gamma(rho, d, n):
    if not n:
        return np.zeros((d, d))
    bs = basis(d, n)
    lo = {s: k for k, s in enumerate(basis(d, n - 1))}
    c = np.zeros((d, len(lo), len(bs)), complex)
    for k, s in enumerate(bs):
        for j, i in enumerate(s):
            c[i, lo[s[:j] + s[j + 1:]], k] = (-1) ** j
    return np.array([[np.trace(rho @ c[j].conj().T @ c[i]) for j in range(d)] for i in range(d)])

def real(x):
    if not abs(x.imag) < 1e-08:
        raise RuntimeError(x)
    return x.real

def lap(rho, K, n):
    return real(np.trace(rho @ compound(np.eye(len(K)) - K, n)))
count = 0
min_external = 1.0
min_hole = 1.0
min_full = 1.0
min_derivative = 1.0
tested_nondiag = 0
for d in range(2, 8):
    for n in range(d + 1):
        for rank in range(d + 1):
            for rep in range(3):
                z = unitary(d)
                P = z[:, :rank] @ z[:, :rank].conj().T
                Q = np.eye(d) - P
                v = unitary(d)
                T = v * rng.uniform(0, 1, size=d) @ v.conj().T
                D = len(basis(d, n))
                A = rng.normal(size=(D, min(D, rep + 1))) + 1j * rng.normal(size=(D, min(D, rep + 1)))
                rho = A @ A.conj().T
                rho /= np.trace(rho)
                g = gamma(rho, d, n)
                if not abs(np.trace(g) - n) < 1e-10:
                    raise RuntimeError('original finite predicate failed at line 41')
                if not (np.min(np.linalg.eigvalsh(g)) > -1e-10 and np.max(np.linalg.eigvalsh(g)) < 1 + 1e-10):
                    raise RuntimeError('original finite predicate failed at line 42')
                a = max(0.0, real(np.trace(g @ Q @ T @ Q)))
                b = max(0.0, real(np.trace((P - P @ g @ P) @ T)))
                f0 = lap(rho, P @ T @ P, n)
                f1 = lap(rho, T, n)
                fp = real(np.linalg.det(np.eye(rank) - z[:, :rank].conj().T @ T @ z[:, :rank]))
                if not f0 + 1e-10 >= fp:
                    raise RuntimeError('original finite predicate failed at line 45')
                min_hole = min(min_hole, b - (f0 - fp))
                min_external = min(min_external, 2 * np.sqrt(a) - abs(f1 - f0))
                min_full = min(min_full, 2 * np.sqrt(a) + b - abs(f1 - fp))
                if not min(min_external, min_hole, min_full) > -1e-09:
                    raise RuntimeError('original finite predicate failed at line 47')
                if np.linalg.norm(P @ T - T @ P) > 1e-06 and np.linalg.norm(P @ g - g @ P) > 1e-06:
                    tested_nondiag += 1
                if n > 0:
                    t = 0.37
                    h = 1e-05

                    def f(t):
                        B = P + t * Q
                        return lap(rho, B @ T @ B, n)
                    deriv = (f(t + h) - f(t - h)) / (2 * h)
                    min_derivative = min(min_derivative, 2 * np.sqrt(a) - abs(deriv))
                    if not min_derivative > -1e-08:
                        raise RuntimeError('original finite predicate failed at line 54')
                count += 1
for eps in [0.01, 0.0001, 1e-06, 1e-08, 1e-10]:
    psi = np.array([np.sqrt(1 - eps), np.sqrt(eps)])
    rho = np.outer(psi, psi)
    P = np.diag([1.0, 0.0])
    Q = np.eye(2) - P
    T = np.ones((2, 2)) / 2
    f = lap(rho, T, 1)
    target = 0.5
    a = eps / 2
    b = eps / 2
    if not abs(abs(f - target) - np.sqrt(eps * (1 - eps))) < 1e-12:
        raise RuntimeError('original finite predicate failed at line 62')
    if not (abs(f - target) > a + b and abs(f - target) <= 2 * np.sqrt(a) + b):
        raise RuntimeError('original finite predicate failed at line 63')
    print('adverse eps', eps, 'ratio to linear', abs(f - target) / (a + b))
print('PASS', count, 'arbitrary states, noncommuting', tested_nondiag)
print('min margins external/hole/full/derivative', min_external, min_hole, min_full, min_derivative)
import itertools
import numpy as np
rng_tv = np.random.default_rng(202612312)

def probabilities(void, m):
    out = {}
    whole = (1 << m) - 1
    for a in range(whole + 1):
        z = whole ^ a
        s = a
        total = 0.0
        while True:
            total += (-1) ** s.bit_count() * void[z | s]
            if not s:
                break
            s = s - 1 & a
        out[a] = total
    if not abs(sum(out.values()) - 1) < 1e-08:
        raise RuntimeError('original finite predicate failed at line 84')
    if not min(out.values()) > -1e-08:
        raise RuntimeError('original finite predicate failed at line 85')
    return out

def tv(a, b):
    return 0.5 * sum((abs(a[x] - b[x]) for x in a))
count = 0
m_ext = 1.0
m_int = 1.0
m_adj = 1.0
for d in range(2, 7):
    for n in range(1, min(d, 3) + 1):
        for rank in range(1, d + 1):
            for rep in range(2):
                u = unitary(d)
                P = u[:, :rank] @ u[:, :rank].conj().T
                Q = np.eye(d) - P
                size = len(basis(d, n))
                z = rng_tv.normal(size=(size, min(size, rep + 1))) + 1j * rng_tv.normal(size=(size, min(size, rep + 1)))
                rho = z @ z.conj().T
                rho /= np.trace(rho)
                g = gamma(rho, d, n)
                loc = list(rng_tv.choice(d, size=min(d, 3), replace=False))
                m = len(loc)
                T = np.diag([float(j in loc) for j in range(d)])
                a = max(0.0, real(np.trace(g @ Q @ T @ Q)))
                c0 = max(0.0, real(np.trace(g @ P @ T @ P)))
                h = P - P @ g @ P
                b = max(0.0, real(np.trace(h @ T)))
                beta = max(np.diag(P).real[loc])
                void1 = {}
                void0 = {}
                voidp = {}
                for mask in range(1 << m):
                    S = [loc[j] for j in range(m) if mask >> j & 1]
                    Ts = np.diag([float(j in S) for j in range(d)])
                    void1[mask] = lap(rho, Ts, n)
                    void0[mask] = lap(rho, P @ Ts @ P, n)
                    voidp[mask] = real(np.linalg.det(np.eye(rank) - u[:, :rank].conj().T @ Ts @ u[:, :rank]))
                l1, l0, lp = (probabilities(x, m) for x in [void1, void0, voidp])
                m_ext = min(m_ext, 2 * np.sqrt(a * c0) + a - tv(l1, l0))
                m_int = min(m_int, b * (1 + 2 * beta * m) * np.exp(2 * beta * m) - tv(l0, lp))
                if not min(m_ext, m_int) > -1e-08:
                    raise RuntimeError('original finite predicate failed at line 112')
                for mask in range(1, 1 << m):
                    inds = [loc[j] for j in range(m) if mask >> j & 1]
                    k = len(inds)
                    deficit = sum((lp[x] - l0[x] for x in lp if x & mask == mask))
                    bound = k * beta ** (k - 1) * sum((h[i, i].real for i in inds))
                    m_adj = min(m_adj, deficit, bound - deficit)
                    if not (deficit > -1e-08 and deficit < bound + 1e-08):
                        raise RuntimeError((deficit, bound))
                count += 1
print('TV PASS cases', count, 'min ext/int/adj', m_ext, m_int, m_adj)
kin = 0
frac = 0
for N in range(1, 120, 2):
    M = (N - 1) // 2
    energies_inside = sorted([k * k for k in range(-M, M + 1)], reverse=True)
    energies_outside = sorted([k * k for k in range(-M - N, M + N + 1) if abs(k) > M])
    cost = 0
    for r in range(1, N + 1):
        cost += energies_outside[r - 1] - energies_inside[r - 1]
        if not 2 * cost == N * (r * r + r % 2):
            raise RuntimeError('original finite predicate failed at line 132')
        kin += 1
        for j in range(1, 10):
            c0 = cost - (energies_outside[r - 1] - energies_inside[r - 1])
            dc = cost - c0
            num = 10 * c0 + j * dc
            rr = 10 * (r - 1) + j
            if not 20 * num >= N * rr * rr:
                raise RuntimeError('original finite predicate failed at line 138')
            frac += 1
print('kinetic exact PASS integer', kin, 'fractional', frac)
from fractions import Fraction as F
from itertools import combinations, permutations
from collections import defaultdict
import random
rng = random.Random(2621)
count = 0
for N in [1, 3, 5, 7]:
    M = (N - 1) // 2
    sea = set(range(-M, M + 1))
    e0 = sum((k * k for k in sea))
    minima = {}
    for occ in combinations(range(-N, N + 1), N):
        r = len(set(occ) - sea)
        cost = sum((k * k for k in occ)) - e0
        minima[r] = min(cost, minima.get(r, cost))
        count += 1
    if not len(minima) == N + 1:
        raise RuntimeError('original finite predicate failed at line 153')
    for r, cost in minima.items():
        if not 2 * cost == N * (r * r + r % 2):
            raise RuntimeError('original finite predicate failed at line 154')
mix = 0
for N in [3, 5, 7, 9, 21, 101, 1001]:
    for rep in range(500):
        j = rng.randrange(N)
        a = F(rng.randrange(1001), 1000)
        r = j + a
        c = (1 - a) * F(N * (j * j + j % 2), 2) + a * F(N * ((j + 1) ** 2 + (j + 1) % 2), 2)
        if not 2 * c >= N * r * r:
            raise RuntimeError('original finite predicate failed at line 160')
        mix += 1
cot_cases = 0
invalid_sign_rejected = 0
for N in range(3, 14):
    for rep in range(100):
        ts = [F(x, rng.randint(1, 20)) for x in rng.sample(range(-1000, 1001), N)]
        if len(set(ts)) < N:
            continue
        C = [[F(0) if i == j else (1 + ts[i] * ts[j]) / (ts[i] - ts[j]) for j in range(N)] for i in range(N)]
        L = sum((sum(row) ** 2 for row in C))
        I = sum((F(1) + C[i][j] ** 2 for i in range(N) for j in range(N) if i != j))
        constant = F(N * (N * N - 1), 3)
        if not L == I - constant:
            raise RuntimeError('original finite predicate failed at line 168')
        if L != I + constant:
            invalid_sign_rejected += 1
        cot_cases += 1
fisher = 0
for N in [3, 5, 7]:
    M = (N - 1) // 2
    e0 = sum((k * k for k in range(-M, M + 1)))
    B = {}
    for perm in permutations(range(-M, M + 1)):
        parity = sum((perm[i] > perm[j] for i in range(N) for j in range(i + 1, N))) % 2
        B[perm] = (-1) ** parity
    for freq in [1, 2, N, N + 2]:
        for t in (F(1, 4 * N), F(1, 7 * N), F(-1, 5 * N)):
            A = defaultdict(F, B)
            grads = [defaultdict(F) for _ in range(N)]
            for v, b in B.items():
                for j in range(N):
                    for s in [-1, 1]:
                        w = list(v)
                        w[j] += s * freq
                        w = tuple(w)
                        coef = F(b) * t / 2
                        A[w] += coef
                        grads[j][w] += s * freq * coef
            nn = sum((c * c for c in A.values()))
            ee = sum((c * c * sum((k * k for k in v)) for v, c in A.items()))
            defect = sum((c * c for G in grads for c in G.values()))
            if not ee - e0 * nn == defect:
                raise RuntimeError('original finite predicate failed at line 185')
            fisher += 1
print({'integer_Slater_enumeration': count, 'fractional_optimal_envelopes': mix, 'exact_cotangent_identity': cot_cases, 'wrong_sign_rejected': invalid_sign_rejected, 'exact_Fourier_Fisher_identity': fisher})
