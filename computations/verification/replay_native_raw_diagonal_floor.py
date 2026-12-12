"""Finite checks for synchronized diagonal D, geometric skew K, floor P.

Run with Python 3, no dependencies. All tests are exact integer/rational
comparisons or outward enclosures. These finite checks are not an assertion
of effective onset of the analytic limits.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, gcd




def mul(a, b):
    return tuple(a[2*r]*b[c] + a[2*r+1]*b[2+c]
                 for r in range(2) for c in range(2))


def determinant(x):
    return x[0]*x[3]-x[1]*x[2]


def tr(x):
    return x[0]+x[3]


def connection():
    """K1-K2, with many exact oblique splittings and Hamiltonian Hessians."""
    J = 0, 1, -1, 0
    tests = 0
    for a, b in product(range(-2, 3), repeat=2):
        C = 1+a*b, a, b, 1
        Ci = 1, -a, -b, 1+a*b
        assert mul(C, Ci) == (1, 0, 0, 1)
        P = mul(C, mul((0, 0, 0, 1), Ci))
        assert mul(P, P) == P and tr(P) == 1
        B = mul(P, J)
        assert B[1]-B[2] == 1  # B-B^t = J
        for z in [Q(2), Q(5, 2), Q(17, 3), Q(29, 5)]:
            M = mul(C, mul((z, 0, 0, 1/z), Ci))
            A = 1-M[0], -M[1], -M[2], 1-M[3]
            assert determinant(M) == 1 and determinant(A) < 0
            for u, v, w in product(range(-2, 3), repeat=3):
                H = u, v, v, w
                X = mul(J, H)
                assert tr(X) == 0
                Z = mul(M, X)
                # First variation of det(A + e Z).
                d = A[0]*Z[3]+A[3]*Z[0]-A[1]*Z[2]-A[2]*Z[1]
                assert -d/determinant(A) == -(z+1)/(z-1)*tr(mul(P, X))
                tests += 1
    print("K oblique invariant-line determinant variations", tests)


def graph():
    """D10: cyclic moving-line jet against exact characteristic polynomial.

    M_j(s)=diag(1,q_j)+s*(off diagonal)+s^2*diag(u_j,v_j).
    The eigenvalue near 1 is 1+a*s^2+O(s^4); the first-order right line
    is (1,s*r_j). Check a from the cyclic recurrence and by eliminating
    the complementary eigenvalue with trace and determinant.
    """
    tests = 0
    I = 1, 0, 0, 1
    zero = 0, 0, 0, 0
    def plus(*matrices):
        return tuple(map(sum, zip(*matrices)))
    for m in range(1, 9):
        for tag in product((-1, 1), repeat=m):
            rec = []
            R, L, D = I, zero, zero
            c, k = 0, 1
            for j, e in enumerate(tag):
                q = Q(1+j % 3, 17)*e
                u, v = j-2*e, 4*e-j
                p, r = Q(3*j+e, 7), Q(5*e-2*j, 11)
                rec.append((q, u, p, r))
                A, B, C = (1, 0, 0, q), (0, p, r, 0), (u, 0, 0, v)
                R, L, D = (mul(A, R), plus(mul(A, L), mul(B, R)),
                           plus(mul(A, D), mul(B, L), mul(C, R)))
                c, k = r+q*c, q*k
            assert tr(L) == 0 and R == (1, 0, 0, k)
            assert D[1] == D[2] == 0 and L[0] == L[3] == 0
            det2 = k*D[0]+D[3]-L[1]*L[2]
            x = x0 = c/(1-k)
            eig = 0
            for q, u, p, r in rec:
                eig += u+p*x
                x = r+q*x
            assert x == x0
            assert eig == (tr(D)-det2)/(1-k)
            tests += 1
    print("D cyclic moving-line scalar jets", tests)


def reflection():
    """D11: opposite contours and separate parity for any flat Hessian."""
    tests = 0
    # a(x,y) quadratic part proportional to (x-y)^t H (x-y).
    for r, s, t in product(range(-2, 3), repeat=3):
        for u, v in product(product(range(-1, 2), repeat=2), repeat=2):
            def bil(x, y):
                return (r*x[0]*y[0]+s*(x[0]*y[1]+x[1]*y[0])
                        +t*x[1]*y[1])
            re = im = 0
            for x, y in ((u, v), (v, u)):
                for a, b in product((-1, 1), repeat=2):
                    # c_+^2=-2i, c_-^2=2i and c_+ c_-=2.
                    re -= 4*a*b*bil(x, y)
                    im += -2*a*a*bil(x, x)+2*b*b*bil(y, y)
            assert re == im == 0
            tests += 1
    print("D diagonal Hessian reflection cancellations", tests)


def cat(v):
    q, p = v
    return 3*q-4*p, -2*q+3*p


def atan_interval(q):
    # q>1. Alternating series for arctan(1/q).
    top = sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(51))
    return top-Q(1, 103*q**103), top


@lru_cache(None)
def pi_interval():
    a, b = atan_interval(5)
    c, d = atan_interval(239)
    # Machin: tan(2 arctan(1/5))=5/12, tan(4 ...)=120/119.
    assert (Q(120, 119)-Q(1, 239))/(1+Q(120, 119*239)) == 1
    lo, hi = 16*a-4*d, 16*b-4*c
    assert 3 < lo < hi < 4 and hi-lo < Q(1, 10**67)
    return lo, hi


SCALE = 10**45


@lru_cache(None)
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


B = 10**62


@lru_cache(None)
def k3(w):
    """Integer bounds on B*K_3(w/(2*SCALE))."""
    if w == 0:
        return B, B
    den = 2*SCALE
    assert 0 < w <= 128*den
    # exp(-w/(128*den)) by alternating series at argument in [0,1].
    # 58 terms up to order 57 give a lower bound; order 58 an upper.
    lo = hi = bot = top = B
    for j in range(1, 59):
        d = 128*den*j
        bot, top = (-w*top)//d, -((w*bot)//d)
        if j <= 57:
            lo += bot
        hi += top
    assert 0 < lo <= hi <= B
    for _ in range(7):
        lo, hi = (lo*lo)//B, -((-hi*hi)//B)
    # K3(s) = 6*(1-exp(-s)*(1+s+s^2/2))/s^3.
    poly = 2*den*den+2*w*den+w*w
    def numerator(y):
        return 3*den*(2*B*den*den-y*poly)
    low, high = numerator(hi)//w**3, -((-numerator(lo))//w**3)
    assert 0 < low <= high <= B
    assert low*3*(den+w)**3 >= B*den**3  # floor, using exp(1)<3
    return low, high


def physical(N, m):
    """R8 autocorrelation for a global difference mask instead of a product.

    V(x,y)=sin^2(pi*(q_x-q_y))+sin^2(pi*(p_x-p_y)).
    S=sum_j V(x_j,y_j). K_3(S) is real symmetric and <=1.
    """
    assert N % 2 and 1 <= m <= 64
    a, b, c = 1, 0, 0
    for _ in range(m):
        a, b, c = 3*a+4*c, 4*a+3*b, 2*a+3*c
    delta = 2*(a-1)
    co = [cos_interval(k, N) for k in range(N)]
    lo = hi = sources = 0
    for q, p in product(range(N), repeat=2):
        if ((a-1)*q-b*p) % N or ((a-1)*p-c*q) % N:
            continue
        sources += 1
        if q == p == 0:
            lo += B
            hi += B
            continue
        u, v = q, p
        low = high = 0
        for _ in range(m):
            low += 2*SCALE-co[u][1]-co[v][1]
            high += 2*SCALE-co[u][0]-co[v][0]
            u, v = cat((u, v))
            u, v = u % N, v % N
        assert (u, v) == (q, p)
        assert 0 < low <= high <= 4*SCALE*m
        # K3 is decreasing by its positive Laplace representation.
        lo += k3(high)[0]
        hi += k3(low)[1]
    d1 = gcd(a-1, c)
    assert delta % d1 == 0
    assert sources == gcd(N, d1)*gcd(N, delta//d1)
    lo, hi = Q(lo, B), Q(hi, B)
    # As in R8: two-root kick cost <=delta*(exp(4*tau*N*m)-1).
    # Each coordinate moves by <=10^14*tau at *every* date. |K3'|<=1
    # and each of four partial derivatives of V has modulus <=pi<4.
    tau = Q(1, 10**80)
    assert 4*tau*N*m < Q(1, 2)
    err = delta*(8*tau*N*m+16*m*10**14*tau)
    assert lo >= 1 and hi <= sources
    lo -= err
    hi += err
    assert hi-lo < Q(1, 10**20)
    print("P K3 literal N", N, "m", m, "N-torsion", sources,
          "[", show(lo, False), ",", show(hi, True), "]")


if __name__ == "__main__":
    connection()
    graph()
    reflection()
    for N, m in ((3, 4), (5, 6), (9, 8), (11, 12), (17, 16), (19, 18),
                 (21, 24), (25, 30), (31, 30), (35, 36), (37, 36),
                 (41, 40), (47, 48)):
        physical(N, m)
