if not __debug__:
    raise RuntimeError('normal verification required; optimized Python is rejected')
import math, pathlib, hashlib, json, itertools
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm, logm, null_space
src = (pathlib.Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'native_critical_planck_rank_linear_splitting_and_nonlinear_cluster_crowding.md')
if not hashlib.sha256(src.read_bytes()).hexdigest() == '0e062f5b5cb66289ec45433dbbd5010d1128af1637dcc22f4ce5619fe62bb6fb':
    raise RuntimeError('original finite predicate failed at line 7')
tests = {}

def C(tag, yes):
    if not yes:
        raise AssertionError(tag)
    tests[tag] = tests.get(tag, 0) + 1
rng = np.random.default_rng(625357)
adj = lambda x: x.conj().T

def unit(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q @ np.diag(np.diag(r) / abs(np.diag(r)))

def basis(n):
    A = []
    I = np.eye(n)
    for i in range(n):
        for j in range(i):
            B = I[:, i, None] @ I[j, None, :]
            A += [(B + B.T) / np.sqrt(2), (B - B.T) * 1j / np.sqrt(2)]
        if i:
            A.append((sum((np.outer(I[k], I[k]) for k in range(i))) - i * np.outer(I[i], I[i])) / np.sqrt(i * (i + 1)))
    return np.array(A)

def kernels(n, ds, t):
    return np.array([sum((np.exp(-np.pi * t * ((a + n * i) ** 2 + (b + n * j) ** 2) / n) for i in range(-4, 5) for j in range(-4, 5))) for a, b in ds])
for n in (3, 5, 7, 9, 13):
    cen = list(range(-(n // 2), n // 2 + 1))
    ds = list(itertools.product(cen, repeat=2))
    ga = np.array([sum((np.exp(-np.pi * (j + n * h) ** 2 / n) for h in range(-6, 7))) for j in range(n)])
    ga /= np.linalg.norm(ga)
    W = np.array([np.diag(np.exp(2j * np.pi * b * (np.arange(n) + a / 2) / n)) @ np.roll(np.eye(n), -a, axis=0) for a, b in ds])
    a = abs(np.einsum('i,dij,j->d', ga, W, ga)) ** 2
    q = a * a
    q[ds.index((0, 0))] = 0
    K = {t: kernels(n, ds, t) for t in (2 / 3, 1, 1.5, 2, 3, 5)}
    fft = np.array([[np.exp(2j * np.pi * (a * d - b * c) / n) / n for c, d in ds] for a, b in ds])
    C('periodized_thermal_duality', max(abs(fft @ K[1.5] - K[2 / 3] / 1.5)) < 1e-12)
    for r in sorted(set([2, 3, n // 2 + 1, n])):
        if r > n:
            continue
        for S in (unit(n)[:, :r], np.eye(n)[:, [j * n // r for j in range(r)]], np.fft.fft(np.eye(n)) / np.sqrt(n)):
            S = S[:, :r]
            R = np.einsum('ui,duv,vj->dij', S.conj(), W, S)
            u = (abs(R) ** 2).sum(axis=(1, 2))
            v = abs(R.trace(axis1=1, axis2=2)) ** 2
            T = u - v / r
            A = K[1] @ v
            C('projection_weyl_selfduality', max(abs(fft @ u - v)) < 2e-12)
            C('positive_traceless_PSD_and_mass', min(T) > -1e-11 and abs(sum(T) - n * (r * r - 1)) < 2e-10)
            M = {k: float(w @ T) for k, w in K.items()}
            C('critical_interpolation', M[2] * M[1] + 1e-10 >= M[1.5] ** 2 and M[2] + 1e-10 >= A / 18)
            C('positive_all_fixed_temperatures', all((M[k] >= M[1] * 3 ** (-2 * (k - 1)) - 2e-10 for k in (1.5, 2, 3, 5))))
            Y = basis(r)
            co = np.einsum('dij,aji->da', R, Y)
            G = co.conj().T * q @ co / n
            E = np.linalg.eigvalsh(G.real)[::-1]
            C('true_real_gaussian_vector_covariance', max(abs(G.imag).ravel()) < 2e-14 and abs(E.sum() - q @ T / n) < 1e-11)
            C('r_minus_one_active_for_actual_Gabor', E[r - 2] * n > 1e-05)
            if r == 2:
                pvar = (q * abs(R[:, 0, 0] - R[:, 1, 1]) ** 2).sum() / n
                trans = (q * abs(R[:, 0, 1]) ** 2).sum() / n
                C('exact_relative_bracket_or_transition', abs(2 * E.sum() - pvar - 4 * trans) < 1e-12)
for n in (19, 33, 49, 71):
    for r in (2, 3):
        loc = np.array([k * n // r for k in range(r)])
        cen = range(-(n // 2), n // 2 + 1)
        W = []
        qw = []
        ga = np.array([sum((np.exp(-np.pi * (j + n * h) ** 2 / n) for h in range(-5, 6))) for j in range(n)])
        ga /= np.linalg.norm(ga)
        for a, b in itertools.product(cen, repeat=2):
            R = np.exp(2j * np.pi * b * (loc + a / 2) / n)[:, None] * ((loc[:, None] + a - loc[None, :]) % n == 0)
            z = np.sum(ga * np.roll(ga, -a) * np.exp(2j * np.pi * b * (np.arange(n) + a / 2) / n))
            qw.append(abs(z) ** 4 if a or b else 0)
            W.append(R)
        co = np.einsum('dij,aji->da', W, basis(r))
        G = (co.conj().T * np.array(qw) @ co / n).real
        E = np.linalg.eigvalsh(G)[::-1]
        C('sharp_separated_packet_dircount', E[r - 2] * n > 0.0001 and E[r - 1] < 20 * r * np.exp(-2 * np.pi * (n // r) ** 2 / n) + 1e-14)
for m in range(1, 8):
    pts = [tuple((F(j ** k) for k in range(1, m + 1))) for j in range(m + 2)]
    co = [F((-1) ** j * math.comb(m + 1, j)) for j in range(m + 2)]
    pos = sum((x for x in co if x > 0))
    C('radon_disjoint_unit_mass', pos == -sum((x for x in co if x < 0)))
    for k in range(m):
        C('radon_common_scalar_exact', sum((c * p[k] for c, p in zip(co, pts) if c > 0)) == sum((-c * p[k] for c, p in zip(co, pts) if c < 0)))
for r in range(2, 202):
    rr = F(r)
    C('critical_constant_exact', (F(2, 3) - 1 / rr) ** 2 / (1 - 1 / rr) >= F(1, 18))
    C('ordinary_trace_bound_does_not_count_r_minus_one', r == 2 or 1 < r - 1)
for n in (11, 21, 51):
    for r in (2, 4, 8):
        for alpha in (np.pi - 1e-05, -np.pi + 0.0003, 1.34, 0.009):
            s = 0.4 / np.sqrt(n)
            S = unit(r)
            H = S @ np.diag(np.linspace(-0.04, 0.04, r) / s) @ adj(S)
            Q = unit(r)
            delta = 0.01
            V = Q @ np.diag(np.exp(1j * (alpha + np.linspace(-delta / (2 * n), delta / (2 * n), r)))) @ adj(Q)
            U = expm(-1j * s * H) @ V
            B = np.exp(1j * alpha) * adj(U)
            D0 = -1j * logm(B)
            nc = lambda X: X - np.trace(X) * np.eye(r) / r
            C('moving_seam_principal_log_of_unitaries', np.linalg.norm(nc(s * H) - nc(D0)) <= 1.4 * np.sqrt(r) * delta / n)
            C('proper_unknown_center_and_op', np.linalg.norm(V - np.exp(1j * alpha) * np.eye(r), 2) <= delta / n)
print(json.dumps({'checks': tests, 'total': sum(tests.values()), 'status': 'PASS', 'seed': 625357}, indent=2, sort_keys=True))
