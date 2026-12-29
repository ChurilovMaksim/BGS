"""Finite exact regressions for the two-observer first-jet density theorem.

No numerical matrix exponential, asymptotic inference or assertion of a
finite-field version of Lindemann--Weierstrass is used.  All matrices in the
direct wire replay are in an explicitly constructed prime field containing
the Nth roots and i; the unnormalized metaplectic Fourier kernel is inverted
using its exact algebraic inverse.  The real theorem is proved separately.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from math import gcd, isqrt

TARGETS = ((1, 0), (1, 1), (-1, 0), (-1, -1))
S1 = (0, 1, -1, 6, -6, 7, -7, 8, -8)


def omega(x, y):
    return x[0]*y[1] - x[1]*y[0]


def bare(v):
    a, d = v
    return 3*a-4*d, -2*a+3*d


def res(k, K):
    return k[0] % K, k[1] % K


def phase_pair(l, K):
    k = bare(l)
    return omega((0, 1), k) % K, omega((-4, 3), k) % K


def stripe_tests():
    support = {(a, d) for a in (-1, 1) for d in S1}
    support.update((0, d) for d in range(-9, 10))
    for K in range(11, 354, 2):
        for l in TARGETS:
            pair = phase_pair(l, K)
            assert all(pair)
            assert [v for v in support if phase_pair(v, K) == pair] == [l]
    # The proof does not claim that every stripe of the score is isolated.
    assert phase_pair((1, -6), 13) == phase_pair((1, 7), 13)
    # Nor may the same four-stripe certificate be blindly extrapolated to 9.
    assert phase_pair((1, -8), 9) == phase_pair((1, 1), 9)
    assert omega(bare((1, 0)), bare((1, 1))) == 1


def bracket_tests(N):
    x, y = bare((1, 0)), bare((1, 1))
    seen = {res((s*u[0], s*u[1]), N) for s in (-1, 1) for u in (x, y)}

    def lin(a, b):
        return res((a*x[0] + b*y[0], a*x[1] + b*y[1]), N)

    def bracket(u, v):
        assert u in seen and v in seen and omega(u, v) % N
        seen.add(res((u[0]+v[0], u[1]+v[1]), N))

    for j in range(N-1):
        bracket(lin(1, 0), lin(j, 1))
    for j in range(1, N):
        for l in range(1, N):
            bracket(lin(0, 1), lin(j, l))
    for l in range(1, N):
        bracket(lin(1, l), lin(-1, 0))
    assert len(seen) == N*N-1 and (0, 0) not in seen


def factor(n):
    return [p for p in range(2, n+1)
            if n % p == 0 and all(p % q for q in range(2, isqrt(p)+1))]


def residue_field(N):
    P = 4*N+1
    while any(P % d == 0 for d in range(2, isqrt(P)+1)) or P in (2, 5):
        P += 4*N
    div = factor(P-1)
    g = next(g for g in range(2, P) if all(pow(g, (P-1)//q, P) != 1 for q in div))
    return P, pow(g, (P-1)//N, P), pow(g, (P-1)//4, P)


def direct_wire(N, K, offset):
    """Expand actual finite wire at 0 in a split prime field.

    Construct A directly from its position-space raw midpoint expression,
    not from the assumed four target Fourier coefficients.  Read out the
    derivative of the complete commutator by the product rule and compare
    its raw Weyl coefficients to the character-filter prediction.
    """
    assert 0 <= offset < N and N % K == 0
    P, root, ii = residue_field(N)
    assert ii*ii % P == P-1
    h = N//K
    half = pow(2, -1, N)
    i8 = pow(8, -1, N)
    Z = tuple(range(N))
    def e(t):
        return pow(root, t % N, P)
    def fnum(a, b):
        return a*pow(b, -1, P) % P
    def cos(t):
        return fnum(e(t)+e(-t), 2)
    def sin(t):
        return fnum(e(t)-e(-t), 2*ii)
    def amp(t):
        return (1-cos(7*t))*(1+cos(t)) % P
    def mat(f):
        return [[f(x, y) % P for y in Z] for x in Z]
    def prod(X, Y):
        yt = list(zip(*Y))
        return [[sum(a*b for a, b in zip(row, col)) % P for col in yt] for row in X]
    def plus(X, Y, sign=1):
        return mat(lambda x, y: X[x][y]+sign*Y[x][y])
    def scal(a, X):
        return mat(lambda x, y: a*X[x][y])
    def weyl(a, d):
        return mat(lambda x, y: e(d*(x+a*half)) if y == (x+a)%N else 0)
    # Literal unrephased raw Jacobi wire.  det normalization of M cancels.
    def kick(x, y):
        a = (y-x) % N
        if a == 0:
            return cos(7*x) + fnum(amp(x), 10) + fnum(amp(x)*sin(x), 100) - fnum(1, 10)
        if a in (1, N-1):
            s = 1 if a == 1 else -1
            return fnum(amp(x+s*half)*(-3-s*4*ii), 1000)
        return 0
    A = mat(kick)
    def mexp(x, y):
        return -i8*(3*x*x-2*x*y+3*y*y)
    # P0=M Z^b up to an overall scalar.  Write the inverse explicitly.
    P0 = mat(lambda x, y: e(mexp(x, y)+offset*y))
    P1 = mat(lambda x, y: fnum(e(-mexp(y, x)-offset*x), N))
    I = weyl(0, 0)
    assert prod(P0, P1) == I == prod(P1, P0)
    D, Di = weyl(0, h), weyl(0, -h)
    B = prod(P1, prod(D, P0)); Bi = prod(P1, prod(Di, P0))
    Abar = prod(P1, prod(A, P0))
    # Derivative in the complex algebraic variable v=is:
    # E=P1 exp(-v A) D exp(v A) P0.
    Eprime = prod(P1, prod(plus(prod(D, A), prod(A, D), -1), P0))
    Einvprime = scal(-1, prod(Bi, prod(Eprime, Bi)))
    zeta = e(h*h*4)
    C0 = prod(D, prod(B, prod(Di, Bi)))
    assert C0 == scal(zeta, I)
    J = scal(pow(zeta, -1, P), plus(prod(D, prod(Eprime, prod(Di, Bi))),
                                       prod(D, prod(B, prod(Di, Einvprime)))))
    DB = plus(prod(B, prod(Abar, Bi)), Abar, -1)
    assert J == plus(prod(D, prod(DB, Di)), DB, -1)

    def coeff(X, k):
        a, d = k
        return fnum(sum(e(-d*(x+half*a))*X[x][(x+a)%N] for x in Z), N)
    def ad_char(a, d):
        return omega((0, 1), (a, d)) % K, omega((-4, 3), (a, d)) % K
    survivors = {l: [] for l in TARGETS}
    for a in Z:
        for d in Z:
            b = coeff(J, (a, d))
            b1 = coeff(Abar, (a, d))
            u, v = ad_char(a, d)
            assert b == (e(h*u)-1)*(e(h*v)-1)*b1 % P
            if b:
                for l in TARGETS:
                    if (u, v) == phase_pair(l, K):
                        survivors[l].append((a, d))
    assert all(vs == [res(bare(l), N)] for l, vs in survivors.items())
    print(f"raw-wire dual-number F_{P}; N={N} K={K} offset={offset}: 4 targets isolated")


def boundary_tests():
    # If K^2|N the bare density claim would be false: projective commutator is one,
    # and precisely one (u,v') has zero total label in the trace projector expansion.
    for K in (11, 13, 21, 41):
        N = 3*K*K; h = N//K
        assert (4*h*h)%N == 0
        assert [(a,b) for a in range(K) for b in range(K)
                if (-4*h*b)%N == 0 and (h*a+3*h*b)%N == 0] == [(0,0)]
        assert N//(K*K) == 3 and gcd(4,K) == 1


def main():
    stripe_tests(); boundary_tests()
    dims = (11,13,15,21,33,41,55,77,121,123,169)
    for N in dims:
        bracket_tests(N)
    for case in ((11,11,0), (21,21,0), (33,11,2), (39,13,1), (41,41,0)):
        direct_wire(*case)
    print(f"PASS: 172 odd-alphabet filter tests; {len(dims)} complete Lie-label closures; "
          "5 exact raw wire replays; bare commuting and stripe-alias guards.")
    print("Scope: finite algebraic kernels only, not density, a uniform N-gap or BGS.")


if __name__ == "__main__":
    main()
