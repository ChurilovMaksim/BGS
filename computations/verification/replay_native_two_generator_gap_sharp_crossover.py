"""Exact finite checks for the weak-kick / finite-size gap crossover.

No floating-point extrapolation or numerical lower bound on the gap.
The sharp asymptotic and its constants are not certified by these tests.
All tests active under -OO.  Standard library only.
"""
from collections import Counter
from itertools import product
from math import gcd


Q = 151
W = (156, 187)
B = 16*Q**2


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def add(k, l):
    return k[0]+l[0], k[1]+l[1]


def neg(k):
    return -k[0], -k[1]


def bracket(k, l):
    return k[1]*l[0]-k[0]*l[1]


def char(w, k):
    return w[0]*k[0]-w[1]*k[1]


def S(k):
    x, y = k
    return 3*x+4*y, 2*x+3*y


def T(k):
    x, y = k
    return 3*x+2*y, 4*x+3*y


def Ti(k):
    x, y = k
    return 3*x-2*y, -4*x+3*y


def center(k, n):
    return tuple((x+n//2) % n - n//2 for x in k)


def norm(k):
    return max(abs(k[0]), abs(k[1]))


def path_and_grid(c):
    # The upper-bound path has no wrap and its tame detector phase is one.
    for j in range(8, 90):
        n = 7**j
        v = tuple(x*pow(Q, -1, n) % n for x in W)
        k = Q, 0
        seen = set()
        while 6**(2*len(seen)) <= n:
            check(k not in seen and k != (0, 0) and center(k, n) == k, "path")
            check(k[0]%Q == k[1]%Q == 0, "root filter")
            check((char(v, k)-char(W, k)//Q) % n == 0, "remaining phase")
            seen.add(k)
            k = T(k)
            c["unwrapped_path_labels"] += 1
    w1, w2 = S(W), S(S(W))
    check(w1 == (1216, 873), "raw covariance")
    check(W[1]*w1[0]-W[0]*w1[1] == 4*Q**2, "detector determinant")
    for n in (3, 5, 7, 9, 15, 21, 25, 27, 35, 49, 81, 125, 343):
        check(gcd(B, n) == 1, "grid coprimality")
        for k in product(range(n), repeat=2):
            x, y, z = (char(w, k) for w in (W, w1, w2))
            check(x+z == 6*y and char(w1, T(k)) == x, "bare recurrence")
            check((x%n == y%n == z%n) == (k == (0, 0)), "common phase")
            r = center((B*k[0], B*k[1]), n)
            check(norm(r) >= 1 or k == (0, 0), "grid separation")
            c["grid_labels"] += 1
    # r = centered B*k modulo N, so the grid distance in max norm
    # is |r|_infinity/(B*N). Check exact linear recursion for all
    # states in small rational neighborhoods in both directions.
    n = 7**5
    R = n//100
    inv = pow(B, -1, n)
    for r in product(range(-R, R+1), repeat=2):
        k = center((inv*r[0], inv*r[1]), n)
        for A in (T, Ti):
            y = A(k)
            rr = center((B*y[0], B*y[1]), n)
            check(rr == A(r), "unique short lift")
            c["grid_lift_steps"] += 1


def reduce_weyl(k, n):
    # W_{r+Na} = (-1)^(a_q*r_p+a_p*r_q+N*a_q*a_p) W_r.
    r = center(k, n)
    a, b = (k[0]-r[0])//n, (k[1]-r[1])//n
    return r, (-1)**((a*r[1]+b*r[0]+n*a*b) % 2)


def bump(k, n):
    # Arbitrary periodic coefficient; the identities are linear in b.
    x, y = center(k, n)
    return 2*x*x-3*y+1


def accum(p, j, v, n):
    # z=e(1/(2N)), so z^N=-1. No need to impose any more relations.
    a, b = divmod(j, n)
    p[b] += (-1)**(a % 2)*v


def word(k, n, u, factors, reduce_each):
    # Execute rightmost factor first; "A" means left W_-u after b.
    # A shift l denotes D_l/(iN). The coefficients are Laurent polynomials.
    terms = [(0, 1)]
    for l in factors:
        if l == "A":
            amp = bump(k, n)
            terms = [(j-bracket(u, k), v*amp) for j, v in terms]
            k = add(k, neg(u))
        else:
            terms = [(j+s*bracket(l, k), s*v)
                     for j, v in terms for s in (-1, 1)]
            k = add(k, l)
        if reduce_each:
            k, sign = reduce_weyl(k, n)
            terms = [(j, sign*v) for j, v in terms]
    k, sign = reduce_weyl(k, n)
    p = Counter()
    for j, v in terms:
        accum(p, j, sign*v, n)
    return k, {j:v for j,v in p.items() if v}


def seam_checks(c):
    for n in (3, 5, 7, 9, 13, 17, 23, 31, 49):
        L = range(-n//2+1, n//2+1)
        for k in product(L, repeat=2):
            for u in ((1, 0), (0, 1), (1, 1)):
                k1, p1 = word(k, n, u, (u, "A"), True)
                k2, p2 = word(k, n, u, ("A", u), True)
                check(k1 == k2 == k, "diagonal")
                p = Counter(p1)
                p.subtract(p2)
                b = bump(add(k, u), n)-bump(k, n)
                accum(p, 0, -b, n)
                accum(p, -2*bracket(u, k), b, n)
                check(not any(p.values()), "exact C9 sign")
                c["diagonal_polynomials"] += 1
                if norm(k) != n//2:
                    continue
                for l, m in (((9, 0), (-8, 1)), ((-7, 1), (8, -1))):
                    for op in ((m,l,"A"), (m,"A",l), (l,"A",m), ("A",l,m)):
                        check(word(k,n,u,op,True) == word(k,n,u,op,False),
                              "double commutator seam")
                        c["seam_words"] += 1


def angular_checks(c):
    # For T's expanding and contracting coordinates,
    # p=1/2+sqrt(2)*x*y/(2*x*x+y*y), so p(1-p) is rational.
    for k in product(range(-180, 181), repeat=2):
        x, y = k
        if not (x or y):
            continue
        X, Y = T(k)
        d, D = 2*x*x+y*y, 2*X*X+Y*Y
        a = 2*x*x-y*y
        check(d*d-8*x*x*y*y == a*a, "p(1-p)")
        check(X*Y*d-x*y*D == 6*a*a, "projective drift")
        check(D <= 34*d and a != 0, "uniform angular lower bound")
        check(Ti((X,Y)) == k, "two-sided transport")
        c["projective_drift"] += 1
        if 100*abs(a) > d:
            continue
        check(x*y*X*Y > 0, "constant cone mark")
        small, large = x*x+y*y, X*X+Y*Y
        if x*y < 0:
            small, large = large, small
        check(4*small <= large, "signed log gain")
        check(y*y > x*x and y != 0, "e1 transversality")
        check(x*y-y*(x+1) == -y, "angular increment")
        c["cone_drift"] += 1


if __name__ == "__main__":
    counts = Counter()
    path_and_grid(counts)
    seam_checks(counts)
    angular_checks(counts)
    print("PASS", dict(sorted(counts.items())))
