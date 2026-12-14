"""Exact phase and rational guards for the residual Weyl-column estimate.

All loop phases are integers modulo 2*N or N; no floating-point FFT,
finite-precision kick, or numerical asymptotic is used.  These checks
support, but do not formalize, the analytic estimates.
"""
from fractions import Fraction as Q


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def derivative_guards():
    # The elementary bounds 157/50 < pi < 22/7 are used below.
    pi_lo, pi_hi = Q(157, 50), Q(22, 7)
    for n, expected in ((2, Q(197, 1400)), (3, Q(9881, 68600))):
        ratio = (Q(1, 10) + Q(6**n + 8**n, 20)
                 + Q(1, 100) * (1 + Q(2**n, 2) + Q(6**n + 8**n, 2)
                                + Q(5**n + 9**n, 4))
                 + Q(1, 100) * (1 + 7**n + Q(6**n + 8**n, 2))) / 7**n
        require(ratio == expected < Q(1, 5), "harmonic remainder")

    require(2 * 9**4 * (2 * pi_hi)**3 < 10**8, "field C3 bound")
    # exp(x) <= 1/(1-x) for 0 <= x < 1.
    growth = 1 / (1 - Q(2 * 10**8, 10**12))
    require(growth < 2, "first variation")
    require(Q(16 * 10**8, 10**12) * growth < 1, "second variation")
    require(20 * 8 * 10**16 < 2 * 10**20, "integrated acceleration")

    # Sharper theta-theta estimate, using the 6,8 sideband combination.
    sidebands = Q(36 + 64, 20)
    other = (Q(1, 10) + Q(64 - 36, 20)
             + Q(1, 100) * (1 + 2 + 18 + 32 + Q(25 + 81, 4))
             + Q(1 + 49 + 50, 100))
    c = Q(9, 100)
    require((Q(9, 10) * 49 - sidebands) * c - other == Q(224, 1000),
            "cosine exclusion")
    arc = Q(91, 1000)
    require(arc - arc**3/6 > c, "arcsin control")
    require((pi_lo/2 - arc)/7 > Q(21, 100)
            and (pi_hi/2 + arc)/7 < Q(238, 1000), "first band")
    a = Q(21, 100)
    require(a - a**3/6 > Q(1, 5), "first-band sine")
    u = Q(119, 1000)
    require(1/(1-c) < Q(11, 10)
            and 7 * Q(11, 10) * u / (1 - u**2/2) < Q(93, 100),
            "first-band tangent product")
    require((1-c) * Q(1, 5) * Q(7, 100) > Q(1, 100), "first R prime")
    a = Q(65, 100)
    sine = Q(99, 100)
    require((3*pi_lo/2 - arc)/7 > a and sine**2 < 1-c**2,
            "other bands")
    require(7 * sine * (a**2/2 - a**4/24) > Q(138, 100)
            and Q(138, 100) - (1+c) > Q(1, 100), "other R prime")

    # The 10^-30 time range; errors below refer to G/t in q,p units.
    err = Q(10**20, 10**30)
    sin_phi = Q(2, 10**7)
    require(err < 6 * Q(224, 1000), "rescaled exclusion")
    require(err < 6 * Q(1, 100)**2 * sin_phi, "p critical point")
    require(sin_phi**2 + sine**2 < 1, "phi cosine")
    require((2*pi_hi)**2 * sin_phi + err < Q(1, 10**5),
            "mixed partial")
    require(36 * Q(1, 100)**2 * sine - err > Q(1, 300),
            "p second partial")
    require(36 * 7**3 * (Q(9, 10)*sine - Q(1, 5)) - err > 7000,
            "q second partial")
    require(Q(7000, 300) > Q(1, 10**10), "Hessian determinant")


def modular_guards():
    bare = products = conjugations = 0
    for n in (3, 5, 7, 9, 11, 15, 21, 25, 27, 49):
        h8, h2 = pow(8, -1, n), pow(2, -1, n)
        require(len({((a+3*b) % n, (4*b) % n)
                     for a in range(n) for b in range(n)}) == n*n,
                "ratio-pair relabeling")
        for x in range(n):
            for y in range(n):
                def phase(t):
                    return -h8 * (3*t*t - 2*t*y + 3*y*y)
                for b in range(n):
                    require((phase(x + 4*b) + 3*b*(x + h2*4*b)
                             - phase(x) - b*y) % n == 0,
                            "bare covariance")
                    bare += 1

        # Phases here are measured in units of 1/(2*n) turns.
        def w(k, ell, x):
            return n*k*ell + 2*k*(x + h2*ell)

        for k in range(-n, n+1):
            for ell in range(-4, 5):
                for x in (0, 1, n-1):
                    for j in range(-6, 7):
                        require((w(k, ell, x-j) - w(k, ell, x)
                                 + 2*j*k) % (2*n) == 0,
                                "X inverse conjugation")
                        conjugations += 1
                    for p in range(-5, 6):
                        for q in range(-2, 3):
                            require((w(k, ell, x) + w(p, q, x+ell)
                                     - w(k+p, ell+q, x)
                                     - (ell*p - k*q)) % (2*n) == 0,
                                    "Weyl product")
                            products += 1
    require((bare, products, conjugations) == (168148, 525690, 124254),
            "receipt counts")
    return bare, products, conjugations


if __name__ == "__main__":
    derivative_guards()
    print("Morse rational guards: pass")
    print("bare covariance, Weyl product, X conjugation:", *modular_guards())
