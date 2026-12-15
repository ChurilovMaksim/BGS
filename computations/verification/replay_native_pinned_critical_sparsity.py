#!/usr/bin/env python3
"""Finite checks for pinned critical position anti-sparsity.

Exact modular phases certify the bare comb in the stated odd squares.
Exact Gaussian-integer modes give the shifted Hessian, and integer
matrices and polynomials check the deck and positive shear multipliers.
The literal nonzero kick is tested separately by multiprecision arithmetic.
Neither the finite quasimode defects nor the bare resonance are a test
of the asymptotic anti-sparsity conclusion. No trace-law estimate.
"""
from fractions import Fraction as Q
from math import comb, gcd

import mpmath as mp


def require(ok, *context):
    if not ok:
        raise ArithmeticError(context)


def phase(x, y, inv8):
    return -inv8 * (3*x*x - 2*x*y + 3*y*y)


def exact_combs():
    # N=g^2, psi(gj)=1/sqrt(g). The y^2 phase vanishes modulo N.
    # After the x-only phase, the comb sum has ratio e_N(inv4*x*g).
    # Its g-th power is one and its order is g/gcd(x,g). Off support
    # the complete geometric sum vanishes, also for composite g. On
    # support the constant phase is trivial and g/sqrt(N)=1.
    rows = phases = 0
    for g in range(3, 50, 2):
        n = g*g
        inv8, inv4 = pow(8, -1, n), pow(4, -1, n)
        for x in range(n):
            start = phase(x, 0, inv8)
            step = x*g*inv4
            order = n // gcd(step, n)
            require(order == g // gcd(x, g) and g % order == 0,
                    "character order", g, x)
            require((order == 1) == (x % g == 0), "support", g, x)
            if order == 1:
                require(start % n == 0, "fixed phase", g, x)
            for j in range(g):
                require((phase(x, j*g, inv8) - start - j*step) % n == 0,
                        "comb progression", g, x, j)
                phases += 1
            rows += 1
    print("exact bare: odd g=3..49; rows", rows, "modular phases", phases)


def modes():
    # Keys (l,k) are momentum and position frequencies. Values are
    # Gaussian integers divided by 4000, before the ordinary-half shift.
    # r=(1-cos(7 theta))(1+cos(theta)); the factors below produce 4r.
    out = {}

    def add(l, k, a, b):
        re, im = out.get((l, k), (0, 0))
        out[l, k] = re+a, im+b

    for j, a in ((-7, -1), (0, 2), (7, -1)):
        for k, b in ((-1, 1), (0, 2), (1, 1)):
            for l, h, re, im in ((0, 0, 100, 0), (0, 1, 0, -5),
                                 (0, -1, 0, 5), (1, 0, -3, -4),
                                 (-1, 0, -3, 4)):
                add(l, j+k+h, a*b*re, a*b*im)
    add(0, 7, 2000, 0)
    add(0, -7, 2000, 0)
    add(0, 0, -400, 0)
    out = {k: v for k, v in out.items() if v != (0, 0)}
    require(len(out) == 32 and (0, 0) not in out, "mode count")
    for (l, k), (a, b) in out.items():
        require(out[-l, -k] == (a, -b), "Hermitian symbol", l, k)
    return out


def hessians(coeff):
    # At (q,p)=(e/2,0), use (-1)^(kl) to pass from the modular
    # midpoint to the ordinary one. Derivatives use angles 2pi q,2pi p.
    result = []
    for e in (0, 1):
        # L(e/2,0)-(e/2,0)=(e,-e) on the lift.
        require((3*e-e, -2*e) == (2*e, -2*e), "fixed torus point")
        jet = []
        for u, v in ((1, 0), (0, 1), (1, 1), (0, 2), (2, 0)):
            re = im = 0
            for (l, k), (a, b) in coeff.items():
                sign = -1 if (k*(l+e)) % 2 else 1
                scale = sign * k**u * l**v
                re += scale*a
                im += scale*b
            re, im = (-im, re) if u+v == 1 else (-re, -im)
            require(im == 0, "real derivative", e, u, v)
            jet.append(Q(re, 4000))
        require(jet[:4] == [0]*4, "gradient and momentum Hessian", e)
        result.append(jet[4])
    require(result == [Q(-9803, 250), Q(12153, 250)], "curvatures", result)
    print("exact shifted angular Hessians:", *(str(h) for h in result))
    return result


def deck_and_shear(curv, tau):
    # For T=2+t the (1,2) multiplier is F_j(T), with F_0=0,
    # F_1=1, F_(j+1)=T F_j-F_(j-1). The positive coefficient formula
    # F_j(2+t)=sum_k binom(j+k,2k+1)t^k gives strict increase for
    # j>=2 and t>0. Verify coefficients independently by recurrence.
    # T=6-8 pi tau h. The rational bounds 3<pi<4 suffice for ordering.
    require(6-8*4*Q(1, 10**80)*curv[1] > 2 and curv[0] < 0 < curv[1],
            "strict hyperbolicity and ordering")
    matrices = []
    for h in curv:
        shear = 2*mp.pi*tau*h.numerator/h.denominator
        matrices.append(mp.matrix([[1, 0], [shear, 1]]) *
                        mp.matrix([[3, -4], [-2, 3]]))
    powers = [mp.eye(2), mp.eye(2)]
    a, b, c, d = 1, 0, 0, 1
    prev, poly = [], [1]
    for j in range(1, 65):
        # S^j (momentum reflected). The two input deck shifts are
        # (0,1) and (b,-a), mapping to (b,a) and (0,-1).
        a, b, c, d = 3*a+2*b, 4*a+3*b, 3*c+2*d, 4*c+3*d
        require(a == d and a*d-b*c == 1 and b > 0, "deck matrix", j)
        for (x, y), target in (((0, 1), (b, a)), ((b, -a), (0, -1))):
            for _ in range(j):
                x, y = 3*x+4*y, 2*x+3*y
            require((x, y) == target, "two period shifts", j)
        require(poly == [comb(j+k, 2*k+1) for k in range(j)],
                "multiplier coefficients", j)
        require(4*sum(p*4**k for k, p in enumerate(poly)) == b, "bare entry", j)
        values = []
        for i, mat in enumerate(matrices):
            powers[i] = powers[i]*mat
            val = -powers[i][0, 1]/4
            t = mat[0, 0] + mat[1, 1] - 2
            expected = mp.polyval(poly[::-1], t)
            require(abs(val-expected) < mp.mpf("1e-195")*expected,
                    "numerical shear recurrence", j, i)
            values.append(val)
        if j >= 2:
            gap = (values[0]-values[1])/tau
            lower = 8*3*(curv[1]-curv[0])*comb(j+1, 3)
            require(gap*lower.denominator > lower.numerator,
                    "positive multiplier gap", j)
            if j in (2, 4, 64):
                print("j", j, "shear multiplier gap/tau", mp.nstr(gap, 15))
        nxt = [0]*(j+1)
        for k, p in enumerate(poly):
            nxt[k] += 2*p
            nxt[k+1] += p
        for k, p in enumerate(prev):
            nxt[k] -= p
        prev, poly = poly, nxt
    print("exact deck shifts and multiplier polynomials: j=1..64")


def native_matrices(g, coeff):
    # Reconstruct the Hermitian generator by modular Weyl synthesis,
    # rather than exponentiating a continuum symbol sampled at sites.
    n = g*g
    root = [mp.exp(2*mp.pi*mp.j*k/n) for k in range(n)]
    inv8, inv2 = pow(8, -1, n), pow(2, -1, n)
    bare, gen = mp.matrix(n), mp.matrix(n)
    for x in range(n):
        for y in range(n):
            bare[x, y] = root[phase(x, y, inv8) % n]/g
        for (l, k), (a, b) in coeff.items():
            gen[x, (x+l) % n] += mp.mpc(a, b)*root[k*(x+inv2*l) % n]/4000
    require(mp.norm(gen-gen.H) < mp.mpf("1e-200"), "generator", n)
    return bare, gen


def physical_comb(g, coeff, tau):
    n = g*g
    psi = mp.matrix([int(x % g == 0)/mp.sqrt(g) for x in range(n)])
    bare, gen = native_matrices(g, coeff)
    inp = bare*psi
    require(mp.norm(inp-psi) < mp.mpf("1e-200"), "bare comb", n)
    eta = n*tau
    out = mp.expm(mp.j*eta*gen)*inp
    # Direct residual, not sqrt(2-2|overlap|), avoids subtracting
    # near-unit squared norms. The minimizing unit scalar is retained.
    overlap = (psi.H*out)[0]
    defect = mp.norm(out-(overlap/abs(overlap))*psi)
    leakage = mp.norm([out[x] for x in range(n) if x % g])
    tangent = gen*psi
    tangent -= (psi.H*tangent)[0]*psi
    require(0 < leakage <= defect < 2*eta, "literal comb defect", n)
    require(abs(defect/eta-mp.norm(tangent)) < mp.mpf("1e-112"),
            "projective first variation", n)
    require(abs(mp.norm(out)-1) < mp.mpf("1e-195"), "unitarity on comb", n)
    print("N", n, "literal min phase defect", mp.nstr(defect, 15),
          "off-comb norm", mp.nstr(leakage, 15))


def main():
    mp.mp.dps = 210
    tau = mp.mpf("1e-80")
    exact_combs()
    coeff = modes()
    deck_and_shear(hessians(coeff), tau)
    print("numerical native kick: tau=1e-80; decimal precision", mp.mp.dps)
    for g in (3, 5, 7):
        physical_comb(g, coeff, tau)
    print("PASS: finite arithmetic and diagnostics only; no asymptotic inference.")


if __name__ == "__main__":
    main()
