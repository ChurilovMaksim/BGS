import json, math
import numpy as np
if not __debug__:
    raise RuntimeError('run without optimization')

def require(c, msg):
    if not c:
        raise RuntimeError(msg)
rg = np.random.default_rng(3126)
cases = 0
worst = 0.0
false_entropy = 0.0
jensencases = 0
scaling = 0
maxscale = 0.0
unioncases = 0
Q = 16384
theta = 2 * np.pi * np.arange(Q) / Q
for n in [3, 7, 13, 31]:
    for roots in [np.ones(n), np.exp(2j * np.pi * np.arange(n) / n), np.exp(1j * rg.uniform(-np.pi, np.pi, n))]:
        for h in [1.5, 4.0, 7.0]:
            z = np.exp(-h / n + 1j * theta[:, None]) * roots
            C = np.mean((1 + z) / (1 - z), axis=1)
            dh = -np.mean(2 * z / (1 - z) ** 2, axis=1) / n
            X = C.real
            Y = C.imag
            dx = -2j * np.pi * dh
            GX = 0.5 * X * dh.real - Y * dx.real / (4 * np.pi)
            require(abs(X.mean() - 1) < 2e-13, 'root mean one')
            for p in [1.3, 2.0, 3.0, 5.0]:
                phip = p * X ** (p - 1)
                psip = (p - 1) * X ** p
                L = np.mean(phip * GX)
                R = 0.5 * np.mean(psip * dh.real)
                e = abs(L - R) / (1 + abs(L) + abs(R))
                worst = max(worst, float(e))
                false_entropy = max(false_entropy, float(abs(L - 0.5 * np.mean(p * X ** p * dh.real))))
                require(e < 2e-12 and R <= 1e-10, ('convex Poisson entropy drift sign', n, h, p, e, L, R))
                cases += 1
                z2 = np.exp(-(h + 1.4) / n + 1j * theta[:, None]) * roots
                X2 = np.mean((1 + z2) / (1 - z2), axis=1).real
                require(np.mean(X2 ** (p + 1)) <= np.mean(X ** (p + 1)) + 1e-10, 'radial Jensen')
                jensencases += 1
require(false_entropy > 0.1, 'wrong omission of Phi term detected')
for m in [1, 2, 7, 19]:
    for lam in [0.25, 0.7, 1.0, 2.0, 4.0]:
        for q in range(5):
            x = rg.normal(size=m)
            Z = rg.normal(size=(m, m)) + 1j * rg.normal(size=(m, m))
            G = (Z + Z.conj().T) / 2
            a = np.linalg.eigvalsh(lam * (np.diag(x) + G))
            b = np.linalg.eigvalsh(np.diag(lam * x) + lam * G)
            err = np.max(abs(a - b))
            maxscale = max(maxscale, float(err))
            require(err < 1e-10 and abs(np.var((lam * G).real) - lam ** 2 * np.var(G.real)) < 1e-09, 'exact static Gaussian intensity scaling')
            scaling += 1
for n in [7, 11, 41]:
    for r in [1, 2, 4]:
        for k in [1, 3, 5]:
            for trial in range(6):
                points = rg.integers(0, n, r)
                covered = {int((p - j) % n) for p in points for j in range(k)}
                require(len(covered) <= min(n, k * r), 'finite motif label-edit origin bound')
                unioncases += 1
print(json.dumps(dict(status='PASS', convex_entropy_cases=cases, maximum_normalized_entropy_error=worst, wrong_entropy_factor_detected=false_entropy, radial_Jensen_cases=jensencases, finite_gaussian_scaling_cases=scaling, maximum_scaling_error=maxscale, cyclic_motif_edit_cases=unioncases, scope='Finite entropy drift and scaling controls, not full stochastic convergence or native input UI.')))
