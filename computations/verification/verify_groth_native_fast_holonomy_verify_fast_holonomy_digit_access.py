"""Finite algebra/geometry replay. Nonliteral calibrated matrices test identities only."""
if not __debug__:
    raise RuntimeError('No optimized execution')
import math, json, random
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm, expm_frechet
from verify_native_signed_difference_level_coproduct import bare, symbol, weyl
L = ((3, -4), (-2, 3))
Li = ((3, 4), (2, 3))

def app(B, x):
    return (B[0][0] * x[0] + B[0][1] * x[1], B[1][0] * x[0] + B[1][1] * x[1])

def power(B, x, j):
    for _ in range(j):
        x = app(B, x)
    return x

def add(a, b):
    return tuple((x + y for x, y in zip(a, b)))

def sub(a, b):
    return tuple((x - y for x, y in zip(a, b)))

def det(a, b):
    return a[0] * b[1] - a[1] * b[0]

def stop(c):
    return max(map(abs, c))

def require(c, m):
    if not c:
        raise AssertionError(m)

def norm(a):
    return float(np.linalg.norm(a, 2))

def digit_tests():
    rng = random.Random(310126)
    ct = 0
    prefix = 0
    mx = 0
    maxdigits = 0
    bad = 0
    quad = 0
    with localcontext() as ctx:
        ctx.prec = 300
        lam = D(3) + 2 * D(2).sqrt()
        rho = 1 / lam

        def stable(a):
            la = app(L, a)
            return tuple(((lam * D(x) - D(y)) / (lam - rho) for x, y in zip(a, la)))

        def unstable(a):
            return tuple((D(x) - y for x, y in zip(a, stable(a))))
        for R in [1, 5, 41, 1000, 10 ** 9, 10 ** 25, 10 ** 45]:
            J = 0
            while lam ** J < D(R + 2):
                J += 1
            for _ in range(40):
                z = (rng.randint(-R, R), rng.randint(-R, R))
                l = power(L, z, J)
                us = unstable(l)
                rs = []
                j = 0
                while True:
                    q = tuple((int((x / lam ** j).to_integral_value(rounding=ROUND_HALF_EVEN)) for x in us))
                    rs.append(q)
                    if q == (0, 0):
                        break
                    j += 1
                    require(j < 200, 'digit runaway')
                ds = [sub(rs[k], app(L, rs[k + 1])) for k in range(len(rs) - 1)] or [(0, 0)]
                ds[0] = add(ds[0], sub(l, rs[0]))
                c = (0, 0)
                for k in range(len(ds) - 1, -1, -1):
                    b = tuple((x * lam ** k for x in stable(c)))
                    mx = max(mx, float(stop(b)))
                    require(stop(b) < 100, 'unbounded scaled stable prefix')
                    prefix += 1
                    c = add(c, power(L, ds[k], k))
                    maxdigits = max(maxdigits, stop(ds[k]))
                require(c == l, 'integer digit reconstruction')
                ct += 1
                require(stop(stable(l)) < 10, 'bad common boost')
                if len(ds) > 3:
                    c = ds[0]
                    badbase = tuple((x * lam ** (len(ds) - 1) for x in stable(c)))
                    if stop(badbase) > 100:
                        bad += 1
                x = (rng.randint(-R, R), rng.randint(-R, R))
                y = (rng.randint(-R, R), rng.randint(-R, R))
                D_x = sub(unstable(x), stable(x))
                D_y = sub(unstable(y), stable(y))
                tol = D('1e-15')
                require(abs(det(D_x, y) - det(D_y, x)) < tol, 'wrong D quadratic symmetry')
                quad += 1
    require(maxdigits <= 20 and bad > 0, 'digit bounds/adverse ascending control')
    return dict(integer_reconstructions=ct, stable_prefix_checks=prefix, max_digit=maxdigits, max_scaled_stable_prefix=mx, ascending_order_bound_rejected=bad, quadratic_symmetry_checks=quad)

def physical(n, tau):
    LL = np.array(L, dtype=np.int64)
    LLi = np.array(Li, dtype=np.int64)
    lam = 3 + 2 * np.sqrt(2)
    rho = 1 / lam
    PS = (lam * np.eye(2) - LL) / (lam - rho)
    PU = np.eye(2) - PS
    co = symbol()
    W = {k: weyl(n, *k).toarray() for k in co}
    M = bare(n)
    eye = np.eye(n, dtype=complex)

    def A(v):
        return sum((c * np.exp(2j * np.pi * np.dot(k, v) / n) * W[k] for k, c in co.items()))

    def U(x):
        return expm(1j * n * tau * A(LL @ (np.asarray(x) % n))) @ M

    def G(z):
        return weyl(n, -int(z[1]), int(z[0])).toarray()

    def P(x, j):
        p = eye.copy()
        v = np.asarray(x, dtype=float) % n
        for _ in range(j):
            p = U(v) @ p
            v = LL @ v % n
        return p

    def S(x, a, p=18):
        p0 = eye.copy()
        p1 = eye.copy()
        v = np.asarray(x, dtype=float) % n
        s = a.copy()
        for _ in range(p):
            p0 = U(v) @ p0
            p1 = U(v + s) @ p1
            v = LL @ v % n
            s *= rho
        return p0.conj().T @ p1

    def T(x, a, p=18):
        p0 = eye.copy()
        p1 = eye.copy()
        v = np.asarray(x, dtype=float) % n
        s = a.copy()
        for _ in range(p):
            v = LLi @ v % n
            s *= rho
            p0 = U(v).conj().T @ p0
            p1 = U(v + s).conj().T @ p1
        return p0.conj().T @ p1

    def H(x, z):
        return S(x, PS @ z) @ G(z) @ T(x, -PU @ z).conj().T
    maxA = 0
    maxQ = 0
    maxwrong = 0
    ct = 0
    for x in (np.array([0.31, -0.27]), np.array([1.13, 0.77]), np.array([-2.14, 3.8])):
        for z, w in ((np.array([1, 0]), np.array([0, 1])), (np.array([-2, 1]), np.array([3, -1])), (np.array([5, -3]), np.array([-1, 2]))):
            s = PS @ z
            Sc = S(x, s)
            phase = np.exp(-2j * np.pi * det(z, w) / (2 * n))
            rhs = Sc @ H(x + s, w) @ Sc.conj().T @ H(x, z)
            act = H(x, z + w)
            e = norm(act - phase * rhs)
            maxA = max(maxA, e)
            maxwrong = max(maxwrong, norm(act - phase.conjugate() * rhs))
            require(e < 1e-06, 'exact relative-leaf order/phase')
            for j in (1, 2, 3):
                Lz = np.linalg.matrix_power(LL, j) @ w
                Lx = np.linalg.matrix_power(LL, j) @ x
                V = P(x, j)
                err = norm(H(Lx, Lz) - V @ H(x, w) @ V.conj().T)
                maxQ = max(maxQ, err)
                require(err < 1e-06, 'exact arbitrary base boost')
            ct += 1
    x = np.array([0.4, -0.23])
    a = np.array([0.7, 0.2])
    b = np.array([-0.31, 0.42])
    K = lambda t: expm(1j * n * tau * A(LL @ t))

    def Dfun(t, a):
        v = LL @ t
        dv = LL @ a
        AA = A(v)
        dA = sum((c * np.exp(2j * np.pi * np.dot(k, v) / n) * (2j * np.pi * np.dot(k, dv) / n) * W[k] for k, c in co.items()))
        Kt, dK = expm_frechet(1j * n * tau * AA, 1j * n * tau * dA)
        return M.conj().T @ Kt.conj().T @ dK @ M
    logder = 0
    step = 1e-06
    derchecks = 0
    for p in (1, 2, 3):

        def Om(t, a):
            r = np.zeros((n, n), dtype=complex)
            v = t.copy()
            w = a.copy()
            Pj = eye.copy()
            for j in range(p):
                r += Pj.conj().T @ Dfun(v, w) @ Pj
                Pj = U(v) @ Pj
                v = LL @ v
                w = LL @ w
            return r
        exact = Om(x, a)
        fd = P(x, p).conj().T @ (P(x + step * a, p) - P(x - step * a, p)) / (2 * step)
        err = norm(exact - fd)
        logder = max(logder, err)
        require(err < 5e-06, 'finite product exact logarithmic derivative')
        derchecks += 1
    require(maxwrong > 0.1, 'wrong ordinary Weyl scalar not detected')
    return dict(n=n, tau=tau, relative_compositions=ct, boosts=3 * ct, max_A1_error=maxA, max_boost_error=maxQ, wrong_scalar_max_error=maxwrong, log_derivative_checks=derchecks, max_log_derivative_error=logder)
if __name__ == '__main__':
    print(json.dumps({'digits': digit_tests(), 'physical': [physical(5, 0.0002), physical(9, 0.0002), physical(5, 1e-80)], 'status': 'PASS'}, sort_keys=True))
