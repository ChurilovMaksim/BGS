"""Finite direct generator/stationary-scalar controls, not asymptotic or native proof."""
if not __debug__:
    raise RuntimeError('Assertions required')
import math, json, itertools
import numpy as np
import mpmath as mp
rng = np.random.default_rng(202612311)
pi = np.pi

def k(t, N):
    return pi / N / np.tan(pi * t / N)

def kd(t, N):
    return -k(t, N) ** 2 - (pi / N) ** 2

def kdd(t, N):
    return -2 * k(t, N) * kd(t, N)

def qfield(x, z, N):
    return np.sum(k(z - x, N))
max_bg = 0.0
max_der = 0.0
num = 0
for N in [3, 5, 17, 41, 101]:
    for _ in range(10):
        x = np.sort(rng.uniform(0, N, N))
        for z in [0.2 + 0.15j, 1.3 + 1j, -0.4 + 0.7j, 2.1 + 3j]:
            qi = k(z - x, N)
            q = np.sum(qi)
            qp = np.sum(kd(z - x, N))
            grad = -kd(z - x, N)
            hess = kdd(z - x, N)
            i, j = np.triu_indices(N, 1)
            G = np.sum(hess) / 2 + np.sum(k(x[i] - x[j], N) * (grad[i] - grad[j]))
            max_bg = max(max_bg, abs(G + q * qp))
            num += 1
            if not abs(qp) <= -q.imag / z.imag + 1e-10:
                raise RuntimeError('original finite predicate failed at line 25')
            if not np.sum(abs(grad) ** 2) <= -q.imag / z.imag ** 3 + 1e-08:
                raise RuntimeError('original finite predicate failed at line 26')
            max_der = max(max_der, abs(qp) / -q.imag * z.imag)
if not max_bg < 2e-07:
    raise RuntimeError('original finite predicate failed at line 28')
max_jump = 0.0
jumpcount = 0
for N in [3, 11, 31]:
    for rep in [False, True]:
        for _ in range(10):
            x = np.sort(rng.uniform(0, N, N))
            if rep:
                x[1] = x[0]
            v = rng.normal(size=N) + 1j * rng.normal(size=N)
            v = v / np.linalg.norm(v)
            U = np.diag(np.exp(2j * pi * x / N))
            for phi in [0.002, 0.2, pi, 5.9]:
                V = (np.eye(N) + (np.exp(1j * phi) - 1) * np.outer(v, v.conj())) @ U
                y = N * np.angle(np.linalg.eigvals(V)) / (2 * pi)
                for z in [0.1 + 0.2j, 1.4 + 0.7j, 3 + 1j]:
                    jump = abs(qfield(y, z, N) - qfield(x, z, N))
                    ratio = jump * z.imag / pi
                    max_jump = max(max_jump, ratio)
                    jumpcount += 1
                    if not ratio <= 1 + 1e-10:
                        raise RuntimeError('original finite predicate failed at line 44')

def design(N):
    for j in range(N):
        v = np.zeros(N, complex)
        v[j] = 1
        yield (v, 1 / (N * (N + 1)))
    for phases in itertools.product(range(4), repeat=N):
        v = 1j ** np.array(phases) / np.sqrt(N)
        yield (v, N / ((N + 1) * 4 ** N))

def obs_and_G(x, N, a, b, z, M):
    c = 2 * pi / N
    t = c * x
    dp = np.cosh((b + a) / N) - np.cos(t)
    dm = np.cosh((b - a) / N) - np.cos(t)
    g = np.log(dp / dm)
    gp = c * np.sin(t) * (1 / dp - 1 / dm)
    gpp = c * c * (np.cos(t) * (1 / dp - 1 / dm) - np.sin(t) ** 2 * (1 / dp ** 2 - 1 / dm ** 2))
    q = qfield(x, z, N)
    qxi = -kd(z - x, N)
    qxixi = kdd(z - x, N)
    F = np.exp(-np.sum(g) - abs(q) ** 2 / M ** 2)
    llgrad = -gp - 2 * np.real(np.conj(q) * qxi) / M ** 2
    llhess = -2 * np.real(np.outer(np.conj(qxi), qxi)) / M ** 2
    llhess[np.diag_indices(N)] += -gpp - 2 * np.real(np.conj(q) * qxixi) / M ** 2
    i, j = np.triu_indices(N, 1)
    G = F * (np.sum(np.diag(llhess) + llgrad ** 2) / 2 + np.sum(k(x[i] - x[j], N) * (llgrad[i] - llgrad[j])))
    common_scalar = F * (np.sum(llgrad) ** 2 + np.sum(llhess)) * (N / (2 * pi)) ** 2
    target = N / (2 * pi * pi * (N + 1)) * G + common_scalar / (N * (N + 1))
    return (F, G, common_scalar, target)

def obs(x, N, a, b, z, M):
    t = 2 * pi / N * x
    return np.exp(-np.sum(np.log((np.cosh((b + a) / N) - np.cos(t)) / (np.cosh((b - a) / N) - np.cos(t)))) - abs(qfield(x, z, N)) ** 2 / M ** 2)
errs = {0.04: [], 0.02: [], 0.01: []}
designerr = 0.0
numdesign = 0
for N in [3, 5]:
    vv = list(design(N))
    if not abs(sum((w for v, w in vv)) - 1) < 1e-12:
        raise RuntimeError('original finite predicate failed at line 77')
    P2 = sum((w * np.kron(np.outer(v, v.conj()), np.outer(v, v.conj())) for v, w in vv))
    swap = np.eye(N * N).reshape(N, N, N, N).transpose(1, 0, 2, 3).reshape(N * N, N * N)
    designerr = max(designerr, np.max(abs(P2 - (np.eye(N * N) + swap) / (N * (N + 1)))))
    for _ in range(3):
        x = np.sort(rng.uniform(0, N, N))
        z = 0.3 + 0.65j
        a = 0.25
        b = 1.2
        M = 4.5
        F, G, sc, target = obs_and_G(x, N, a, b, z, M)
        U = np.diag(np.exp(2j * pi * x / N))
        for phi in errs:
            val = 0.0
            for v, w in vv:
                P = np.outer(v, v.conj())
                for sign in [-1, 1]:
                    V = (np.eye(N) + (np.exp(sign * 1j * phi) - 1) * P) @ U
                    y = N * np.angle(np.linalg.eigvals(V)) / (2 * pi)
                    val += w * (obs(y, N, a, b, z, M) - F) / phi ** 2
            errs[phi].append(abs(val - target))
            numdesign += len(vv) * 2
if not designerr < 1e-12:
    raise RuntimeError('original finite predicate failed at line 94')
if not (max(errs[0.01]) < 0.0002 and max(errs[0.01]) < max(errs[0.04]) / 5):
    raise RuntimeError('original finite predicate failed at line 95')
mp.mp.dps = 70
st_err = mp.mpf('0')
numst = 0
for b in [mp.mpf('.2'), mp.mpf(1), mp.mpf(4)]:
    for x in [mp.mpf(0), mp.mpf('.1'), mp.mpf(1), mp.mpf(10)]:
        cb = 2 * b / (b * b + 4 * mp.pi ** 2 * x * x)
        ratio = []
        for a0 in [b / 100, b / 1000, b / 10000]:
            g = mp.log(((b + a0) ** 2 + 4 * mp.pi ** 2 * x * x) / ((b - a0) ** 2 + 4 * mp.pi ** 2 * x * x))
            ratio.append(abs(g - 2 * a0 * cb) / (a0 ** 3 * cb))
            numst += 1
        if not max(ratio) < 100 / (b * b):
            raise RuntimeError('original finite predicate failed at line 106')
        st_err = max(st_err, max(ratio) * b * b)
for x in [mp.mpf('.1'), mp.mpf(1), mp.mpf(10), mp.mpf(100)]:
    vals = [(mp.exp(-t * x) - 1 + t * x) / (t * t) for t in [mp.mpf('.1'), mp.mpf('.01'), mp.mpf('.001'), mp.mpf('.00001')]]
    if not (all((a <= b for a, b in zip(vals, vals[1:]))) and vals[-1] < x * x / 2):
        raise RuntimeError('original finite predicate failed at line 110')
print(json.dumps({'scope': 'finite deterministic complex Burgers, rank-one spectra, finite exact second-design central derivative and numerical small-phase convergence, high precision scalar expansion only', 'burgers_cases': num, 'burgers_error': max_bg, 'max_normalized_derivative': max_der, 'rank_one_jump_cases': jumpcount, 'max_jump_to_bound': max_jump, 'finite_design_eig_solves': numdesign, 'design_tensor_error': designerr, 'phase_quotient_errors': {k: max(v) for k, v in errs.items()}, 'scalar_expansion_cases': numst, 'scaled_scalar_remainder_max': float(st_err)}, indent=2, sort_keys=True))
