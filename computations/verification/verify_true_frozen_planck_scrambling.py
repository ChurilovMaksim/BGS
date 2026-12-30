if not __debug__:
    raise RuntimeError('normal verification required; optimized Python rejected')
from pathlib import Path
import math, itertools, hashlib, json
import numpy as np
from scipy.linalg import expm, schur
from numpy.polynomial.hermite import hermgauss
src = (Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_true_frozen_planck_heisenberg_window_fourth_order_freeness.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == '06a448b2279b739ec5efa0dc3cce5c7e32042ee1557c4b86bb2396df5626df29':
    raise RuntimeError('original finite predicate failed at line 8')
rng = np.random.default_rng(625966)
test = {}
wrong = 0
cal = []
worst = 0.0
adj = lambda x: x.conj().T

def C(s, b):
    if not b:
        raise AssertionError(s)
    test[s] = 1 + test.get(s, 0)

def W(n, a, b):
    j = np.arange(n)
    return np.diag(np.exp(2j * np.pi * b * (j + a / 2) / n)) @ np.roll(np.eye(n), -int(a), axis=0)

def seed(n):
    j = np.arange(n)
    g = sum((np.exp(-np.pi * (j + z * n) ** 2 / n) for z in range(-4, 5)))
    return g / np.linalg.norm(g)

def cat(n):
    j = np.arange(n)
    D = np.diag(np.exp(2j * np.pi * j * j / n))
    F = np.exp(2j * np.pi * np.outer(j, j) / n) / np.sqrt(n)
    V = F @ D @ adj(F)
    return F @ F @ V @ D @ V

def glob(n):
    g = seed(n)
    i, j = np.indices((n, n))
    q = np.stack([abs(np.fft.fft(g * np.roll(g, -a))) ** 4 for a in range(n)])
    q[0, 0] = 0
    b = np.fft.fft2(q)[-j % n, i].real / n
    auto = np.fft.ifft2(abs(np.fft.fft2(q)) ** 2).real / n ** 2
    return (q, b, auto)
for n in (3, 5, 7, 9):
    cen = list(range(-(n // 2), n // 2 + 1))
    labs = list(itertools.product(cen, repeat=2))
    w = np.array([W(n, *k) for k in labs])
    U = cat(n)
    q, b, auto = glob(n)
    qp = np.array([q[a, b0] for a, b0 in labs])
    bp = np.array([b[a, b0] for a, b0 in labs])
    ak = np.array([auto[a, b0] for a, b0 in labs])
    D0 = seed(n)
    C('genuine_signed_theta_covariance', np.max(abs(qp + np.array([k == (0, 0) for k in labs]) - abs(np.einsum('i,aij,j->a', D0, w, D0)) ** 4)) < 3e-13)
    axes = []
    for i, k in enumerate(labs):
        if k > (0, 0):
            axes += [np.sqrt(qp[i] / (2 * n)) * (w[i] + adj(w[i])), 1j * np.sqrt(qp[i] / (2 * n)) * (w[i] - adj(w[i]))]
    B = np.array(axes)
    for lam in (0.0, 0.071):
        F = expm(1j * lam * n * (w[labs.index((1, 1))] + adj(w[labs.index((1, 1))]))) @ U
        spec, P = schur(F, output='complex')
        z = np.diag(spec)
        left = abs(adj(P)[None, :, :] @ w @ P[None, :, :]) ** 2 / n
        mass = np.einsum('a,aij->ij', ak, left)
        stat = np.conj(z)[:, None] * z[None, :]
        sm = (B @ B).sum(axis=0)
        m2 = np.trace(sm).real / n
        for m in (-13, -2, 0, 1, 3, 7, 19):
            V = np.linalg.matrix_power(F, m)
            Y = V @ B @ adj(V)
            tau = lambda A: np.trace(A) / n
            M = (B @ Y).sum(axis=0)
            MM = (Y @ B).sum(axis=0)
            adjacent = tau(M @ M)
            reverse = tau(MM @ MM)
            crossing = sum((np.trace(x @ Y @ (x @ Y), axis1=-2, axis2=-1).sum() for x in B)) / n
            t0 = V @ w @ adj(V)
            mat = np.einsum('aij,bij->ab', w.conj(), t0) / n
            direct = np.einsum('a,b,ab->', bp, qp, abs(mat) ** 2) / n
            C('full_three_pair_true_real_Wick_orientation', abs(adjacent - reverse.conjugate()) < 2e-12 and abs(crossing - direct) < 2e-12)
            Tw = np.einsum('a,aij->ij', qp, w @ V @ w.conj().transpose(0, 2, 1)) / n
            C('exact_frozen_Wick_M_before_temporal_average', np.linalg.norm(M - Tw @ adj(V)) < 1e-11)
            ff = tau(adj(Tw) @ Tw).real
            diag = np.einsum('aij,aij->a', w.conj(), adj(V) @ w @ V) / n
            C('positive_spectral_measure_F_reconstructed_and_gauge', abs(ff - np.dot(ak, diag)) < 2e-11 and abs(ff - np.sum(mass * stat ** m)) < 2e-11 and (abs(adjacent) <= ff + 1e-11))
            C('scalar_omission_changes_actual_contraction', abs(np.einsum('a,b,ab->', bp + 1 / n, qp, abs(mat) ** 2) / n - direct - m2 / n) < 1e-11)
            if m == 0:
                C('same_date_both_true_cross_contractions_survive', abs(adjacent - m2 ** 2) < 2e-11 and abs(reverse - m2 ** 2) < 2e-11 and (crossing.real > 0))
            if m and abs(adjacent - direct) > 0.001:
                wrong += 1
        H = np.einsum('a,aij->ij', rng.normal(size=len(B)), B)
        fH = H + H @ H * (0.3 + 0.2j)
        gH = H @ H @ H + 0.7j * np.eye(n)
        fH -= np.trace(fH) * np.eye(n) / n
        gH -= np.trace(gH) * np.eye(n) / n
        AA = adj(P) @ adj(fH) @ P
        BB = adj(P) @ gH @ P
        sig = AA.conj() * BB / n
        bound = (abs(AA) ** 2 + abs(BB) ** 2) / (2 * n)
        for s in (-18, -2, 0, 1, 5, 15):
            C('complex_two_block_cross_spectral_variation', abs(np.trace(fH @ np.linalg.matrix_power(F, s) @ gH @ np.linalg.matrix_power(F, -s)) / n - np.sum(sig * np.conj(stat) ** s)) < 5e-11 and np.all(abs(sig) <= bound + 1e-14))
        for T in (2, 7, 13):
            for j0 in (-57, 3, 144):
                s0 = j0 + (T + 1) // 2
                K = 2 * T + 2
                inds = np.arange(1 - K, K)
                ft = np.array([np.sum(mass * stat ** int(s0 + j)) for j in inds]).real
                C('first_moment_shifted_Fejer_actual_nonnegative_sequence', np.min(ft) > -2e-12 and sum((np.sum(mass * stat ** s).real for s in range(j0 + 1, j0 + 1 + T))) <= 2 * np.dot(1 - abs(inds) / K, ft) + 1e-11)
                kk = abs(np.array([np.sum(sig * stat ** int(s0 + j)) for j in inds])) ** 2
                C('square_shifted_Fejer_actual_complex_signed_measure', sum((abs(np.sum(sig * stat ** s)) ** 2 for s in range(j0 + 1, j0 + 1 + T))) <= 2 * np.dot(1 - abs(inds) / K, kk) + 1e-11)
for n in (41, 83, 167, 307, 673):
    q, b, a = glob(n)
    i, j = np.indices((n, n))
    can = np.minimum(i, n - i) ** 2 + np.minimum(j, n - j) ** 2
    C('physical_q_b_and_removed_dc_Poisson_bound', np.max(abs(b - (0.5 * np.exp(-np.pi * can / (2 * n)) - 1 / n))) <= max(1e-12, 3 * np.exp(-n * 0.2)))
    C('physical_weight_autocorrelation_majorant', np.max(a - np.exp(-np.pi * can / (2 * n)) / n) < 2e-12 and a.min() > -1e-13)
    A = np.array([[3, 2], [4, 3]])
    s = 0
    for m in (0, 1, 2, 3, 5):
        S = np.linalg.matrix_power(A, m)
        x = (S[0, 0] * i + S[0, 1] * j) % n
        y = (S[1, 0] * i + S[1, 1] * j) % n
        corr = np.sum(q * b[x, y]) / n
        lam = np.linalg.svd(S.astype(float), compute_uv=False)[0]
        classical = 1 / np.sqrt(17 + 4 * (lam ** 2 + lam ** (-2)))
        cal.append([n, m, round(float(corr), 9), round(float(classical), 9)])
        if m <= 1:
            C('bare_true_short_profile_with_known_dc_error', abs(corr - classical) < 3 / n)
    if n == 41:
        C('false_pointwise_all_clock_Q_recurrence', abs(cal[-1][2] - cal[-5][2]) < 1e-08 and cal[-1][2] > 0.12)
x, w = hermgauss(95)
w = w / np.sqrt(np.pi)
for lam in (0.5, 0.75, 1.0, 1.4, 1.9, 2.4):
    integral = 0.25 * np.einsum('i,j,ij->', w, w, np.exp(-((lam * x[:, None]) ** 2 + (x[None, :] / lam) ** 2) / 4))
    value = 1 / np.sqrt(17 + 4 * (lam ** 2 + lam ** (-2)))
    C('unequal_covariance_tangent_determinant', abs(integral - value) < 1e-12)
C('false_interchange_Wick_directions_detected', wrong > 12)
print(json.dumps(dict(status='PASS', source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), checks=test, total=sum(test.values()), wrong_interchange_witnesses=wrong, bare_direct_crossing_and_tangent=cal), sort_keys=True, indent=2))
