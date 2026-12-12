#!/usr/bin/env python3
"""Exact guards for the raw pressure-prefix argument L1--L12.

No floating point. Bare quadratic cat checks the convention, inverse pulse,
time orientation and difference-word reindexing. Synthetic positive weights
test the Cauchy square and Gram frame identities. These checks do NOT
numerically resolve the literal asymptotic pressure gap or the exponents in
the imported Fourier-decay theorem; they are not a finite-onset estimate.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product


def mul(M, N):
    a, b, c, d = M
    e, f, g, h = N
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def act(M, v):
    a, b, c, d = M
    x, y = v
    return a*x+b*y, c*x+d*y


def inv(M):
    a, b, c, d = M
    assert a*d-b*c == 1
    return d, -b, -c, a


def power(M, t):
    P = (1, 0, 0, 1)
    for _ in range(t):
        P = mul(P, M)
    return P


def plus(x, y, m):
    return (x[0]+y[0]) % m, (x[1]+y[1]) % m


def times(t, x, m):
    return t*x[0] % m, t*x[1] % m


def bare_data(S, t):
    a, b, c, d = power(S, t)
    T = a-1, b, c, d-1
    det = (a-1)*(d-1)-b*c
    assert det < 0
    M = -det
    # Numerators in coordinates of denominator M.
    e1, e2 = (1-d, c), (b, 1-a)
    assert act(T, e1) == (M, 0) and act(T, e2) == (0, M)

    def phase(z):
        # Numerator mod 2M of (omega(z,n) - n_q n_p)/2,
        # n=(S^t-I) z. Includes the odd winding half-sign.
        u, v = act(T, z)
        assert u % M == v % M == 0
        u, v = u//M, v//M
        return (z[0]*v-z[1]*u-M*u*v) % (2*M)

    return M, e1, e2, phase


def pulses():
    S = (3, 4, 2, 3)
    shots = words = nbinary = 0
    for t in range(3, 13):
        M, e1, d, phase = bare_data(S, t)
        R = min(t-2, 7)
        for A in (S, inv(S)):
            shifts = [act(power(inv(A), j), d) for j in range(R)]
            origins = [plus(times(a,e1,M), times(b,d,M), M)
                       for a, b in ((0,0), (1,0), (0,1), (5,-2))]
            seen = set()
            for code in product((-1,0,1), repeat=R):
                words += 1
                delta = (0,0)
                for j, eps in enumerate(code):
                    delta = plus(delta, times(eps, shifts[j], M), M)
                if min(code) >= 0:
                    assert delta not in seen
                    seen.add(delta)
                    nbinary += 1
                for z in origins:
                    now = z
                    phi = 0
                    for eps in code:
                        nxt = plus(now, times(eps, d, M), M)
                        if eps:
                            q = now[0] if eps > 0 else nxt[0]
                            phi += eps*(2*q + phase(d))
                            shots += 1
                        now = times(1, act(A, nxt), M)
                    end = plus(z, delta, M)
                    assert now == times(1, act(power(A,R), end), M)
                    assert phase(now) == phase(end)
                    assert (phase(end)-phase(z)-phi) % (2*M) == 0
    print("Bare orientations: words, unit shifts, binary displacements",
          words, shots, nbinary)


def transverse():
    count = 0
    for n in range(1,13):
        powers = [4**i for i in range(n)]
        for code in product((-1,0,1), repeat=n):
            if code[-1] == 0:
                continue
            lead = powers[-1]
            tail = sum(p for c,p in zip(code[:-1],powers[:-1]) if c)
            # Unit q derivative of each signed term in [0.9,1.1] in modulus.
            assert 3*(9*lead-11*tail) >= 16*lead
            count += 1
    # exp(3) < 25 gives log(5.8) > 3/2; beyond j=8 ratio <=1/3.
    x, s = Q(1), Q(1)
    for j in range(1,9):
        x *= Q(3,j)
        s += x
    assert s+x/2 < 25
    print("Final-term derivative envelopes", count)


def prod(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def cnj(a):
    return a[0], -a[1]


def weighted_square():
    pairs = 0
    for M in (5,7,8,11,17,29):
        weights = [17+(i*i + 2*i + 1) % 4 for i in range(M)]
        ph = [(3,4), (4,-3), (-4,3), (-3,-4), (0,5)]
        z = [ph[(i*i+3*i+M) % 5] for i in range(M)]
        D = [0,1,2,4,7,8]
        W = sum(weights)
        target = tuple(sum(w*v[j] for w,v in zip(weights,z))
                       for j in (0,1))
        total = 0,0
        for a,b in product(D,repeat=2):
            left, right = [Q(0),Q(0)], [Q(0),Q(0)]
            for i in range(M):
                j, k = (i+a)%M, (i+b)%M
                u = prod(z[j],cnj(z[k]))
                factor = Q(weights[j]*weights[k],weights[i])
                h = (i+a-b)%M
                v = prod(z[h],cnj(z[i]))
                f2 = Q(weights[i]*weights[h],weights[(i-b)%M])
                for c in (0,1):
                    left[c] += u[c]*factor
                    right[c] += v[c]*f2
            assert left == right
            if a == b:
                assert left[1] == 0
                assert left[0] <= 25*W*max(Q(weights[(i+a)%M], weights[i])
                                            for i in range(M))
            total = total[0]+left[0], total[1]+left[1]
            pairs += 1
        assert total[1] == 0
        assert len(D)**2*sum(v*v for v in target) <= W*total[0]
    print("Weighted translation pairs",pairs)


def block_frame():
    tests = 0
    z = [(3,4), (3,-4), (4,3), (4,-3), (-4,3), (-4,-3), (-3,4)]
    n = len(z)
    def trace_power(j):
        uv = []
        for b in z:
            a = 1,0
            for _ in range(abs(j)):
                a = prod(a,b)
            uv.append(a)
        x, y = (sum(a[t] for a in uv) for t in range(2))
        return Q(x*x+y*y, n*n*25**abs(j))
    p = {j:trace_power(j) for j in range(-40,41)}
    for q in range(2,9):
        mx = max(p[j] for j in range(1,q))
        for start in range(-16,17):
            for length in range(1,22):
                e = sum(p[j] for j in range(start,start+length))
                gap = max(0, e-Q((length+q-1)//q))
                # Row-sum Bessel bound; use a square to avoid irrational roots.
                assert gap*gap <= length**2*mx
                tests += 1
    print("Translated Gram block tests",tests)


if __name__ == "__main__":
    pulses()
    transverse()
    weighted_square()
    block_frame()
