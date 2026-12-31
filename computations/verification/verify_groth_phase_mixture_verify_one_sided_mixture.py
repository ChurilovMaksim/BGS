if not __debug__:
    raise RuntimeError('Assertions required')
import json, itertools
import numpy as np
pi = np.pi
rng = np.random.default_rng(2026123112)
N = 3

def k(t):
    return pi / N / np.tan(pi * t / N)

def design():
    for j in range(N):
        v = np.zeros(N, complex)
        v[j] = 1
        yield (v, 1 / (N * (N + 1)))
    for p in itertools.product(range(4), repeat=N):
        yield (1j ** np.array(p) / np.sqrt(N), N / ((N + 1) * 4 ** N))
vw = list(design())
a, b, z, M = (0.25, 1.2, 0.3 + 0.65j, 4.5)
roots = np.linspace(0, N, 240, endpoint=False)

def obs_grad_G(x):
    c = 2 * pi / N
    t = c * x
    dp = np.cosh((b + a) / N) - np.cos(t)
    dm = np.cosh((b - a) / N) - np.cos(t)
    g = np.log(dp / dm)
    gp = c * np.sin(t) * (1 / dp - 1 / dm)
    gpp = c * c * (np.cos(t) * (1 / dp - 1 / dm) - np.sin(t) ** 2 * (1 / dp ** 2 - 1 / dm ** 2))
    ki = k(z - x)
    q = np.sum(ki, axis=-1)
    qxi = ki * ki + (pi / N) ** 2
    qxixi = 2 * ki * qxi
    F = np.exp(-np.sum(g, axis=-1) - abs(q) ** 2 / M ** 2)
    lg = -gp - 2 * np.real(np.conj(q)[..., None] * qxi) / M ** 2
    lh = -gpp - 2 * np.real(abs(qxi) ** 2 + np.conj(q)[..., None] * qxixi) / M ** 2
    i, j = np.triu_indices(N, 1)
    G = F * (np.sum(lh + lg ** 2, axis=-1) / 2 + np.sum(k(x[..., i] - x[..., j]) * (lg[..., i] - lg[..., j]), axis=-1))
    scalar = F * np.sum(lg, axis=-1) * (N / (2 * pi))
    return (F, G, scalar)

def eval_phi(x, phi):
    U = np.diag(np.exp(2j * pi * x / N))
    value = 0.0
    for v, w in vw:
        V = (np.eye(N) + (np.exp(1j * phi) - 1) * np.outer(v, v.conj())) @ U
        y = N * np.angle(np.linalg.eigvals(V)) / (2 * pi)
        t = y[None, :] - roots[:, None]
        value += w * np.mean(obs_grad_G(t)[0])
    return value
errs = {0.04: [], 0.02: [], 0.01: []}
first = []
for _ in range(5):
    x = np.sort(rng.uniform(0, N, N))
    F, G, scalar = obs_grad_G(x[None, :] - roots[:, None])
    orig = np.mean(F)
    if not abs(np.mean(scalar)) < 1e-10:
        raise RuntimeError('original finite predicate failed at line 40')
    target = N / (4 * pi * pi * (N + 1)) * np.mean(G)
    for phi in errs:
        val = eval_phi(x, phi)
        errs[phi].append(abs((val - orig) / phi ** 2 - target))
    h = 1e-05
    first.append(abs((eval_phi(x, h) - eval_phi(x, -h)) / (2 * h)))
if not (max(first) < 1e-08 and max(errs[0.01]) < 0.0002):
    raise RuntimeError('original finite predicate failed at line 46')
finite_count = 0
worst = 0.0
for n in [4, 5, 8, 11]:
    for shifts in [[0, 2], [1, 2], [0, 4], list(range(n))]:
        weights = rng.uniform(size=len(shifts))
        weights /= weights.sum()
        lamb = np.vstack([np.exp(2j * pi * np.arange(n) * s / n) for s in shifts])
        avg = weights @ lamb
        fixed = abs(avg - 1) < 1e-12
        err = np.max(abs(lamb[:, fixed] - 1))
        worst = max(worst, err)
        if not np.all(fixed == np.all(abs(lamb - 1) < 1e-12, axis=0)):
            raise RuntimeError('original finite predicate failed at line 54')
        finite_count += n
print(json.dumps({'scope': 'finite exact second-design quadrature root-integrated one-sided Taylor, finite commuting circulant harmonic toy only', 'one_sided_quotient_errors': {k: max(v) for k, v in errs.items()}, 'centered_first_derivative': max(first), 'finite_harmonic_modes': finite_count, 'finite_harmonic_error': worst}, indent=2, sort_keys=True))
