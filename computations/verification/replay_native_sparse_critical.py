"""Directed finite guards for Weyl escape, sparse schedules and critical K2.

Pure Python rational/integer arithmetic. The final physical enclosures use
the bare quadratic autocorrelation and translated-word perturbation bound
of raw_synchronized_analytic R8. They test finite identities and benchmark
true rooted sums at the fixed physical kick; no finite onset or asymptotic
error constant is claimed. In particular C2 need not be accurate at small N.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd




TAU = Q(1, 10**80)


def surd_sign(x, y):
    """Exact sign of x+y*sqrt(2)."""
    if x <= 0 and y <= 0:
        return -int(bool(x or y))
    if x >= 0 and y >= 0:
        return 1
    if x < 0:
        return -surd_sign(-x, -y)
    assert x*x != 2*y*y
    return 1 if x*x > 2*y*y else -1


def cone(q, p, n, d):
    """Sign of |u+| - n/d |u-| for rational chords with common denominator."""
    return surd_sign((2*q*q+p*p)*(d*d-n*n), 2*q*p*(d*d+n*n))


def weyl_escape():
    # Lambda = (3 + 2 sqrt(2))*exp(10^4 tau) < 6, lambda > 29/5.
    assert surd_sign(-14, 10) > 0 and surd_sign(29, -20) > 0
    assert Q(59, 10)/(1-10**4*TAU) < 6
    # Weighted commutator coefficient of P5, with pi<22/7, sqrt2<3/2.
    assert 2*Q(22, 7)*10*Q(3, 2)*20*Q(6, 5) < 10**4
    assert 2*Q(22, 7)*10*Q(3, 2)*500*Q(6, 5) < 10**5
    for coeff, base, limit in ((200, 300000, 10**9*TAU),
                               (400, 600000, Q(1, 10**67))):
        t = base*TAU
        assert coeff*t/(1-t)**2 < limit
    # 1+r^2 ratio for growing, contracting and sign-changing cases.
    # These comparisons at r^2=1/32 give the worst ratio for r^2>=1/32.
    r2 = Q(1, 32)
    expansion2 = Q(29**2, 5**3)
    assert min((1+expansion2*r2)/(1+r2), (1+r2)/(1+r2/expansion2),
               1+r2) > Q(50, 49)  # exp(.02) < 1/(1-.02)
    # Exact quadratic forms in the low window; N=257, denominator 8.
    N, D = 257, 8
    branches = [0, 0, 0]
    for q, p in product(range(-D*7, D*7+1), repeat=2):
        if D*D > 16*(q*q+p*p) or 1600*(q*q+p*p) > (N*D)**2:
            continue
        x, y = 3*q+2*p, 4*q+3*p
        assert 16*(x*x+y*y) < (N*D)**2
        R, T = 2*q*q+p*p, 2*x*x+y*y
        if cone(q, p, 1, 2) >= 0:
            assert cone(x, y, 2, 1) > 0 and T > expansion2*R
            branches[0] += 1
        elif cone(x, y, 2, 1) < 0:
            assert R > expansion2*T
            branches[1] += 1
        else:
            branches[2] += 1
    assert branches == [5918, 292, 2074]
    # At a modular seam check |r'-r|<=|n| exactly by squaring.
    checks = wraps = 0
    for N in (3, 9, 21):
        D = 7
        def red(n):
            return (n+N*D//2) % (N*D)-N*D//2
        for a, b in ((0, 0), (1, 4), (-3, 2)):
            for i, j in product(range(N), repeat=2):
                q, p = red(i*D+a), red(j*D+b)
                R = 2*q*q+p*p
                for c, d in ((1, 0), (0, -1), (-7, 7), (3, 4), (10, 0)):
                    v, w = q+D*c, p+D*d
                    x, y = red(v), red(w)
                    T = 2*x*x+y*y
                    A = R+T-2*D*D*(c*c+d*d)
                    assert A <= 0 or A*A <= 4*R*T
                    wraps += (x, y) != (v, w)
                    checks += 1
    assert (checks, wraps) == (7965, 2676)
    for L in range(1, 181):
        for lam in (Q(29, 5), 6):
            assert sum(lam**(2*min(j, L-j)) for j in range(1, L)) <= 3*lam**L
    print("low chord branches", branches, "seam tests", checks, "wraps", wraps)


def mul(a, b):
    return tuple(a[2*r]*b[c] + a[2*r+1]*b[2+c]
                 for r in range(2) for c in range(2))


def product_split():
    """First and last defects, preserving the order of noncommuting factors."""
    def plus(a, b):
        return tuple(x+y for x, y in zip(a, b))

    def ordered(word):
        y = (1, 0, 0, 1)
        for x in word:
            y = mul(x, y)
        return y
    total = 0
    for m in range(1, 31):
        for b in range(1, 10):
            lengths = [min(m-j, b) for j in range(0, m, b)]
            assert sum(lengths) == m and all(u == b for u in lengths[:-1])
            C = [(j+u+3, -u, j+2, 2*j-3) for j, u in enumerate(lengths)]
            E = [(2*j-1, u, -u-1, 1-j) for j, u in enumerate(lengths)]
            T = [plus(c, e) for c, e in zip(C, E)]
            got = ordered(C)
            for i in range(len(T)):
                got = plus(got, ordered(C[:i]+[E[i]]+C[i+1:]))
                for j in range(i+1, len(T)):
                    term = ordered(C[:i]+[E[i]]+T[i+1:j]+[E[j]]+C[j+1:])
                    got = plus(got, term)
            assert got == ordered(T)
            total += 1
    print("ordered two-defect expansion", total)


def cat(v):
    q, p = v
    return 3*q-4*p, -2*q+3*p


def atan_interval(q):
    # q>1. Alternating series for arctan(1/q).
    top = sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(51))
    return top-Q(1, 103*q**103), top


def pi_interval():
    a, b = atan_interval(5)
    c, d = atan_interval(239)
    # Machin: tan(2 arctan(1/5))=5/12, tan(4 ...)=120/119.
    assert (Q(120, 119)-Q(1, 239))/(1+Q(120, 119*239)) == 1
    lo, hi = 16*a-4*d, 16*b-4*c
    assert 3 < lo < hi < 4 and hi-lo < Q(1, 10**67)
    return lo, hi


SCALE = 10**45


def cos_interval(k, N):
    # Return integer bounds for SCALE*cos(2*pi*k/N).
    lo, hi = pi_interval()
    k = min(k % N, -k % N)
    phase = 2*lo*k/N
    x = Q(phase*10**58//1, 10**58)
    assert 0 <= x < 4 and 0 <= 2*hi*k/N-x < Q(2, 10**58)
    c = sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(41))
    err = Q(4**82, factorial(82))+Q(2, 10**58)
    assert err < Q(1, 10**55)
    return int((c-err)*SCALE//1), -int(-(c+err)*SCALE//1)


def show(v, up, digits=18):
    scale = 10**digits
    n = -int(-v*scale//1) if up else int(v*scale//1)
    return f"{n//scale}.{n % scale:0{digits}d}"


def exp_minus(s, upper):
    """Bound exp(-s) by (1-s/B)^B and (1+s/B)^(-B)."""
    B = 1 << 120
    H = B*B
    assert 0 <= s < B
    x = Q(1)/(1+s/B) if upper else 1-s/B
    sign = -1 if upper else 1
    n = sign*int((sign*x*H)//1)
    for _ in range(120):
        n = sign*((sign*n*n)//H)
    return Q(n, H)


def critical_value(s, upper):
    # K2(s)=int_0^1 2 t exp(-st) dt, decreasing in s.
    if not s:
        return Q(1)
    return 2*(1-(1+s)*exp_minus(s, not upper))/(s*s)


def physical(N, m):
    """Sparse observations and critical response on the same torus."""
    assert N % 2
    a, b, c = 1, 0, 0
    for _ in range(m):
        a, b, c = 3*a+4*c, 4*a+3*b, 2*a+3*c
    den = 2*(a-1)
    cos = [cos_interval(k, N) for k in range(N)]
    cos[0] = (SCALE, SCALE)
    J1 = list(range(min(m, 5)))
    J2 = list(range(0, m, 3))
    J3 = [(i+m-2) % m for i in J1]
    schedules = [J1, J2, J3]
    sparse = [[0, 0] for J in schedules]
    lower = upper = sources = 0
    H = 10**33
    for q, p in product(range(N), repeat=2):
        if ((a-1)*q-b*p) % N or ((a-1)*p-c*q) % N:
            continue
        sources += 1
        u, v = q, p
        data = []
        for _ in range(m):
            # 2*SCALE*V = SCALE*(2 - cos 2piu - cos 2piv)
            data.append([2*SCALE-cos[u][1-i]-cos[v][1-i] for i in (0, 1)])
            u, v = cat((u, v))
            u, v = u % N, v % N
        assert (u, v) == (q, p)
        s, t = (Q(sum(x[i] for x in data), 2*SCALE) for i in (0, 1))
        assert 0 <= s <= t <= 2*m
        z, w = critical_value(t, False), critical_value(s, True)
        assert 0 <= z <= w <= 1
        lower += int((z*H)//1)
        upper -= int((-w*H)//1)
        for acc, J in zip(sparse, schedules):
            for i in (0, 1):
                val = 1
                for j in J:
                    val *= 20*SCALE - data[j][1-i]
                acc[i] += val
    d1 = gcd(a-1, c)
    assert den % d1 == 0
    assert sources == gcd(N, d1)*gcd(N, den//d1)
    assert sparse[0] == sparse[2]  # Exact cyclic relabelling.
    # Bare autocorrelation gives the complete sum for any of these
    # difference-only weights. Each translated pair word has modulus 1/den,
    # and all nonempty kicks cost <= den*(exp(4 Nm tau)-1).
    # Derivative of K2 is bounded by 2/3, each derivative of V by pi.
    # Bare-to-physical displacement <= 10^14 tau in all four coordinates.
    assert 4*TAU*N*m < Q(1, 2)
    err = den*(8*TAU*N*m+16*m*10**14*TAU)
    lo, hi = Q(lower, H)-err, Q(upper, H)+err
    # |Tr U^m - Tr M^m| <= N*(6/5)*m*N*tau by Duhamel.
    err2 = 2*N*Q(6, 5)*m*N*N*TAU
    residual = lo-1-2*(sources+err2)/m**2, hi-1-2*(sources-err2)/m**2
    if (N, m) == (17, 16):
        assert Q(3879436554883615, 10**15) < lo <= hi < Q(3879436554883616, 10**15)
        assert Q(6216, 10000) < residual[0] < residual[1] < Q(6217, 10000)
    if (N, m) == (19, 18):
        assert 1-Q(1, 10**25) <= lo <= hi <= 1+Q(1, 10**25)
        assert residual[1] < Q(-6, 1000)
    if (N, m) == (31, 30):
        assert 567 < Q(sparse[0][0], (20*SCALE)**len(J1))-err
        assert Q(sparse[1][1], (20*SCALE)**len(J2))+err < 341
    def display(a, b):
        assert 0 <= b-a < Q(1, 10**20)
        def outward(x, up):
            return show(x, up, 15) if x >= 0 else "-"+show(-x, not up, 15)
        return "["+outward(a, False)+", "+outward(b, True)+"]"

    def report(i):
        scale = (20*SCALE)**len(schedules[i])
        x, y = sparse[i]
        return display(Q(x, scale)-err, Q(y, scale)+err)
    print("N", N, "m", m, "torsion", sources, "first5", report(0),
          "step3", report(1), "K2", display(lo, hi),
          "K2-1-2|Tr|^2/m^2", display(*residual))


if __name__ == "__main__":
    weyl_escape()
    product_split()
    for pair in ((3, 4), (5, 6), (9, 8), (11, 12), (17, 16), (19, 18),
                 (31, 30), (37, 36), (47, 48)):
        physical(*pair)
