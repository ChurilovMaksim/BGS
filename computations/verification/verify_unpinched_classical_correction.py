if not __debug__:
    raise RuntimeError('normal verification required; optimized Python rejected')
from fractions import Fraction as R
from pathlib import Path
import numpy as np, itertools, math, json, hashlib
from scipy.linalg import expm, schur
src = (Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_full_unpinched_spectral_dispersion_and_first_classical_correction.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == '4681de759a240acd74ea2d74345fa439c5750daba8e1a83345f4c965b39ca734':
    raise RuntimeError('original finite predicate failed at line 7')
rng = np.random.default_rng(411652)
c = {}
moments = {}
errors = []

def C(s, v):
    if not v:
        raise AssertionError(s)
    c[s] = 1 + c.get(s, 0)
adj = lambda x: x.conj().T

def wav(n, a, b):
    j = np.arange(n)
    return np.diag(np.exp(2j * np.pi * b * (j + a / 2) / n)) @ np.roll(np.eye(n), -int(a), axis=0)

def axes(n):
    g = np.array([sum((np.exp(-np.pi * (j + k * n) ** 2 / n) for k in range(-4, 5))) for j in range(n)])
    g /= np.linalg.norm(g)
    B = []
    for a, b in itertools.product(range(-(n // 2), n // 2 + 1), repeat=2):
        if (a, b) <= (0, 0):
            continue
        W = wav(n, a, b)
        fac = abs(np.vdot(g, W @ g)) ** 2 / np.sqrt(2 * n)
        B.extend((fac * (W + adj(W)), 1j * fac * (W - adj(W))))
    return np.array(B)

def cat(n):
    j = np.arange(n)
    d = np.diag(np.exp(2j * np.pi * j * j / n))
    f = np.exp(2j * np.pi * np.outer(j, j) / n) / np.sqrt(n)
    l = f @ d @ adj(f)
    return f @ f @ l @ d @ l

def coeffs(H, U, m0):
    Z = np.array([np.eye(len(H), dtype=complex)] + [np.zeros_like(H)] * 4)
    trace = np.empty((m0 + 1, 5), complex)
    trace[0] = [1, 0, 0, 0, 0]
    Hj = H.copy()
    for i in range(1, m0 + 1):
        P = [np.eye(len(H), dtype=complex)]
        for l in range(1, 5):
            P.append(P[-1] @ (1j * Hj) / l)
        Z = np.array([sum((Z[r - l] @ P[l] for l in range(r + 1))) for r in range(5)])
        trace[i] = np.trace(Z, axis1=-2, axis2=-1) / len(H)
        Hj = U @ Hj @ adj(U)
    return trace
for n in (3, 5, 7, 9):
    U = cat(n)
    B = axes(n)
    W = U.copy()
    d = np.diag(schur(U, output='complex')[0])
    C('tracefree_real_native_axes', max(abs(np.trace(B, axis1=1, axis2=2))) < 1e-12 and np.linalg.norm(B - B.conj().transpose(0, 2, 1)) < 1e-11)
    T, P = schur(U, output='complex')
    P0 = P
    for use in (n, 1, max(2, n // 2)):
        S = P0[:, :use]
        Col = np.array([np.stack([E @ v - v * np.vdot(v, E @ v) for v in S.T], axis=1) for E in B])
        Y = np.hstack((Col.real.reshape(len(B), -1), Col.imag.reshape(len(B), -1)))
        eig = np.linalg.eigvalsh(Y @ Y.T)
        tr = eig.sum()
        C('actual_all_column_covariance_contraction', eig.min() > -1e-10 and eig.max() <= 1 + 1e-12 and (0 < tr < use))
        for s in (0.05, 0.7, 1.0, 4.0):
            C('full_correlated_Gaussian_Laplace_not_product_columns', np.log1p(2 * s * np.maximum(eig, 0)).sum() + 1e-12 >= tr * np.log1p(2 * s))
        for rep in range(4):
            H = np.einsum('a,aij->ij', rng.normal(size=len(B)), B)
            hh, V = np.linalg.eigh(H)
            vv = abs(adj(V) @ S) ** 2
            var = np.sum(vv * hh[:, None] ** 2, axis=0) - np.sum(vv * hh[:, None], axis=0) ** 2
            for h in (0.09, 0.31, -0.5):
                amp = np.sum(vv * np.exp(1j * h * hh[:, None]), axis=0)
                width = 2 * np.mean(1 - abs(amp))
                E = expm(1j * h * H)
                spec, basis = schur(E @ U, output='complex')
                ph = np.diag(spec)
                z = (abs(adj(basis) @ S) ** 2 * ph[:, None]).sum(axis=0)
                C('full_unpinched_optimal_width_from_both_spectral_bases', abs(width - 2 * np.mean(1 - abs(z))) < 2e-13)
                for j in range(use):
                    v = vv[:, j]
                    exact = np.sum(v[:, None] * v[None, :] * (1 - np.cos(h * (hh[:, None] - hh[None, :]))))
                    C('two_independent_spectral_draws_chord_identity', abs(1 - abs(amp[j]) ** 2 - exact) < 2e-13 and exact <= h * h * var[j] + 1e-13)
                    if abs(h) * np.max(abs(hh)) <= 1:
                        C('true_dispersion_lower_on_small_op_event', exact + 1e-13 >= 0.65 * h * h * var[j])
    if n > 5:
        continue
    mmax = 4
    terms = np.array([coeffs(E, U, mmax) for E in B])
    quad = terms[:, :, 2].sum(axis=0)
    quart = 3 * terms[:, :, 4].sum(axis=0)
    for a in range(len(B)):
        for b in range(a):
            plus = coeffs(B[a] + B[b], U, mmax)
            minus = coeffs(B[a] - B[b], U, mmax)
            quart += 0.5 * (plus[:, 4] + minus[:, 4] - 2 * terms[a, :, 4] - 2 * terms[b, :, 4])
    sigma = sum((np.trace(E @ E).real / n for E in B))
    cand = []
    for l in range(mmax):
        Uj = np.linalg.matrix_power(U, l)
        cand.append(sum((np.trace(E @ Uj @ E @ adj(Uj)).real / n for E in B)))
    for m in range(1, mmax + 1):
        C('actual_summed_Wick_quadratic_all_correlated_dates', abs(quad[m] + m * sigma / 2 + sum(((m - l) * cand[l] for l in range(1, m)))) < 1e-12)
    for m in range(1, mmax):
        C('actual_annular_two_sided_difference_at_each_date', abs(2 * quad[m] - quad[m - 1] - quad[m + 1] - cand[m]) < 2e-12)
    qfour = sum((np.trace(E @ E @ F @ F + E @ F @ E @ F + E @ F @ F @ E).real / n for E in B for F in B))
    C('native_Wick_DC_sixth_order_safe', abs(quart[1] - qfour / 24) < 1e-13)
    moments[n] = dict(variance=sigma, m4=qfour, full_finite_quartics=list(np.round(quart.real, 10)))
for m in range(1, 70):
    for lam in (R(1, 11), R(3), R(7, 4)):
        G = {k: R(int(rng.integers(-10, 30)), 17) for k in range(1, m + 1)}

        def B(m):
            return lam * m / 2 - lam * sum(((m - j) * G[j] for j in range(1, m))) + lam ** 2 * (R(7 * m, 240) + R(m * (m - 1), 32))
        C('arbitrary_classical_sequence_second_difference', (2 * B(m) - B(m - 1) - B(m + 1)) / lam == G[m] - lam / 16)
        C('zero_clock_two_sided_turn', -2 * B(1) / lam == -1 - 7 * lam / 120)
        C('signed_density_vs_atom_DC', -1 + lam / 240 - lam / 16 == -1 - 7 * lam / 120)
print(json.dumps(dict(status='PASS', source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(), checks=c, total=sum(c.values()), actual_low_N_Wick=moments), indent=2, sort_keys=True))
