if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys, argparse, json, numpy as np, mpmath as mp
from scipy.linalg import expm
from verify_native_signed_difference_level_coproduct import bare, symbol, weyl
mp.mp.dps = 100
L = mp.matrix([[3, -4], [-2, 3]])
lam = 3 + 2 * mp.sqrt(2)
rho = 1 / lam
Ps = (lam * mp.eye(2) - L) / (lam - rho)
Pu = mp.eye(2) - Ps
TAU = 0.002

def require(c, m):
    if not c:
        raise RuntimeError(m)

def norm(a):
    return float(np.linalg.norm(a))

def mpnorm(a):
    return float(mp.norm(a))

def deck(z):
    return tuple((int(mp.nint(t)) for t in z))

def make_root(m, r):
    J = m // 2
    D = L ** m - mp.eye(2)
    B = D * L ** (-J)
    v = B * mp.matrix(r)
    z = mp.matrix([mp.nint(t) for t in v])
    i = B ** (-1) * z
    z -= B * mp.matrix([mp.floor(k) for k in i])
    i = B ** (-1) * z
    require(all((-mp.mpf('1e-70') <= k < 1 + mp.mpf('1e-70') for k in i)), 'bad balanced root coset')
    return (z, D ** (-1) * z)

def check(n, m, r, bad):
    M = bare(n)
    co = symbol()
    W = {k: weyl(n, *k).toarray() for k in co}

    def U(x):
        y = L * x
        v = np.array([float(mp.fmod(t, n)) for t in y])
        A = sum((c * np.exp(2j * np.pi * np.dot(k, v) / n) * W[k] for k, c in co.items()))
        return expm(1j * n * TAU * A) @ M
    U0 = U(mp.matrix([0, 0]))
    I = np.eye(n, dtype=complex)
    tr = lambda a: np.trace(a) / n

    def G(z):
        a, b = deck(z)
        u = -b
        l = a
        uu = u % n
        ll = l % n
        sg = (-1) ** ((u * l - uu * ll) // n)
        return sg * weyl(n, uu, ll).toarray()

    def P(x, p):
        if p < 0:
            return P(L ** p * x, -p).conj().T
        a = I.copy()
        v = x.copy()
        for _ in range(p):
            a = U(v) @ a
            v = L * v
        return a

    def Sm(x, y, p=22):
        return P(y, p).conj().T @ P(x, p)

    def Tm(x, y, p=22):
        return P(y, -p).conj().T @ P(x, -p)
    z, x = make_root(m, r)
    xs = Ps * x
    xu = Pu * x
    J = m // 2
    a = L ** J * xs
    b = L ** J * xu
    c = a + b
    e = L ** m * x
    eu = L ** m * xu
    s = Ps * z
    u = -Pu * z
    O = mp.matrix([0, 0])
    require(mpnorm(a) + mpnorm(b) < 100, 'balanced midpoint not bounded')
    Wmid = Tm(b, O) @ Sm(c, b) @ Tm(c, a).conj().T @ Sm(a, O).conj().T
    if bad == 'midpoint':
        Wmid = I
    full = Sm(e, eu).conj().T @ Tm(eu, O).conj().T @ np.linalg.matrix_power(U0, m - J) @ Wmid @ np.linalg.matrix_power(U0, J) @ Sm(xs, O) @ Tm(x, xs)
    actual = P(x, m)
    err = norm(actual - full)
    require(err < 5e-08, 'false exact leaf midpoint factorization')
    Hneg = Sm(-s, O) @ G(-z) @ Tm(-u, O).conj().T
    V = G(-z) @ actual
    retain = tr(np.linalg.matrix_power(U0, m - J) @ Wmid @ np.linalg.matrix_power(U0, J) @ Hneg)
    omit = tr(np.linalg.matrix_power(U0, m) @ Hneg)
    ep = abs(tr(V) - retain)
    em = abs(tr(V) - omit)
    bound = 1000 * TAU * float(lam ** (-m)) * mpnorm(z) + 1e-08
    require(ep < bound, 'false balanced endpoint exponential bound')
    return dict(n=n, m=m, z=list(deck(z)), midpoint_size=mpnorm(a) + mpnorm(b), factorization_error=err, endpoint_trace_error=ep, endpoint_conservative_bound=bound, midpoint_norm=norm(Wmid - I), trace_without_midpoint_error=em)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--bad', choices=['midpoint'], default='')
    a = p.parse_args()
    cases = [(5, 6, (0.23, 0.41)), (5, 10, (0.63, 0.18)), (7, 14, (0.31, 0.27)), (11, 10, (0.63, 0.18)), (17, 10, (0.63, 0.18))] if not a.bad else [(5, 6, (0.23, 0.41))]
    out = [check(n, m, r, a.bad) for n, m, r in cases]
    if a.bad:
        raise RuntimeError('negative midpoint control did not fail as intended')
    print(json.dumps(dict(tau_nonliteral=TAU, cases=out), indent=2))
