#!/usr/bin/env python3
"""Exact finite controls for H1-H8. No inference of analytic or limiting bounds."""
from collections import Counter
from itertools import product


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def add(v, w):
    return v[0] + w[0], v[1] + w[1]


def neg(v):
    return -v[0], -v[1]


def sigma(v, w):
    return v[0] * w[1] - v[1] * w[0]


def T(v, k=1):
    for _ in range(k):
        v = 3*v[0] + 2*v[1], 4*v[0] + 3*v[1]
    return v


def word(factors):
    """Ordinary W_v M^j product with exponent in turns divided by 2N."""
    v = (0, 0)
    j = phase = 0
    for b, power in factors:
        w = T(b, j)
        phase -= sigma(v, w)
        v = add(v, w)
        j += power
        require(j >= 0, "chosen cyclic cut")
    return v, j, phase


def check_word(n):
    count = 0
    zero = (0, 0)
    for i, j, k, l in product(range(n), repeat=4):
        # Nonprincipal lifts on both sides, with an additional common shift.
        x = i+n, j-2*n
        y = k-n, l+n
        for r in (1, 2, 5):
            h, a, b, c = (i-l, j+k), (i+k, l-1), (j-2, k-l), (2*i-l, j+1)
            # Original trace after rotating to the last j-1 positive flights:
            # H M^(r-1) W_y A M W_-y W_x M^-1 B W_-x C M.
            # A, B, C are independent Weyl terms of K, K^-1, K.
            lhs = word(((h,r-1), (y,0), (a,1), (neg(y),0), (x,0),
                        (zero,-1), (b,0), (neg(x),0), (c,1)))
            t = T(add(x,neg(y)))
            d = add(add(y,t),neg(x))
            mid = word(((h,r-1), (y,0), (a,0), (t,0),
                        (b,0), (neg(x),0), (c,1)))
            rhs = word(((h,r-1), (d,0), (a,0), (b,0), (c,1)))
            scalar = sigma(y,x) - sigma(y,t) + sigma(add(y,t),x)
            translate = -2*sigma(add(x,neg(t)),a) - 2*sigma(x,b)
            require(lhs[:2] == mid[:2] == rhs[:2], "H4 integer unwrapped labels")
            require(lhs[2] == mid[2]+sigma(y,x) == rhs[2]+scalar+translate,
                    "H4 exact ordinary half-shift phases")
            # The conjugation carrier has Fourier sign +sigma(x,v) in F_m.
            v = h
            conjugate = word(((x,0), (v,0), (neg(x),0)))
            require(conjugate == (v,0,-2*sigma(x,v)), "adjoint carrier")
            require((conjugate[2]+2*((-x[1])*v[0]+x[0]*v[1]))%(2*n) == 0,
                    "symplectic quarter turn")
            count += 1
    return count


def check_dual(a, b, L):
    """H=L diag(a,b), det L=+-1. Exact dual rectangular tent test.

    The summable model psi=sinc^2 tensor sinc^2 has Fourier tent factors.
    Periodizing in L^-1 coordinates gives the product of two normalized
    squared Dirichlet sums, lengths b,a, by the sine quotient. Thus the
    finite Fourier coefficients are difference counts divided by N^2.
    Compare with N^-1 times the periodized Fourier tents at H^t k/N.
    Only finite normalization and support, not smooth estimates, are tested.
    """
    n = a*b
    r, s, t, u = L
    det = r*u-s*t
    require(abs(det)==1, "unimodular shear")
    # H=[[ra,sb],[ta,ub]], N H^-t=det*[[ub,-ta],[-sb,ra]].
    H = ((r*a,s*b),(t*a,u*b))
    D = ((det*u*b,-det*t*a),(-det*s*b,det*r*a))
    require(sum(x*x for row in H for x in row) ==
            sum(x*x for row in D for x in row), "dual Frobenius")
    for i,j in product(range(2),repeat=2):
        require(sum(H[z][i]*D[z][j] for z in range(2)) == n*(i==j),
                "H^t dual matrix")
    grid = list(product(range(b),range(a)))
    def label(i,j):
        return (det*(u*i-t*j)%n,det*(-s*i+r*j)%n)
    counts = Counter(label(i-k,j-l) for i,j in grid for k,l in grid)
    require(sum(counts.values())==n*n, "N^2 Dirichlet normalization")
    require(counts[0,0]==n, "constant Fourier weight 1/N")
    require(len(counts)<4*n, "dual support")
    def tent(z,d):
        # d times the periodized tent sampled at z/d, period N/d.
        y = z%n
        return max(0,d-y)+max(0,d-(n-y))
    for k,l in product(range(n),repeat=2):
        rhs = tent(r*k+t*l,b)*tent(s*k+u*l,a)
        require(counts[k,l]==rhs, "N^-1 Poisson, alias and shear")
    return n*n


def main():
    words = sum(check_word(n) for n in (3,5,7,9,11))
    dual = sum(check_dual(a,b,L)
               for a,b in ((1,9),(3,5),(3,7),(5,5),(5,9),(7,11))
               for L in ((1,0,0,1),(1,3,0,1),(2,1,1,1),(1,2,2,3)))
    require(words == 72927 and dual == 37304, "coverage")
    print("PASS exact H4 words=%d; H5 dual frequency checks=%d" % (words,dual))


if __name__ == "__main__":
    main()
