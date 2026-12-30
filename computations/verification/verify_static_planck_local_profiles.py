if not __debug__:
    raise RuntimeError('normal verification required; optimized Python rejected')
from pathlib import Path
from fractions import Fraction as R
import numpy as np, itertools, hashlib, math, json
from scipy.linalg import expm, schur
src = (Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_static_planck_local_eigenstate_profile_and_joint_sharp_projectors.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == 'b169589b618c8726a0401e4ade6928d174789910dc0177ca72f31edcd53fa162':
    raise RuntimeError('original finite predicate failed at line 7')
rng = np.random.default_rng(6254524)
c = {}
wrong = 0

def check(k, b):
    if not b:
        raise AssertionError(k)
    c[k] = 1 + c.get(k, 0)
adj = lambda x: x.conj().T

def wav(n, a, b):
    j = np.arange(n)
    return np.diag(np.exp(2j * np.pi * b * (j + a / 2) / n)) @ np.roll(np.eye(n), -int(a), axis=0)

def sel(x, a, w, H):
    d = np.arange(1, H + 1)
    u = d / (H + 1)
    v = np.pi * u * (1 - u) / np.tan(np.pi * u) + u

    def psi(x):
        return -(np.sin(2 * np.pi * x[..., None] * d) @ (v / d)) / np.pi

    def err(x):
        return (1 + 2 * np.cos(2 * np.pi * x[..., None] * d) @ (1 - u)) / (2 * (H + 1))
    aa = a - x
    bb = x - a - w
    s = w + psi(aa) + psi(bb)
    e = err(aa) + err(bb)
    return (s + e, s - e)
for n in (3, 5, 7, 9):
    cen = range(-(n // 2), n // 2 + 1)
    labs = list(itertools.product(cen, repeat=2))
    ws = np.array([wav(n, *d) for d in labs])
    j = np.arange(n)
    g = sum((np.exp(-np.pi * (j + z * n) ** 2 / n) for z in range(-4, 5)))
    g /= np.linalg.norm(g)
    q0 = abs(np.einsum('i,aij,j->a', g, ws, g)) ** 4
    H = np.zeros((n, n), complex)
    for ix, (a, b) in enumerate(labs):
        if (a, b) <= (0, 0):
            continue
        xi = (rng.normal() + 1j * rng.normal()) * np.sqrt(q0[ix] / (2 * n))
        H += xi * ws[ix] + np.conj(xi) * adj(ws[ix])
    diag = np.diag(np.exp(2j * np.pi * j * j / n))
    F = np.exp(2j * np.pi * np.outer(j, j) / n) / np.sqrt(n)
    L = F @ diag @ adj(F)
    U = F @ F @ L @ diag @ L
    for t, h in ((0.7, 0.32), (-0.21, -0.13), (0.03, 0.07)):
        B = expm(1j * t * H) @ U
        A = expm(1j * (t + h) * H) @ U
        tB, basis = schur(B, output='complex')
        tA, ends = schur(A, output='complex')
        b = np.diag(tB)
        a = np.diag(tA)
        probs = abs(adj(basis) @ ends) ** 2
        disp = np.angle(np.conj(b)[:, None] * a)
        for m in (1, 2, 4):
            rank = 6 + m
            up = [np.linalg.matrix_power(U, j) for j in range(rank)]
            v0 = np.eye(n)
            G = [up[j] @ H @ adj(up[j]) for j in range(rank)]
            star = np.eye(n, dtype=complex)
            for X in G:
                star = star @ expm(1j * t * X)
            true = []
            sch = []
            for d in range(5):
                u = np.eye(n, dtype=complex)
                for j in range(rank):
                    u = u @ expm(1j * (t + h * (d <= j < d + m)) * G[j])
                r = np.linalg.matrix_power(B, d) @ np.linalg.matrix_power(A, m) @ np.linalg.matrix_power(B, -d - m)
                check('actual_full_two_baseline_schedule_product', np.linalg.norm(r - u @ adj(star)) < 1e-10)
                true.append(r)
                sch.append(u)
            for d, e in itertools.product(range(5), repeat=2):
                check('sliding_pair_exact_cancellation_before_noise', np.linalg.norm(true[d] @ adj(true[e]) - sch[d] @ adj(sch[e])) < 2e-10)
                if d != e:
                    wrong += int(np.linalg.norm(true[d] - true[e]) > 0.001)
                check('symmetric_difference_semigroup_exact', sum(((d <= j < d + m) != (e <= j < e + m) for j in range(rank))) == 2 * min(m, abs(d - e)))
            E = sum(true) / len(true)
            r0 = 0.81 ** m
            D = E - r0 * np.eye(n)
            ind = np.diag(adj(basis) @ E @ basis)
            tar = (probs * np.exp(1j * m * disp)).sum(axis=1)
            check('averaging_keeps_each_true_row_Fourier_coeff', max(abs(ind - tar)) < 1e-10)
            for theta in (-1.92, -0.13, 1.3, 2.4):
                mask = abs(np.angle(b * np.exp(-1j * theta))) < 1.0
                P = basis[:, mask] @ adj(basis[:, mask])
                check('local_positive_operator_variance_ineq', sum(abs(tar[mask] - r0) ** 2) <= np.trace(P @ adj(D) @ D).real + 1e-10)
            for kk in range(-2, 3):
                trace = np.trace(np.linalg.matrix_power(B, kk) @ np.linalg.matrix_power(A, m)) / n
                check('unfold_all_two_variable_moments', abs(np.sum(b[:, None] ** kk * a[None, :] ** m * probs) / n - trace) < 1e-11)
        r = np.trace(expm(1j * h * H)).real / n
        for m, d, e in ((3, 0, 1), (3, 0, 4), (1, 3, 3), (3, 2, 4)):
            Z = np.eye(n)
            for jj in reversed(range(m + max(d, e))):
                sa = t + h * (d <= jj < d + m)
                sb = t + h * (e <= jj < e + m)
                Z = sum((w @ expm(1j * sgn * sa * H) @ adj(w) @ Z @ (w @ expm(-1j * sgn * sb * H) @ adj(w)) for w in ws for sgn in (-1, 1))) / (2 * n * n)
            check('genuine_nonlinear_independent_surrogate_matrix_integral', np.linalg.norm(Z - r ** (2 * min(m, abs(d - e))) * np.eye(n)) < 1e-11)
    for k in (3, 6, 13, 28):
        th = 2 * np.pi * np.array([(j * j + 1) % max(2, n // 2) for j in range(n)]) / n
        masses = rng.random(n)
        masses /= masses.sum()
        sq = sum((sum(masses[th == s]) ** 2 for s in set(th)))
        Fk = sum(((1 - abs(m) / k) * abs(sum(masses * np.exp(1j * m * th))) ** 2 for m in range(1 - k, k))) / k
        check('grouped_Fejer_IPR_not_ungrouped_pairs', Fk + 1e-13 >= sq)
        check('actual_degenerate_spectrum_counts', sq >= sum(masses ** 2) - 1e-14)
for K in (4, 8, 19, 37):
    grid = np.arange(4096) / 4096
    for a, w in ((0.979, 0.12), (0.01, 0.4), (0.5, 0.2), (-0.42, 0.0004), (0.0, 0.78)):
        plus, minus = sel(grid, a, w, K)
        re = (grid - a) % 1
        mask = re < w
        eps = 1e-10
        check('explicit_Selberg_majorant_all_centers', np.max(mask.astype(float) - plus) < eps and np.max(minus - mask.astype(float)) < eps)
        check('explicit_positive_excess_correct_zero_coeff', np.min(plus - minus) > -eps and abs((plus - minus).mean() - 2 / (K + 1)) < eps)
        check('both_selberg_bounds_allow_circle_seam', abs(plus.mean() - w - 1 / (K + 1)) < eps and abs(minus.mean() - w + 1 / (K + 1)) < eps)
for L in (3, 9, 23):
    for m in range(1, L + 1):
        for r in (R(3, 4), R(10, 11), R(1, 2)):
            v = sum((r ** (2 * min(m, abs(d - e))) - r ** (2 * m) for e in range(L) for d in range(L))) / L ** 2
            check('correct_centred_overlap_variance_intervals', 0 <= v <= 2 / (L * (1 - r * r)))
check('noncommuting_time_order_negative', wrong > 70)
print(json.dumps(dict(status='PASS', source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), checks=c, total=sum(c.values()), wrong_ignore_shift=wrong), indent=2, sort_keys=True))
