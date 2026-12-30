if not __debug__:
    raise RuntimeError('normal verification required; optimized Python rejected')
from pathlib import Path
from fractions import Fraction as R
import itertools, math, hashlib, json
import numpy as np
from scipy.linalg import schur, expm
from scipy.integrate import quad
src = (Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_shrinking_full_cauchy_core_via_uniform_same_field_echo.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == '00e9f275d4893799c11c7e9eac2667f56341e33f1f17a3da9f84d0deec194bcc':
    raise RuntimeError('original finite predicate failed at line 9')
rng = np.random.default_rng(855154)
c = {}
stats = []

def C(s, v):
    if not v:
        raise AssertionError(s)
    c[s] = 1 + c.get(s, 0)

def W(n, a, b):
    j = np.arange(n)
    return np.diag(np.exp(2j * np.pi * b * (j + a / 2) / n)) @ np.roll(np.eye(n), -int(a), axis=0)
adj = lambda x: x.conj().T
for m in range(1, 8):
    v = list(range(m)) + list(range(m))[::-1]
    for mask in range(1 << 2 * m):
        ss = [v[j] for j in range(len(v)) if mask >> j & 1]
        L = sum((abs(a - b) for a, b in zip(ss, ss[1:] + ss[:1])))
        C('exact_subword_total_elapsed_date_cost', L <= 2 * max(0, m - 1))
for p in range(0, 40, 2):
    u = p // 2
    C('exponential_Wick_Taylor_sum_exact', R(math.prod(range(1, p, 2)), math.factorial(p)) == R(1, 2 ** u * math.factorial(u)))
for n in (5, 9, 13):
    j = np.arange(n)
    d = np.diag(np.exp(2j * np.pi * j * j / n))
    f = np.exp(2j * np.pi * np.outer(j, j) / n) / np.sqrt(n)
    l = f @ d @ adj(f)
    U = f @ f @ l @ d @ l
    labs = np.array(list(itertools.product(range(n), repeat=2)))
    Wv = np.array([W(n, *x) for x in labs])
    g = sum((np.exp(-np.pi * (j + k * n) ** 2 / n) for k in range(-4, 5)))
    g /= np.linalg.norm(g)
    G = np.array([w @ g for w in Wv]).T
    A = np.array([labs[np.argmax(abs(np.einsum('dab,ab->d', np.conj(Wv), U @ W(n, *x) @ adj(U))))] for x in ((1, 0), (0, 1))]).T
    K = {}
    D = {}
    for a in range(-3, 4):
        Ua = np.linalg.matrix_power(U, a)
        K[a] = abs(adj(G) @ Ua @ G)
        if a >= 0:
            M = np.linalg.matrix_power(A, a)
        else:
            M = np.linalg.matrix_power(np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]]), -a)
        off = (labs[:, None, :] - (labs @ M.T)[None, :, :] + n // 2) % n - n // 2
        D[a] = np.linalg.norm(off, axis=2) / n
        C('actual_discrete_coherent_tightness_all_dates', max(abs(np.sum(K[a] ** 2, axis=0) / n - 1)) < 2e-12 and max(abs(np.sum(K[a] ** 2, axis=1) / n - 1)) < 2e-12)
        C('exact_true_bare_coherent_opposites', np.max(K[a]) <= 1 + 3e-13)
    for lags in ((1, -1), (2, -1, -1), (-1, 2, 0, -1), (1, 1, -1, 0, -1)):
        Ks = [K[a] for a in lags]

        def cyclic(mats):
            P = np.eye(n * n)
            for Z0 in mats:
                P = Z0 @ P / n
            return np.trace(P) / n
        orig = cyclic(Ks)
        C('cyclic_normalized_true_word_no_power_of_N_per_edge', orig >= 0 and orig <= min((np.prod([np.max(Z0.sum(axis=0)) / n for i, Z0 in enumerate(Ks) if i != k]) for k in range(len(lags)))) + 2e-12)
        for i, mat in enumerate(Ks):
            delta = n ** (-0.375)
            bad = mat * (D[lags[i]] > delta)
            badks = Ks.copy()
            badks[i] = bad
            tail = cyclic(badks)
            bound = min((np.prod([np.max(z.sum(axis=0)) / n for u, z in enumerate(badks) if u != k]) for k in range(len(lags)) if k != i))
            C('specified_bad_edge_charged_with_other_edge_dropped', 0 <= tail <= bound + 2e-12)
            C('bad_plus_good_true_word_exact', abs(tail + cyclic(badks[:i] + [mat - bad] + badks[i + 1:]) - orig) < 5e-12)
        z = np.arange(n * n)
        d0 = sum(lags[:2]) if len(lags) > 2 else lags[0]
        select = 2 if len(lags) > 2 else 1
        if d0:
            R0 = np.eye(n * n)
            for i in range(select):
                R0 = (D[lags[i]] <= 0.11).astype(float) @ R0
            allowable = (R0 > 0) & (D[0] <= 0.11)
            dist_root = np.diag(D[d0])
            constants = np.linalg.norm(A.astype(float), 2) + 1
            C('actual_closed_near_root_positive_support', np.all(~np.any(allowable, axis=0) | (dist_root <= 0.11 * (select + 1) * constants ** sum(map(abs, lags[:select])) + 1e-14)))
    H = sum(((rng.normal() + 1j * rng.normal()) * W(n, *x) for x in ((1, 0), (0, 2), (1, 1), (-2, 1))))
    H = (H + adj(H)) * 0.15
    for h, t in ((0.19, 0.25), (-0.07, 0.0), (0.027, -0.171)):
        B = expm(1j * t * H) @ U
        V = expm(1j * h * H) @ B
        bs, bv = schur(B, output='complex')
        vs, vv = schur(V, output='complex')
        z = np.diag(vs)[:, None] * np.conj(np.diag(bs))[None, :]
        theta = np.angle(z)
        mass = abs(adj(vv) @ bv) ** 2 / n
        chord = sum(abs(1 - z.ravel()) ** 2 * mass.ravel())
        C('full_marked_HS_mass_identity', abs(chord - np.linalg.norm(V - B) ** 2 / n) < 2e-12)
        for s in (-0.97, 0.13, 0.61, 2.52):
            p = int(np.floor(s / h ** 2))
            delta0 = abs(np.sum(mass * (np.exp(1j * s * theta / h ** 2) - np.exp(1j * p * theta))))
            C('real_clock_principal_rounding_true_eigenbases', delta0 <= np.pi / 2 * abs(h) * np.linalg.norm(H) / np.sqrt(n) + 1e-11)
for n in (5, 9, 21, 41, 57, 79, 123):
    labs = np.array(list(itertools.product(range(n), repeat=2)))
    A = np.array([[3, 2], [4, 3]])
    delta = 0.061
    for a in (1, 2, 3):
        M = np.linalg.matrix_power(A, a) - np.eye(2, dtype=int)
        r0 = (labs @ M.T + n // 2) % n - n // 2
        frac = np.mean(np.linalg.norm(r0, axis=1) <= n * delta)
        D0 = delta + np.linalg.norm(M, 2) * np.sqrt(2) / n
        C('finite_lattice_near_periodic_cover_including_aliases', frac <= min(1, np.pi * D0 ** 2) + 1e-12)
for h in (0.28, 0.18, 0.12, 0.08):
    q = h * h
    a = 0.25
    r = np.exp(-a * q)
    for y in (0.031, 0.2, 1.3, 3.8):
        k = int(np.floor(y / q))
        C('Cauchy_characteristic_moving_integer_clock', abs(r ** k - np.exp(-a * y)) <= a * q + 2e-12)
        pdf = lambda x: a / (np.pi * (a * a + x * x))
        z = a * q
        x = q * y
        per = q * np.sinh(z) / (2 * np.pi * (2 * np.sinh(z / 2) ** 2 + 2 * np.sin(x / 2) ** 2))
        C('moving_Cauchy_density_below_fixed_angle', abs(per - pdf(y)) < q * q * 0.1 + 2e-13)
    p0 = 2 / np.pi * np.arctan(np.tan(q / 2) / np.tanh(a * q / 2))
    C('entire_positive_core_interval', abs(p0 - 2 / np.pi * np.arctan(1 / a)) < q * q * 0.1)
print(json.dumps(dict(status='PASS', source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), checks=c, total=sum(c.values())), indent=2, sort_keys=True))
