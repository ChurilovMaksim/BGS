#!/usr/bin/env python3
"""Exact finite algebra guards for the two-mark operator.

Toy ordinary Weyl kicks test the crossed H4 order against direct finite
matrices. Independent backward paths test off-grid modulation before
folding, including intermediate alias signs. No asymptotic sampling.
"""
from functools import lru_cache
from itertools import product


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def add(v, w):
    return v[0]+w[0], v[1]+w[1]


def neg(v):
    return -v[0], -v[1]


def dot(v, w):
    return v[0]*w[0] + v[1]*w[1]


def sig(v, w):
    return v[0]*w[1] - v[1]*w[0]


def act(v, j=1):
    d = 1 if j >= 0 else -1
    x, y = v
    for _ in range(abs(j)):
        x, y = 3*x+2*d*y, 4*d*x+3*y
    return x, y


def dual_back(v, j):
    x, y = v
    for _ in range(j):
        x, y = 3*x-4*y, -2*x+3*y
    return x, y


def alias(v, z, n):
    return n*((v[0]*z[1]+v[1]*z[0]+n*z[0]*z[1]) % 2)


def center(v, n):
    a = tuple((x+n//2) % n - n//2 for x in v)
    z = ((v[0]-a[0])//n, (v[1]-a[1])//n)
    return a, alias(a, z, n)


def prime_zero(coeff, n):
    # X=e^(pi i/n); X^n=-1 and Phi_{2n} is alternating at odd primes.
    b = [coeff[i]-coeff[n+i] for i in range(n)]
    return all(x == (-1)**i*b[0] for i, x in enumerate(b))


def direct_return(n, k, b, p):
    # Work in Z[X]/(X^(2n)-1). Use U = W_p sqrt(n) M here only.
    G = list(product(range(n), repeat=2))
    t = 2*n
    a, d = p
    iq = pow(8, -1, n)
    phase = {(x, y): (a*(2*x+d) -
                      2*iq*(3*(x+d)**2 - 2*(x+d)*y + 3*y*y)) % t
             for x, y in G}

    def left_u(matrix):
        out = {v: [0]*t for v in G}
        for x, y in G:
            dest = out[x, y]
            for z in range(n):
                e = phase[x, z]
                for i, c in enumerate(matrix[z, y]):
                    dest[(i+e) % t] += c
        return out

    def left_w(matrix, v):
        a, d = v
        out = {z: [0]*t for z in G}
        for x, y in G:
            for i, c in enumerate(matrix[(x+d) % n, y]):
                out[x, y][(i+a*(2*x+d)) % t] += c
        return out

    @lru_cache(None)
    def trace(i, v):
        A = {(x, y): [int(x == y)] + [0]*(t-1) for x, y in G}
        A = left_w(A, i)
        for _ in range(k-b):
            A = left_u(A)
        A = left_w(A, v)
        for _ in range(b):
            A = left_u(A)
        return tuple(sum(A[x, x][l] for x in range(n)) for l in range(t))

    return trace


def crossed(n, k, b, p, j, a, i, v, ip, vp):
    # H4 on the integer cover; phases in units pi/n.
    r = 0

    def flights(x, l):
        nonlocal r
        for _ in range(l):
            x = act(x)
            r -= 2*sig(p, x)
        return x

    x = flights(a, j)
    r -= sig(i, x)
    x = flights(add(x, i), k-b-j)
    r += sig(x, vp)
    x = flights(add(x, neg(vp)), j)
    r -= sig(v, x)
    x = flights(add(x, v), b-j)
    r += sig(x, ip)
    y = add(x, neg(ip))
    end = add(y, neg(a))
    if end[0] % n or end[1] % n:
        return None
    w = end[0]//n, end[1]//n
    return (r+alias(a, w, n)) % (2*n), w


def finite_folds():
    trials = rebases = hits = 0
    p = (1, -2)
    for n, k, b in ((3, 5, 2), (5, 7, 3), (7, 9, 4), (7, 10, 5)):
        trace = direct_return(n, k, b, p)
        modes = [((1, 0), (0, 0)), ((0, -1), (2, 1)),
                 ((1, 1), (-n, 2*n)), ((-1, 0), (-1, 1)),
                 ((0, 1), (n+1, 2-n)), ((1, -1), (3, -4))]
        for (i, v), (ip, vp) in product(modes, repeat=2):
            x, y = trace(i, v), trace(ip, vp)
            raw = [sum(x[(l+d) % (2*n)]*y[l] for l in range(2*n))
                   for d in range(2*n)]
            hits += int(not prime_zero(raw, n))
            for j in range(min(b, k-b)+1):
                diff = raw[:]
                for a in product(range(n), repeat=2):
                    term = crossed(n, k, b, p, j, a, i, v, ip, vp)
                    if term is None:
                        continue
                    e, w = term
                    diff[e] -= n**k
                    for z in ((1, -2), (-2, 3)):
                        a2 = add(a, (n*z[0], n*z[1]))
                        new = crossed(n, k, b, p, j, a2, i, v, ip, vp)
                        w2 = add(w, add(act(z, k), neg(z)))
                        require(new == (e, w2), "H4 rebased deck sign")
                        rebases += 1
                require(prime_zero(diff, n), "H4 exact finite supertrace order")
                trials += 1
    require(hits > 0 and rebases > 0, "nonzero H4 witnesses")
    return trials, rebases, hits


def factors():
    total = 0
    # Compare zero-slot phase from left/right multiplication with the
    # reversed transfer matrix entry. Use a kick with nonzero Weyl phase.
    p = (2, 3)
    for j in range(8):
        for v in product(range(-4, 5), repeat=2):
            w = act(v, j)
            y = neg(v)
            forward = 0
            for _ in range(j):
                y = act(y)
                forward -= 2*sig(p, y)
            forward -= sig(w, y)
            require(add(y, w) == (0, 0), "opposite label products")
            y = w
            backward = 0
            for _ in range(j):
                backward += 2*sig(p, y)
                y = act(y, -1)
            require(y == v and forward == backward, "H6 tensor factor sign")
            total += 1
    return total


def modulation():
    # m_xi V*^j output versus translated generators and finite aliases,
    # xi=(2,-3)/(11n). Test each branch of the backward Lie truncation.
    # +/- i and the branch sign are the same on both sides, so omit them.
    numer = (2, -3)
    den = 11
    ell = (3, -2)
    moves = [((0, 0), 0)] + [(s, sign)
                              for s in (ell, neg(ell)) for sign in (-1, 1)]
    total = seam = 0
    for n in (3, 7, 15):
        for start in ((1, 0), (n+2, -2*n-1), (-4, 5)):
            for j in range(1, 6):
                initial = 2*dot(dual_back(numer, j), start)
                fstart, a0 = center(start, n)
                for path in product(moves, repeat=j):
                    high, low = start, fstart
                    direct, folded = 0, initial+den*a0
                    for r, (jump, orient) in enumerate(path):
                        direct += den*orient*sig(jump, high)
                        high = act(add(high, jump), -1)
                        folded += den*orient*sig(jump, low)
                        folded += 2*dot(dual_back(numer, j-r), jump)
                        low, a = center(act(add(low, jump), -1), n)
                        folded += den*a
                        seam += int(bool(a))
                    direct += 2*dot(numer, high)
                    check, a = center(high, n)
                    direct += den*a
                    require(check == low and (direct-folded) % (2*n*den) == 0,
                            "H7 arbitrary real translated modulation")
                    w = ((low[0]-high[0])//n, (low[1]-high[1])//n)
                    require(2*dot(numer, high) ==
                            2*dot(numer, low)-2*n*dot(numer, w),
                            "H7 conjugate wave sign")
                    total += 1
    require(seam > 0, "nontrivial modulation seams")
    return total, seam


if __name__ == "__main__":
    print("PASS exact two-mark guards: folds=%d rebases=%d nonzero=%d "
          "factors=%d offgrid_paths=%d alias_signs=%d"
          % (*finite_folds(), factors(), *modulation()))
