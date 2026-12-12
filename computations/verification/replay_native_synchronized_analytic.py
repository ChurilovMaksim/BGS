"""Finite guards for raw synchronized analytic observations.

No external dependency. The final printed intervals are for the COMPLETE
rooted physical pair sum with R3, epsilon=1/10, tau=10^-80. They use an
exact bare Gauss autocorrelation, then a rigorous perturbation bound from
the translated metaplectic expansion. No asymptotic conclusion is inferred.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import factorial, gcd




def submasks(x):
    y = x
    while True:
        yield y
        if not y:
            return
        y = (y-1) & x


def mul(a, b):
    return tuple(a[2*r]*b[c] + a[2*r+1]*b[2+c]
                 for r in range(2) for c in range(2))


def squarefree():
    """R9-R11: direct 2 by 2 noncommuting matrices, all 0/1 mask patterns."""
    count = 0
    for m in range(1, 9):
        K = [(2+j, 1, 2, 3) for j in range(m)]
        D = [(-2, j+2, 1-j, j+1) for j in range(m)]
        def tr(seq):
            p = 1, 0, 0, 1
            for mat in seq:
                p = mul(mat, p)
            return p[0]+p[3]
        base = tr(K)
        slots = range(1 << m)
        M = [Q(tr(D[j] if x >> j & 1 else K[j] for j in range(m)), base)
             for x in slots]
        inv = [Q(1)]
        for x in range(1, 1 << m):
            inv.append(-sum(M[s]*inv[x ^ s] for s in submasks(x) if s))
            assert sum(M[s]*inv[x ^ s] for s in submasks(x)) == 0
        for a in slots:
            tagged = [tuple(k*int(a >> j & 1)+d for k, d in zip(K[j], D[j]))
                      for j in range(m)]
            traces = [tr(tagged[j] if x >> j & 1 else K[j] for j in range(m))
                      for x in slots]
            all_j = (1 << m)-1
            assert (sum(inv[s]*traces[all_j ^ s] for s in slots)
                    == base*int(a == all_j))
            count += 1
    print("squarefree direct trace inversions", count)


def bracket(u, v):
    return u[1]*v[0]-u[0]*v[1]


def twisted_weyl():
    """Cross-character actions, all rational phases before exponentiation."""
    tests = 0
    for N in (3, 5, 7, 11):
        # rho and the two character components in units of 1/7.
        den = 7
        for theta in ((0, 0), (1, 4), (6, 2)):
            for u in product(range(-4, 5), repeat=2):
                theta1 = tuple((t+v) % den for t, v in zip(theta, u))
                # Monomial matrix for Theta_theta W_rho = T Theta_(theta+rho).
                def row(j, t, n):
                    v = (t[0]+n[0]) % den, (t[1]+n[1]) % den
                    shift = (t[1]+n[1]-v[1])//den
                    wrap, col = divmod(j+shift, N)
                    phase = Q(n[0]*(2*j*den+2*t[1]+n[1]), 2*N*den**2)
                    # k=j+shift=col+N*wrap, l'=l-wrap, so phase
                    # cost from reducing to the input samples is -alpha' wrap.
                    return col, phase-Q(v[0]*wrap, den)
                # Compose with W_n of integer frequency on the input side.
                for n in ((7, 0), (0, 7), (-14, 7), (0, -7)):
                    for j in range(N):
                        col, p = row(j, theta, u)
                        col2, p2 = row(col, theta1, n)
                        direct, total = row(j, theta, (u[0]+n[0], u[1]+n[1]))
                        assert col2 == direct
                        assert (p+p2-total-Q(bracket(u, n), 2*N*den**2)) % 1 == 0
                        col3, p3 = row(j, theta, n)
                        col4, p4 = row(col3, theta, u)
                        assert col4 == direct
                        assert (p3+p4-p-p2-Q(bracket(n, u), N*den**2)) % 1 == 0
                        tests += 1
    print("cross-character Weyl products and commutators", tests)


def cat(v):
    q, p = v
    return 3*q-4*p, -2*q+3*p


def autocorrelation():
    """Direct finite-group check of the quadratic polarization."""
    tests = 0
    a, b, c = 1, 0, 0
    for m in range(1, 7):
        a, b, c = 3*a+4*c, 4*a+3*b, 2*a+3*c
        den = 2*(a-1)
        def plus(x, y):
            return ((x[0]+y[0]) % den, (x[1]+y[1]) % den)
        def winding(x):
            q, p = x
            r = ((a-1)*q-b*p, (a-1)*p-c*q)
            assert r[0] % den == r[1] % den == 0
            return r[0]//den, r[1]//den
        def action(x):
            n = winding(x)
            return bracket(x, n)+den*n[0]*n[1]
        gens = [(1-a, -c), (-b, 1-a)]
        todo, group = [(0, 0)], {(0, 0)}
        while todo:
            x = todo.pop()
            for y in gens:
                z = plus(x, y)
                if z not in group:
                    group.add(z)
                    todo.append(z)
        assert len(group) == den
        for d in group:
            for g in gens:
                pol = action(plus(d, g))-action(d)-action(g)
                assert (pol-2*bracket(d, winding(g))) % (2*den) == 0
                tests += 1
            for N in (3, 5, 7, 9, 11, 15, 21):
                if all(N*j % den == 0 for j in d):
                    assert N*action(d) % (2*den) == 0
    print("bare finite-group generator polarizations", tests)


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


def physical(N, m):
    """Full rooted pair total. Exact positive autocorrelation at tau=0.

    Let n_z=(L^m-I)z for a bare label z. The action is
    Q(z)=([z,n_z]+n_{z,q} n_{z,p})/2 modulo 1. By symplecticity,
    Q(z+w)-Q(z)-Q(w)=[w,n_z] modulo 1. Thus its finite quadratic
    autocorrelation at shift w vanishes unless Nw=0; the n_z traverse
    all integer vectors modulo (L^m-I)Z^2. If Nw=0 then both 2NQ(w)
    and N^2 Q(w) are integral; N odd implies NQ(w) is integral.
    The sector normalization cancels the group size exactly.
    """
    assert N % 2
    a, b, c = 1, 0, 0
    for _ in range(m):
        a, b, c = 3*a+4*c, 4*a+3*b, 2*a+3*c
    den = 2*(a-1)
    cos = [cos_interval(k, N) for k in range(N)]
    lo = hi = sources = 0
    for q, p in product(range(N), repeat=2):
        if ((a-1)*q-b*p) % N or ((a-1)*p-c*q) % N:
            continue
        sources += 1
        u, v = q, p
        low = high = 1
        for _ in range(m):
            low *= 18*SCALE+cos[u][0]+cos[v][0]
            high *= 18*SCALE+cos[u][1]+cos[v][1]
            u, v = cat((u, v))
            u, v = u % N, v % N
        assert (u, v) == (q, p)
        lo += low
        hi += high
    d1 = gcd(a-1, c)
    assert den % d1 == 0
    assert sources == gcd(N, d1)*gcd(N, den//d1)
    lo, hi = Q(lo, (20*SCALE)**m), Q(hi, (20*SCALE)**m)

    # Each bare coefficient has modulus den^(-1/2). OT (7.1)-(8.3):
    # every translated word has that modulus. Sum all terms with at
    # least one nonempty kick in either root, using sum|g_n|<2.
    # Their total is at most den*(exp(4 tau N m)-1) <= den*8 tau N m.
    # At a physical date all four coordinates move by <=10^-66 (D0).
    # Each partial derivative of R3 is bounded by pi/10 < 1.
    # Products telescope at modulus <=1. The two estimates add.
    tau = Q(1, 10**80)
    assert 4*tau*N*m < Q(1, 2)
    err = den*(8*tau*N*m+4*m*10**14*tau)
    assert lo >= 1-Q(1, 10**35)
    lo -= err
    hi += err
    assert hi-lo < Q(1, 10**20)
    print("N", N, "m", m, "N-torsion", sources, "[", show(lo, False),
          ",", show(hi, True), "]")


if __name__ == "__main__":
    squarefree()
    twisted_weyl()
    autocorrelation()
    for N, m in ((3, 4), (5, 6), (9, 8), (11, 12), (17, 16),
                 (19, 18), (31, 30), (37, 36), (47, 48)):
        physical(N, m)
