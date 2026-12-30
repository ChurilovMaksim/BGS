if not __debug__:
    raise RuntimeError('normal verification required; optimized Python rejected')
import pathlib, hashlib, json, math, itertools
import numpy as np
from scipy.linalg import expm, logm
src = (pathlib.Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_four_mode_polynomial_control_gap_and_global_heat_mixing.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == '6c87cabca2747fa47f1f31776f902813c7ab7a7fda343bb7ceb07b5d469d33b7':
    raise RuntimeError('original finite predicate failed at line 6')
counts = {}

def C(tag, yes):
    if not yes:
        raise AssertionError(tag)
    counts[tag] = counts.get(tag, 0) + 1
rng = np.random.default_rng(625273)
H = lambda A: A.conj().T

def unit(n):
    Q, R = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    Q = Q @ np.diag(np.diag(R) / abs(np.diag(R)))
    return Q / np.exp(1j * np.angle(np.linalg.det(Q)) / n)

def hsbas(n):
    A = []
    I = np.eye(n)
    for i in range(n):
        for j in range(i):
            B = I[:, i, None] @ I[j, None, :]
            A += [(B + B.T) / np.sqrt(2), (B - B.T) * 1j / np.sqrt(2)]
        if i:
            A.append((sum((np.outer(I[k], I[k]) for k in range(i))) - i * np.outer(I[i], I[i])) / np.sqrt(i * (i + 1)))
    return np.array(A)

def ds(n):
    h = np.cos(2 * np.pi * (np.arange(n) + 0.125) / n)
    return (h, h - np.roll(h, -1))
for n in list(range(3, 78, 2)) + [91, 127]:
    h, d = ds(n)
    dif = d[None, :] - d[:, None]
    mask = ~np.eye(n, dtype=bool)
    w = dif[mask]
    C('clock_gap_quarter_oriented', min(abs(w)) * n ** 3 >= 8 - 1e-08)
    C('clock_gap_modular', min(abs(np.expm1(1j * w)) / abs(w)) > 0.45)
    m = int(64 * n ** 4)
    G = np.eye(n, dtype=complex)
    G[mask] = np.expm1(1j * m * w) / np.expm1(1j * w) / m
    C('Fourier_inverse_row_l1', np.linalg.norm(np.linalg.inv(G), np.inf) < 2)
    C('Gram_lower_every_channel', min(np.linalg.eigvalsh(G)) > 0.5)
for n in (3, 5, 7):
    h, d = ds(n)
    M = int(20 * n * n)
    l = np.arange(M)
    v = np.exp(1j * d[:, None] * l[None, :])
    G = v.conj() @ v.T / M
    a = np.linalg.solve(G, v.conj()) / M
    C('direct_waveform_inversion', max(abs(np.ravel(a @ v.T - np.eye(n)))) < 2e-13)
    for j in range(n):
        C('edge_coefficient_sum', sum(abs(a[j])) < 2)
    S = np.roll(np.eye(n), -1, axis=0)
    X = (S + S.T) / 2
    Y = (S - S.T) / 2j
    A = np.diag(np.exp(1j * l[-1] * h))
    for j in range(n):
        T = sum((c * (np.exp(1j * k * h)[:, None] * S * np.exp(-1j * k * h)[None, :]) for k, c in enumerate(a[j])))
        Z = np.zeros((n, n))
        Z[j, (j + 1) % n] = 1
        C('edge_real_imag_select', np.linalg.norm(T - Z) < 2e-12)
    if n == 3:
        z = a[0]
        target = np.zeros((n, n))
        target[0, 1] = target[1, 0] = 1
        ref = expm(0.2j * target)
        errors = []
        for L in (1, 2, 4, 8):
            P = np.eye(n, dtype=complex)
            for k, c in enumerate(z):
                D = np.diag(np.exp(1j * k * h))
                P = P @ D @ expm(0.4j * c.real * X / L) @ expm(-0.4j * c.imag * Y / L) @ H(D)
            err = np.linalg.norm(np.linalg.matrix_power(P, L) - ref, 2)
            errors.append(err)
            C('actual_edge_product_formula', err <= 0.15 / L)
        C('wrong_sign_crosscheck', errors[-1] < errors[0] / 4)
for n in (3, 5, 7, 9):
    h, d = ds(n)
    base = hsbas(n)
    nr = len(base)
    M = 10 * nr
    Vs = np.array([unit(n) for _ in range(M)])
    Bs = np.array([v * h @ H(v) for v in Vs])
    B = np.einsum('aij,lji->al', base, Bs).real
    Fr = B @ B.T / M
    inverse = np.linalg.inv(Fr)
    C('programmed_real_frame_nondegenerate', np.linalg.eigvalsh(Fr)[0] * n > 0.1)
    C('full_frame_trace', abs(np.trace(Fr) - n / 2) < 1e-12)
    eps = n ** (-1.5) * 0.02

    def endpoint(y):
        coeff = B.T @ inverse @ y / M
        P = np.eye(n, dtype=complex)
        for v, a in zip(Vs, coeff):
            P = P @ (v * np.exp(1j * a * h)) @ H(v)
        coeffs = np.einsum('aij,ji->a', base, -1j * logm(P)).real
        return (coeffs, P, coeff)
    for rep in range(5):
        y = rng.normal(size=nr)
        y *= eps / (np.linalg.norm(y) * (2 + rep))
        yy, P, c = endpoint(y)
        C('exact_dual_HS_differential', np.linalg.norm(B @ c - y) < 1e-13)
        C('chart_quadratic_remainder', np.linalg.norm(yy - y) <= 4 * n ** 1.5 * np.linalg.norm(y) ** 2)
        C('determinant_one_log_chart', abs(np.linalg.det(P) - 1) < 2e-12)
        z = y.copy()
        for j in range(3):
            z += y - endpoint(z)[0]
        C('inverse_chart_iteration', np.linalg.norm(endpoint(z)[0] - y) < 1e-11)
for n in (3, 7, 39, 99):
    D = np.diag(np.exp(2j * np.pi * np.arange(n) / n))
    S = np.roll(np.eye(n), -1, axis=0)
    ctr = np.array([(S + S.T) / 2, (S - S.T) / 2j, (D + H(D)) / 2, (D - H(D)) / 2j])
    C('four_low_covariance_axes_trace_normalization', max(abs((np.einsum('aij,bji->ab', ctr, ctr) - n / 2 * np.eye(4)).ravel())) < 4e-13)
print(json.dumps({'checks': counts, 'total': sum(counts.values()), 'status': 'PASS', 'seed': 625273}, indent=2, sort_keys=True))
