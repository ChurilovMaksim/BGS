if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as Q
import sys, argparse, json, itertools as it, math
import numpy as np
from scipy.linalg import expm
from verify_native_signed_difference_level_coproduct import bare, symbol, weyl

def require(c, m):
    if not c:
        raise RuntimeError(m)

def norm(a):
    return float(np.linalg.norm(a))
L = np.array([[3, -4], [-2, 3]], dtype=int)
Li = np.array([[3, 4], [2, 3]], dtype=int)
lam = 3 + 2 * np.sqrt(2)
rho = 1 / lam
Ps = (lam * np.eye(2) - L) / (lam - rho)
Pu = np.eye(2) - Ps

def exact_phases(bad):
    count = 0
    for n, z, k in it.product([5, 7, 9, 13], [(1, 0), (0, 1), (-2, 3), (4, -5)], [(1, 0), (0, 1), (-3, 4), (7, -2)]):
        a, b = z
        u, l = k
        gu, gl = (-b, a)
        phase = Q(u * gl - gu * l, n)
        wanted = Q((u * a + l * b) * (-1 if bad == 'deck' else 1), n)
        require((phase - wanted).denominator == 1, 'wrong ordinary deck conjugation sign')
        z2 = L @ z
        g2 = np.array([[3, 2], [4, 3]]) @ [gu, gl]
        require(tuple(g2) == (-int(z2[1]), int(z2[0])), 'wrong bare label transport')
        for j in range(n):
            jp = (j + gl) % n
            jpp = (jp + l) % n
            ph = Q(gu * (2 * j + gl), 2 * n) + Q(u * (2 * jp + l), 2 * n) - Q(gu * (2 * jpp - gl), 2 * n)
            target = Q(u * (2 * j + l), 2 * n) + wanted
            require((ph - target).denominator == 1, 'ordinary deck wrap phase')
            count += 1
    return count

def test(n, tau, bad):
    co = symbol()
    W = {k: weyl(n, *k).toarray() for k in co}
    M = bare(n)
    M = np.exp(2j * np.pi * (3 * n - 1) / 8) * M
    require(norm(M @ M.conj().T - np.eye(n)) < 1e-10, 'bare unitary')

    def G(z):
        return weyl(n, -int(z[1]), int(z[0])).toarray()

    def A(v):
        return sum((c * np.exp(2j * np.pi * np.dot(k, v) / n) * W[k] for k, c in co.items()))

    def U(x):
        return expm(1j * n * tau * A(L @ x)) @ M
    U0 = U(np.zeros(2))
    de = be = 0.0
    cases = []
    for z in [(1, 0), (0, 1), (-2, 3), (4, -5)]:
        x = np.array([0.37, -0.24])
        g = G(z)
        gn = G(L @ z)
        b0 = norm(M @ g @ M.conj().T - gn)
        be = max(be, b0)
        e = norm(U(x + z) - gn @ U(x) @ g.conj().T)
        de = max(de, e)
        require(b0 < 1e-10, 'bare exact ordinary covariance')
        require(e < 1e-10, 'scalar-free physical deck covariance')

    def S(s, m):
        P = np.eye(n, dtype=complex)
        v = s.copy()
        for _ in range(m):
            P = U(v) @ P
            v = rho * v
        return np.linalg.matrix_power(U0.conj().T, m) @ P

    def T(u, m):
        P = np.eye(n, dtype=complex)
        v = rho * u
        for _ in range(m):
            P = U(v).conj().T @ P
            v = rho * v
        return np.linalg.matrix_power(U0, m) @ P

    def H(z, m):
        s = Ps @ z
        u = -Pu @ z
        t = T(u, m)
        return S(s, m) @ G(z) @ (t if bad == 'adjoint' else t.conj().T)
    maxerr = tailmax = 0.0
    for z0 in [(1, 0), (1, 2), (-2, 1)]:
        z0 = np.array(z0, dtype=int)
        h = H(z0, 22)
        h18 = H(z0, 18)
        tail = norm(h - h18)
        require(tail < 1e-09, 'stable/unstable geometric tail finite stress')
        tailmax = max(tailmax, tail)
        for m in [-4, -2, -1, 1, 2, 4]:
            z = np.linalg.matrix_power(L if m > 0 else Li, abs(m)) @ z0
            V = np.linalg.matrix_power(U0, m) if m >= 0 else np.linalg.matrix_power(U0.conj().T, -m)
            err = norm(H(z, 22) - V @ h @ V.conj().T)
            maxerr = max(maxerr, err)
            require(err < 5e-08, 'false all-clock holonomy routing')
            cases.append(dict(z=z0.tolist(), m=m, error=err))
    return dict(n=n, tau=tau, deck_error=de, bare_error=be, tail_error=tailmax, routing_error=maxerr, route_cases=cases)

def multiplier(bad):
    v = Q(196) + Q(8, 10) - Q((0 if bad == 'shift' else 392) * 3, 5 * 100)
    require(v == Q(24306, 125), 'wrong actual fixed point shifted derivative')
    tau = Q(1, 10 ** 80)
    alo = tau * 3 * v / 2
    ahi = tau * 4 * v / 2
    require(alo > 0 and 6 - 4 * ahi > 2 and (6 - 4 * alo < 6), 'false fixed-point strict multiplier interval')
    return dict(qq_pi2=str(v), trace_lower=str(6 - 4 * ahi), trace_upper=str(6 - 4 * alo))
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--bad', choices=['deck', 'adjoint', 'shift'], default='')
    a = p.parse_args()
    count = exact_phases(a.bad)
    mult = multiplier(a.bad)
    cases = [(5, 0.002), (9, 0.002), (13, 0.002), (5, 1e-80), (9, 1e-80)] if not a.bad else [(5, 0.002)]
    out = [test(n, tau, a.bad) for n, tau in cases]
    if a.bad:
        raise RuntimeError('negative control did not fail as intended')
    print(json.dumps(dict(exact_phase_checks=count, fixed_point=mult, finite_cases=out), indent=2))
