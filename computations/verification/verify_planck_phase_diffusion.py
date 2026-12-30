"""Finite/adverse checks, not a proof of stochastic noncollision or asymptotic local universality."""
if not __debug__:
    raise RuntimeError('verification needs normal Python; -O and -OO are rejected')
import hashlib, json, pathlib, itertools, math
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linear_sum_assignment
p = (pathlib.Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_planck_phase_velocity_noise_diffusion_and_exact_channel.md')
if not hashlib.sha256(p.read_bytes()).hexdigest() == '0dbb27fc8a79ecf40a0f2eb0b5f45ea10cdde1153d75daf8c25c6688c5fff548':
    raise RuntimeError('original finite predicate failed at line 10')
tests = {}

def C(tag, yes):
    if not yes:
        raise AssertionError(tag)
    tests[tag] = tests.get(tag, 0) + 1
mp.mp.dps = 75

def amb(n):
    idx = range(-(n // 2), n // 2 + 1)
    ga = [sum((mp.exp(-mp.pi * (j + n * h) ** 2 / n) for h in range(-9, 10))) for j in range(n)]
    div = sum((x * x for x in ga))
    ang = [mp.exp(1j * 2 * mp.pi * k / (2 * n)) for k in range(2 * n)]
    es = {t: mp.exp(-mp.pi * t * t / (2 * n)) for t in range(-7 * n, 7 * n + 1)}

    def img(a, b):
        return sum(((-1 if (b * k + a * l + n * k * l) % 2 else 1) * es[a + n * k] * es[b + n * l] for k in range(-6, 7) for l in range(-6, 7)))
    f0 = img(0, 0)
    q = {}
    for a, b in itertools.product(idx, repeat=2):
        real = sum((ga[j] * ga[(j + a) % n] * ang[b * (2 * j + a) % (2 * n)] for j in range(n))) / div
        direct = img(a, b) / f0
        C('unfolded_theta_all_signed_weyls', abs(real - direct) < mp.mpf('1e-48'))
        cen = es[a] * es[b]
        C('image_dominance_both_sides', mp.mpf('.5') < abs(real * f0) / cen < mp.mpf('1.5'))
        C('strict_nonzero', abs(real) > 0)
        q[a, b] = abs(real) ** 4
    qfloor = mp.exp(-mp.pi * (n - 1) ** 2 / n)
    C('elliptic_min_scale', mp.mpf('.04') < min(q.values()) / qfloor < mp.mpf('6'))
    for a, b in itertools.product(idx, repeat=2):
        g = sum((v * (1 - mp.cos(2 * mp.pi * (i * b - j * a) / n)) for (i, j), v in q.items())) / n ** 2
        C('gamma_nonnegative_and_scalar_only', bool(g > mp.mpf('1e-40')) == bool(a or b))
        continuum = (1 - mp.exp(-mp.pi * (a * a + b * b) / (2 * n))) / (2 * n)
        C('actual_diffusive_symbol', abs(g - continuum) < mp.exp(-n / 4))
    return q
for n in (3, 5, 7, 9, 13, 17):
    amb(n)
rng = np.random.default_rng(85671)

def randomU(n):
    x = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(x)
    return q @ np.diag(np.diag(r) / abs(np.diag(r)))

def adj(A):
    return A.conj().T

def wen(n, a, b):
    return np.diag(np.exp(2j * np.pi * b * (np.arange(n) + a / 2) / n)) @ np.roll(np.eye(n), -a, axis=0)
for n in (3, 5, 7, 9):
    I = np.eye(n)
    idx = list(itertools.product(range(n), repeat=2))
    ga = np.array([sum((np.exp(-np.pi * (j + n * h) ** 2 / n) for h in range(-6, 7))) for j in range(n)])
    ga /= np.linalg.norm(ga)
    ws = [wen(n, *t) for t in idx]
    gs = [w @ ga for w in ws]
    P = np.array([np.outer(x, x.conj()) for x in gs])
    space = abs(np.array(gs).conj() @ np.array(gs).T) ** 2 - 1 / n
    w, v = np.linalg.eigh(space)
    coeff = v * np.sqrt(w.clip(0))
    coeff -= coeff.mean(axis=0)
    Bs = np.einsum('xa,xij->aij', coeff, P) / n
    q = abs(np.array([np.vdot(ga, w @ ga) for w in ws])) ** 4
    q[0] = 0
    sig = sum(q) / n
    qq = sum((b @ b for b in Bs))
    C('physical_tracefree', max((abs(np.trace(b)) for b in Bs)) < 3e-08)
    C('variance_operator', np.linalg.norm(qq - sig * I) < 1e-12)
    for (a, b), A in zip(idx, ws):
        val = sum((s @ A @ s for s in Bs))
        pred = sum((r * W @ A @ adj(W) for r, W in zip(q, ws))) / n
        C('physical_covariance_two_sided', np.linalg.norm(val - pred) < 1e-12)
        gamma = sum((r * (1 - np.cos(2 * np.pi * (x * b - y * a) / n)) for (x, y), r in zip(idx, q))) / n ** 2
        C('adjoint_generator_exact', np.linalg.norm((val - sig * A) / n + gamma * A) < 1e-12)
    for rep in range(4):
        S = randomU(n)
        phi = np.arange(n) * 2 * np.pi / n + 0.13 * np.sin(np.arange(n) * 1.7)
        U = S * np.exp(1j * phi) @ adj(S)
        H = rng.normal(size=len(idx)) @ Bs.reshape(len(idx), -1)
        H = H.reshape(n, n)
        B = np.array([adj(S) @ b @ S for b in Bs])
        L = np.sum(abs(B) ** 2, axis=0)
        hdiag = np.array([b.diagonal().real for b in B])
        Hgram = n * hdiag.T @ hdiag
        wt = np.array([(adj(S) @ w @ S).diagonal() for w in ws])
        C('moving_true_bracket', np.linalg.norm(Hgram - (wt.conj().T * q @ wt).real) < 4e-12)
        C('determinant_tangent_quotient', np.linalg.norm(Hgram @ np.ones(n)) < 1e-12)
        C('all_repulsion_row', max(abs(L.sum(axis=1) - sig)) < 1e-12 and min(L.sum(axis=1) - L.diagonal()) > 0.05)
        C('gaussian_norm_laplace', abs(np.prod(1 + 2 * 0.7 * np.linalg.eigvalsh(Hgram) / np.trace(Hgram)) - np.linalg.det(I + 1.4 * Hgram / np.trace(Hgram))) < 1e-12)
        C('frozen_offdiagonal_covariance', max(abs(L.ravel() - (sum((r * abs(adj(S) @ w @ S) ** 2 for w, r in zip(ws, q))) / n).ravel())) < 1e-12)
        BH = adj(S) @ H @ S
        d = 0.0002

        def eigen_lift(t):
            eig = np.linalg.eigvals(expm(1j * t * H) @ U)
            row, col = linear_sum_assignment(abs(np.exp(1j * phi)[:, None] - eig[None, :]))
            return np.angle(eig[col] * np.exp(-1j * phi))
        plus, minus = (eigen_lift(d), eigen_lift(-d))
        C('true_simple_eigen_velocity', max(abs((plus - minus) / (2 * d) - BH.diagonal())) < 3e-07)
        ct = np.zeros((n, n))
        for i, j in itertools.permutations(range(n), 2):
            ct[i, j] = 1 / np.tan((phi[i] - phi[j]) / 2)
        drift = (abs(BH) ** 2 * ct).sum(axis=1)
        C('true_cot_sign_second_derivative', max(abs((plus + minus) / d ** 2 - drift)) < 1.6e-06)
        C('adverse_wrong_cot', np.linalg.norm((plus + minus) / d ** 2 + drift) > 0.001)
        vv = BH.diagonal().real
        C('quotient_speed_lower', sum(abs(vv - np.median(vv))) >= sum(abs(vv)) / 2 - 1e-10)
    if n >= 7:
        h = (n - 1) // 2
        hidx = [k for k, (a, b) in enumerate(idx) if a in (h, n - h)]
        t = (np.eye(n)[:, 0] + np.eye(n)[:, h]) / np.sqrt(2)
        u = (np.eye(n)[:, 0] - np.eye(n)[:, h]) / np.sqrt(2)
        z = np.array([np.vdot(t, W @ t) - np.vdot(u, W @ u) for W in ws])
        C('cat_coherences_far_shifts_only', sum((abs(z[k]) ** 2 for k in range(len(idx)) if k not in hidx)) < 1e-19)
        C('wrong_uniform_neighbour_witness', np.sum(q * abs(z) ** 2) < 8 * n * np.exp(-np.pi * (n - 1) ** 2 / (2 * n)))
for k in range(2, 7):
    rad = F(1, 7)

    def det(x):
        return sum(((-1) ** sum((p[j] < p[i] for i in range(len(p)) for j in range(i + 1, len(p)))) * math.prod((x[i][p[i]] for i in range(len(p)))) for p in itertools.permutations(range(len(x)))))

    def vandermonde_int(n, r, m):
        return math.factorial(n) * det([[r ** (i + j + m + 1) / F(i + j + m + 1) for i in range(n)] for j in range(n)])
    C('fixed_arc_vandermonde_homogeneity', vandermonde_int(k, rad, 0) == rad ** (k * k) * vandermonde_int(k, F(1), 0))
    C('free_anchor_vandermonde_homogeneity', vandermonde_int(k - 1, rad, 2) == rad ** (k * k - 1) * vandermonde_int(k - 1, F(1), 2))
    C('positive_repulsion_constants', vandermonde_int(k, F(1), 0) > 0 and vandermonde_int(k - 1, F(1), 2) > 0)
print(json.dumps({'checks': tests, 'total': sum(tests.values()), 'status': 'PASS', 'seed': 85671}, indent=2, sort_keys=True))
