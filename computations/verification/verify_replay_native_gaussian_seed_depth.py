if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact/numerical checks of Gaussian-seed depth algebra; synthetic supports only."""
import itertools, math, json
from fractions import Fraction as F
import numpy as np
import sympy as sp
rng = np.random.default_rng(20261230)

def exact_checks():
    ncases = 0
    covcases = 0
    for N in [3, 4, 5, 6]:
        z = []
        for k in range(N):
            t = sp.Rational(k + 1, N + 1)
            z.append((1 - t * t + 2 * sp.I * t) / (1 + t * t))
        for j in range(1, N + 1):
            V = sp.Matrix([[sp.expand_complex(a ** m) for m in range(j)] for a in z])
            G = sp.simplify(V.conjugate().T * V / N)
            d0 = sp.simplify(G.det())
            total = sp.S(0)
            weighted = sp.S(0)
            ew = [sp.Rational(k + 1, N * (N + 1) // 2) for k in range(N)]
            for I in itertools.combinations(range(N), j):
                delta = sp.prod((sp.expand_complex((z[q] - z[p]) * sp.conjugate(z[q] - z[p])) for p, q in itertools.combinations(I, 2)))
                total += delta
                weighted += delta * sp.prod((ew[i] for i in I))
            if not sp.simplify(d0 - total / N ** j) == 0:
                raise RuntimeError('original finite predicate failed at line 27')
            if not sp.simplify((V.conjugate().T * sp.diag(*ew) * V).det() - weighted) == 0:
                raise RuntimeError('original finite predicate failed at line 28')
            rising = math.prod((N + r for r in range(j)))
            if not sp.simplify(total * sp.Rational(math.factorial(N - 1), math.factorial(N + j - 1)) - d0 * sp.Rational(N ** j, rising)) == 0:
                raise RuntimeError('original finite predicate failed at line 30')
            ncases += 1
        if N <= 4:
            powers = {m: [sp.expand_complex(a ** m) for a in z] for m in range(-4, 5)}
            for m in [1, 2]:
                for n in [1, 2]:
                    raw = sp.S(0)
                    for i, k, l, r in itertools.product(range(N), repeat=4):
                        counts = list({x: (i, k, l, r).count(x) for x in set((i, k, l, r))}.values())
                        fac = 9 if counts == [4] else 1 if sorted(counts) == [2, 2] else 0
                        if fac:
                            raw += fac * powers[m][i] * powers[-m][k] * powers[n][l] * powers[-n][r] / N ** 2
                    C = sum(powers[m - n]) / N
                    P = sum(powers[m + n]) / N
                    expected = 1 + C * sp.conjugate(C) + P * sp.conjugate(P) + sp.Rational(6, N)
                    if not sp.simplify(raw - expected) == 0:
                        raise RuntimeError('original finite predicate failed at line 46')
                    covcases += 1
    return {'exact_subset_Gram_cases': ncases, 'exact_covariance_fourth_expansion_cases': covcases}

def alpha_recursion(z, w):
    N = len(z)
    mu = np.exp(1j * np.arange(N + 1)[:, None] * np.angle(z)) @ w
    coeff = np.array([1.0 + 0j])
    h = 1.0
    out = []
    for r in range(N - 1):
        abar = np.dot(coeff, mu[1:r + 2]) / h
        a = np.conj(abar)
        nxt = np.concatenate(([0j], coeff)) - abar * np.concatenate((np.conj(coeff[::-1]), [0j]))
        h *= 1 - abs(a) ** 2
        if not (h > 0 and abs(nxt[-1] - 1) < 1e-10):
            raise RuntimeError('original finite predicate failed at line 58')
        coeff = nxt
        out.append(a)
    return (np.array(out), mu)

def numerical():
    reports = []
    for N in [11, 31, 81, 161]:
        z = np.exp(2j * np.pi * (np.arange(N) + 0.1 * np.sin(2 * np.pi * np.arange(N) / N)) / N)
        e = rng.exponential(size=N)
        w = e / e.sum()
        alphas, mu = alpha_recursion(z, w)
        ell = -np.log1p(-abs(alphas) ** 2)
        checks = []
        for j in sorted(set([1, 2, N // 4, N // 2, int(0.8 * N), N])):
            if j < 1:
                continue
            V = np.exp(1j * np.angle(z)[:, None] * np.arange(j)[None, :])
            G0 = V.conj().T @ V / N
            Gw = V.conj().T @ (w[:, None] * V)
            L0 = -np.linalg.slogdet(G0)[1]
            L = -np.linalg.slogdet(Gw)[1]
            jscore = np.dot(np.arange(j - 1, 0, -1), ell[:j - 1])
            if not abs(jscore - L) < 1e-07:
                raise RuntimeError('original finite predicate failed at line 74')
            lev = np.sum(np.linalg.qr(V, mode='reduced')[0].real ** 2 + np.linalg.qr(V, mode='reduced')[0].imag ** 2, axis=1)
            if not (abs(sum(lev) - j) < 1e-08 and max(lev) <= 1 + 1e-08):
                raise RuntimeError('original finite predicate failed at line 76')
            upper = L0 - np.dot(lev, np.log(N * w))
            if not L <= upper + 1e-07:
                raise RuntimeError('original finite predicate failed at line 78')
            if j > 1:
                if not np.sum(abs(alphas[:j - 1]) ** 2) + 1e-10 >= 1 - np.exp(-L / (j - 1)):
                    raise RuntimeError('original finite predicate failed at line 80')
                Gm = V[:, :j - 1].conj().T @ (w[:, None] * V[:, :j - 1])
                b = V[:, :j - 1].conj().T @ (w * V[:, j - 1])
                adirect = np.conj(np.linalg.solve(Gm, b)[0])
                if not abs(adirect - alphas[j - 2]) < 1e-07:
                    raise RuntimeError('original finite predicate failed at line 81')
            checks.append({'j': j, 'reflection_Gram_error': float(abs(jscore - L)), 'logsum_upper_slack': float(upper - L)})
        L_N = np.dot(np.arange(N - 1, 0, -1), ell)
        V = np.exp(1j * np.angle(z)[:, None] * np.arange(N)[None, :])
        D_N = -np.linalg.slogdet(V.conj().T @ V / N)[1]
        exact = D_N - N * np.log(N) - np.sum(np.log(w))
        if not abs(L_N - exact) < 1e-07:
            raise RuntimeError('original finite predicate failed at line 86')
        reports.append({'N': N, 'checks': checks, 'endpoint_budget_error': float(abs(L_N - exact)), 'entropy_correction_over_N': float(-np.log(N) - np.mean(np.log(w)))})
    return reports
print(json.dumps({'scope': 'finite deterministic synthetic supports, exact rational subset/cumulant checks and numerical Gram/Verblunsky identities, not native asymptotic verification', 'exact': exact_checks(), 'numerical': numerical()}, indent=2))
