#!/usr/bin/env python3
"""Finite identity checks, not a simulation of fixed-coupling BGS asymptotics.

The frame/covariance tests use explicit asymmetric comparison unitaries.
The signed-contrast check is a zero-kick Pell return only. Its character
cancellation and fourth-root autocorrelation are checked by integers;
quadratures, sign subtotals and the Hessian limit check use binary64.
No dependencies beyond the Python standard library.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from cmath import exp as cexp
from math import cos, exp, fsum, pi, sin, sqrt


def e(x):
    return cexp(2j*pi*x)


def phi(N, q, p):
    # Periodize the plane Gaussian, then sample the zero-character comb.
    ans = []
    for j in range(N):
        z = 0j
        for k in range(-5, 6):
            t = j/N - k - q
            z += exp(-pi*N*t*t)*e(N*p*t)
        ans.append((2/N)**.25 * z)
    return ans


def frame_test(N, M=40):
    # Unitary V = diagonal phase times one left shift, not the physical U.
    row = [e((1.23*j+.17*cos(2*pi*j/N)+.11*sin(4*pi*j/N))/N)
           for j in range(N)]
    dx, dy = .137, .263
    modes = ((0, 0), (1, -1), (2, 1), (N-1, 1), (-N, -1), (1, N-1))
    G = [[[0j]*N for _ in range(N)] for _ in modes]

    def field(f):
        return sum(f[j].conjugate()*row[j]*f[(j+1) % N] for j in range(N))

    def b(a, b):
        # Normalized trace of V W_(a,b), midpoint convention on integer lifts.
        if (b+1) % N:
            return 0j
        return sum(row[j]*e(a*(j+1+b/2)/N) for j in range(N))/N

    corr = 0j
    for iq in range(M):
        q = iq/M
        for ip in range(M):
            p = ip/M
            f = phi(N, q, p)
            corr += field(phi(N, q+dx, p+dy))*field(f).conjugate() / M**2
            for (a, b0), g in zip(modes, G):
                u = e(a*q+b0*p)*N/M**2
                for i in range(N):
                    t = u*f[i]
                    for j in range(N):
                        g[i][j] += t*f[j].conjugate()
    worst = 0.
    for (a, b0), g in zip(modes, G):
        for i in range(N):
            for j in range(N):
                w = e(a*(i+b0/2)/N) if (i+b0) % N == j else 0.
                want = exp(-pi*(a*a+b0*b0)/(2*N))*w
                worst = max(worst, abs(g[i][j]-want))
    small = N//2
    assert abs(fsum(abs(b(a, b0))**2 for a in range(-small, small+1)
                    for b0 in range(-small, small+1))-1) < 5e-14

    def covariance(R):
        return sum(abs(b(a, b0))**2 * exp(-pi*(a*a+b0*b0)/N)
                   * e(-a*dx-b0*dy)
                   for a in range(-R, R+1) for b0 in range(-R, R+1))

    rhs = covariance(24)
    err, alias = abs(corr-rhs), abs(rhs-covariance(small))
    assert worst < 5e-13 and err < 5e-13
    assert abs(rhs.imag) > .01
    if N == 3:
        assert alias > .001
    print("N=%d frame error %.3g; covariance error %.3g; alias %.3g"
          % (N, worst, err, alias))


def bare_contrast():
    # L^5-I = 2N [[41,-58],[-29,41]], det of the last matrix is -1.
    # Hence Fix(L^5) = (Z/(2N))^2/(2N). At X=(r,s)/(2N),
    # the stationary winding phase in fourth roots of unity is i^phase.
    # Changing its common sign convention conjugates the correlation,
    # leaving this real comparison unchanged.
    N = 41
    Q = 2*N
    a, b, c, d = 1, 0, 0, 1
    for _ in range(5):
        a, b, c, d = 3*a-4*c, 3*b-4*d, -2*a+3*c, -2*b+3*d
    assert (a-1, b, c, d-1) == tuple(Q*t for t in (41, -58, -29, 41))
    assert 41**2-58*29 == -1

    def phase(r, s):
        u, v = 41*r-58*s, -29*r+41*s
        return (u*s-v*r-2*N*u*v) % 4

    # Exact reduction modulo 2 for every point, then check each parity shift.
    for r in range(Q):
        for s in range(Q):
            assert phase(r, s) == phase(r % 2, s % 2)
    for i in range(2):
        for j in range(2):
            hist = [0]*4
            for r in range(2):
                for s in range(2):
                    hist[(phase(r+i, s+j)-phase(r, s)) % 4] += 1
            assert hist[0]-hist[2] == (4 if (i, j) == (0, 0) else 0)
            assert hist[1]-hist[3] == 0
    # Thus normalized bare pair autocorrelation is 1 exactly on the N-grid.
    # Fourier window |xi|^2 exp(-1/(1-|xi|^2)) on |xi|<1, zero elsewhere.
    # No nonzero frequency in its support is zero modulo N.
    modes = [(a, b) for a in range(-N, N+1) for b in range(-N, N+1)
             if 0 < a*a+b*b < N]
    assert modes and all((a % N, b % N) != (0, 0) for a, b in modes)
    weights = [((a*a+b*b)/N)*exp(-1/(1-(a*a+b*b)/N))/N for a, b in modes]
    vals = [fsum(w*cos(2*pi*(a*r+b*s)/N) for (a, b), w in zip(modes, weights))
            for r in range(N) for s in range(N)]
    pos = fsum(v for v in vals if v > 0)
    neg = fsum(v for v in vals if v < 0)
    assert pos > 1 and abs(pos+neg) < 1e-11
    print("bare m=5 N=41, %d nonzero modes: positive %.10f negative %.10f"
          % (len(modes), pos, neg))


def chirp_test():
    # Cyclic Gaussian Hessian evaluated by its exact Fourier eigenbasis.
    m = 19
    worst = 0.
    for q, p in ((1., 0.), (0., 1.), (1., -2.), (.47, .29)):
        x, y = q+.75*p, -.25*p
        quad = fsum(abs(x+y*e(j/m))**2/(-1.5+.5*cos(2*pi*j/m))
                    for j in range(m))/m
        direct = -.75*p*p-q*p-quad
        limit = (q+p/sqrt(2))*(q-p/sqrt(2))/sqrt(2)
        worst = max(worst, abs(direct-limit))
    assert worst < 1e-12
    print("bare Gaussian chirp, m=19, maximum error %.3g" % worst)


if __name__ == "__main__":
    for size in (3, 5, 9, 13):
        frame_test(size)
    bare_contrast()
    chirp_test()
