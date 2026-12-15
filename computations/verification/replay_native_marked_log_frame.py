"""Finite guards for BGS-TRACE-749. Run with Python 3, no inputs.

Exact integers and fractions: the 32 ordinary-half coefficients of TRACE-106
(5), two stable directions, scalar margins, all raw labels at N=3,5,7,9,15
and bare exponents of either sign through 6. No numerical unitaries, packet
propagation, limiting frame, microscopic occupancy or BGS test.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import isqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def fourier():
    # Multiply 1-cos(7 theta) by 1+cos(theta); R is four times its symbol.
    R = {}
    for u, x in [(-7, -1), (0, 2), (7, -1)]:
        for v, y in [(-1, 1), (0, 2), (1, 1)]:
            R[u+v] = R.get(u+v, 0) + x*y
    g = {}
    for k in range(-9, 10):
        # Real and imaginary parts in units 1/4000. The vertical factor
        # uses R(q+1/2), not R(q), and exp(i alpha) = (-3+4i)/5.
        r = R.get(k, 0)
        g[k, 0] = (2000*(abs(k) == 7) + 100*r - 400*(k == 0),
                   5*(R.get(k+1, 0) - R.get(k-1, 0)))
        shifted = -r if k % 2 else r
        for p in (-1, 1):
            g[k, p] = (-3*shifted, -4*p*shifted)
    g = {v: c for v, c in g.items() if c != (0, 0)}
    check(len(g) == 32 and (0, 0) not in g, "support")
    check(g[1, 0] == (200, -20) and g[0, 1] == (-12, -16), "phase signs")
    check(g[7, 0] == g[-7, 0] == (1800, 0), "dominant pair")
    check(F(201, 20)**2 > 101, "sqrt 101 upper")
    rational = radical = 0
    rest = {}
    for (k, p), (x, y) in g.items():
        check(g[-k, -p] == (x, -y) and abs(k)+abs(p) <= 9, "real, degree")
        if abs(k) == 7 and p == 0:
            continue
        d = x*x+y*y
        if isqrt(d)**2 == d:
            rational += isqrt(d)
            rest[k, p] = F(isqrt(d), 4000)
        else:
            c = isqrt(d//101)
            check(101*c*c == d, "nonintegral coefficient modulus")
            radical += c
            rest[k, p] = F(201*c, 20*4000)
    # Strictness comes from the positive radical contribution.
    check((rational, radical) == (200, 80), "nonmain absolute sum")
    check(sum(rest.values()) == F(251, 1000), "nonmain upper envelope")
    return rest


def slope_margins(rest):
    tau, err = F(1, 10**80), F(1, 10**18)
    lo, hi = F(5828, 1000), F(5829, 1000)
    check((lo-3)**2 < 8 < (hi-3)**2 and hi**2+1 < 35, "lambda, bracket")
    check(6**3 < 15**2 and 15+36*10**11*tau+F(1, 1000) < lo**2,
          "Holder iteration budget")
    check((1+10**14*tau)/lo**2 < F(31, 1000), "continuous contraction")
    check(10**20*F(1, 10**40)+(10**34+10**24)*tau < err, "scaled jet error")
    # The two exponents use |v.e_s|^2 and |v.e_s|^2 |v.e_i|; i=s,u.
    roots = (F(707, 1000), F(708, 1000))
    check(roots[0]**2 < F(1, 2) < roots[1]**2, "inverse sqrt 2")
    value, derivative = F(9, 10)*7**2, F(9, 10)*7**3
    for sign in (-1, 1):
        stable = {v: max(abs(v[0]+sign*v[1]*t) for t in roots) for v in rest}
        unstable = {v: max(abs(v[0]-sign*v[1]*t) for t in roots) for v in rest}
        check(max(stable.values()) <= 9 and max(unstable.values()) <= 9,
              "directional support")
        check(sum(rest[v]*stable[v]**2 for v in rest) <= F(251, 1000)*9**2,
              "directional quadratic bound")
        for direction in (stable, unstable):
            check(sum(rest[v]*stable[v]**2*direction[v] for v in rest)
                  <= F(251, 1000)*9**3, "directional cubic bound")
    e2, e3 = (F(251, 1000)*9**d + err for d in (2, 3))
    check(value+e2 < 65 and derivative+e3 < 500, "unshifted bounds")
    tail2, tail3 = 65/(lo**2-1), 500/(lo**3-1)
    check(tail2 < 2 and tail3 < F(26, 10) and tail3+500/(lo-1) < 107,
          "slope and both derivatives")
    check(e2+tail2 < F(224, 10) and e3+tail3 < 186, "geometric tails")
    check(F(224, 10)+1 < value*F(54, 100) and F(54, 100)**2+F(84, 100)**2 < 1
          and derivative*F(84, 100)-186 > 70, "unshifted crossing")
    check(e2+4 < F(244, 10) and e3+2*F(26, 10) < 189, "translated tails")
    check(9*107 < 1000 and F(26, 10)+9*107*tau < 3, "transport derivative")
    check(35*1000 + 70*10**15 < 10**18 and F(6, 25) < 1, "ratio derivative")
    check(F(105, 125)+10**18*tau*F(6, 25) < 1, "largest lag correction")
    cosine, sine = F(65, 100), F(3, 4)
    check(F(244, 10)+F(70, 25)+1 < value*cosine, "strip inclusion")
    check(cosine**2+sine**2 < 1 and (derivative*sine-189)/hi-1 > 6,
          "uniform simple crossing")


def exponents():
    # e > 1+1+1/2; bound log 36, log 216, log 8 and log lambda above.
    check(all(F(5, 2)**c > b for b, c in ((36, 4), (216, 6), (8, 3), (6, 2))),
          "logarithm bounds")
    j, t, rho = F(1, 250), F(1, 10), F(7, 20)
    errors = (2*t-rho+2*j*4, 2*t-1+2*j*6, rho-F(1, 2)+2*j*3)
    check(max(errors) < -t, "boxes, mesh and overlap")
    check(2*F(4, 100) < F(1, 12) < t and F(1, 12)+2*j < 1,
          "simultaneous frame powers")
    return [str(x) for x in errors]


def modular():
    products = kernels = reversals = fixed_counts = 0
    for n in (3, 5, 7, 9, 15):
        half, eighth = pow(2, -1, n), pow(8, -1, n)
        labels = list(product(range(n), repeat=2))

        def phase(x, y):
            return -eighth*(3*x*x-2*x*y+3*y*y)

        def T(k, l, a):
            s = 1 if a > 0 else -1
            for _ in range(abs(a)):
                k, l = (3*k+2*s*l) % n, (4*s*k+3*l) % n
            return k % n, l % n

        for k, l in labels:
            u, v = T(k, l, 1)
            for x, y in labels:
                # The input site of M is y-l, not y+l.
                left = phase(x, y-l)+k*(y-l+half*l)
                right = phase(x+v, y)+u*(x+half*v)
                check((left-right) % n == 0, "M D_v = D_(Tv) M")
                kernels += 1
                for z in range(n):
                    lhs = k*(z+half*l)+x*(z+l+half*y)
                    rhs = (k+x)*(z+half*(l+y))+half*(l*x-k*y)
                    check((lhs-rhs) % n == 0, "raw modular half product")
                    products += 1
        for a in range(-6, 7):
            if a == 0:
                continue
            fixed = 0
            for k, l in labels:
                u, v = T(-k, -l, -a)  # label in (D_(k,l) M^a)^*
                check(T(u, v, a) == (-k % n, -l % n), "adjoint cancellation")
                check(T(u, v, 1) == T(-k, -l, 1-a), "reverse bare chart")
                reversals += 1
                fixed += T(k, l, a) == (k, l)
            # tr(T^h) solves the integral recurrence in either orientation.
            t0, t1 = 2, 6
            for _ in range(abs(a)):
                t0, t1 = t1, 6*t1-t0
            check(1 <= fixed <= t0-2, "zero-lag kernel versus determinant")
            fixed_counts += 1
    counts = [products, kernels, reversals, fixed_counts]
    check(counts == [838599, 60293, 4668, 60], "modular coverage")
    return counts


if __name__ == "__main__":
    coefficients = fourier()
    slope_margins(coefficients)
    print(json.dumps({"nonmain_modes": len(coefficients), "orientations": 2,
                      "error_exponents": exponents(),
                      "products_kernels_reversals_fix": modular()}, sort_keys=True))
