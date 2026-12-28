"""TRACE-2006: exact finite Gaussian-free controls for one native echo readout.

Haar covariance/mask calculus: rational exhaustive U(2), finite
permutation/flat second-moment mixtures through dimension 5, differential
Casimir/gradient at a rational complex unitary, ordered-window handling and
an exact modular phase-independent echo check. No asymptotic simulation,
BGS closure, or validation of a native tensor spectral gap is claimed.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import permutations, product


def double_center(a):
    n = len(a)
    r = [sum(row, F()) / n for row in a]
    c = [sum((a[i][j] for i in range(n)), F()) / n for j in range(n)]
    m = sum(r, F()) / n
    return [[a[i][j] - r[i] - c[j] + m for j in range(n)] for i in range(n)]


def haar_var(a):
    n = len(a)
    p = double_center(a)
    return sum((x*x for row in p for x in row), F()) / (n*n - 1)


def permutation_flat_exact(a):
    """This finite mixture matches entry-square covariance, NOT full Haar."""
    n = len(a)
    mu = sum((sum(row) for row in a), F()) / n
    vals = [sum(a[i][j] for i, j in enumerate(pi)) for pi in permutations(range(n))]
    assert sum(vals, F()) / len(vals) == mu
    return sum(((v-mu)**2 for v in vals), F()) / ((n+1)*len(vals))


def finite_masks():
    b = 0
    for n in (2, 3):
        for bits in range(1 << (n*n)):
            a = [[F((bits >> (i*n+j)) & 1) for j in range(n)] for i in range(n)]
            assert permutation_flat_exact(a) == haar_var(a)
            if n == 2:
                # Actual complex Haar U2 entry squares are [x,1-x;1-x,x], x uniform.
                t = a[0][0]-a[0][1]-a[1][0]+a[1][1]
                s = sum((sum(row) for row in a), F())
                assert t*t/12 == haar_var(a)
                for p in (2, 4, 6, 8):
                    moment = t**p / (2**p*(p+1))
                    assert moment <= F((2*p)**p, 2**p)*s**(p//2)
            b += 1
    for n in range(2, 6):
        a = [[F((5*i-7*j+3*i*j) % 17-8, 3+i+j) for j in range(n)] for i in range(n)]
        assert permutation_flat_exact(a) == haar_var(a)
        # Add arbitrary row and column functions: exact bistochastic cancellation.
        a2 = [[a[i][j]+F(7*i, n+1)-F(3*j, 2) for j in range(n)] for i in range(n)]
        assert double_center(a2) == double_center(a)
    for n in (4, 5, 40, 41):
        a = [[F((i<n//2) == (j<n//2)) for j in range(n)] for i in range(n)]
        target = F(4*(n//2)**2*(n-n//2)**2, n*n*(n*n-1))
        assert haar_var(a) == target
        assert target >= F(1, 5)
    return b


# Commutative rational complex pairs keep the differential check completely exact.
z0 = F(), F()
z1 = F(1), F()
zi = F(), F(1)


def add(z, t):
    return z[0]+t[0], z[1]+t[1]


def neg(z):
    return -z[0], -z[1]


def mul(z, t):
    return z[0]*t[0]-z[1]*t[1], z[0]*t[1]+z[1]*t[0]


def reprod(z, t):
    return z[0]*t[0]+z[1]*t[1]


def dot(row, col):
    q = z0
    for a, b in zip(row, col):
        q = add(q, mul(a, b))
    return q


def mm(a, b):
    return [[dot(row, col) for col in zip(*b)] for row in a]


def dag(a):
    return [[(z[0], -z[1]) for z in col] for col in zip(*a)]


def ident(n):
    return [[z1 if i == j else z0 for j in range(n)] for i in range(n)]


def diag(v):
    return [[v[i] if i == j else z0 for j in range(len(v))] for i in range(len(v))]


def differential_and_echo():
    n = 3
    y = ident(n)
    for i, j, t in ((0, 1, F(1, 3)), (0, 2, F(1, 2)), (1, 2, F(2, 3))):
        g = ident(n)
        x, h = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        g[i][i] = g[j][j] = (x, F())
        g[i][j] = mul((h,F()), (F(3,5),F(4,5)))
        g[j][i] = neg((g[i][j][0],-g[i][j][1]))
        y = mm(g, y)
    assert mm(y,dag(y)) == ident(n)
    basis = []
    for i in range(n):
        h = [[z0 for _ in range(n)] for _ in range(n)]
        h[i][i] = zi
        basis.append((h,F(1)))
        for j in range(i):
            for x in (z1, zi):
                h = [[z0 for _ in range(n)] for _ in range(n)]
                h[i][j], h[j][i] = x, neg((x[0], -x[1]))
                basis.append((h,F(1,2)))
    jets = [(w,mm(h,y),mm(h,mm(h,y))) for h,w in basis]
    for i,j in product(range(n),repeat=2):
        u = y[i][j]
        d2 = sum(w*2*(reprod(d[i][j],d[i][j])+reprod(u,dd[i][j])) for w,d,dd in jets)
        assert d2 == 2-2*n*reprod(u,u)
    for mask in range(0,512,7):
        a = [(i,j) for i,j in product(range(n),repeat=2) if mask>>(i*n+j)&1]
        h = sum((reprod(y[i][j],y[i][j]) for i,j in a), F())
        grad = sum(w*(2*sum((reprod(y[i][j],d[i][j]) for i,j in a), F()))**2
                   for w,d,_ in jets)
        assert grad <= 4*h
    d = [(F(3,5),F(4,5)),(F(5,13),-F(12,13)),zi]
    dm = [z1]*n
    for _ in range(8):
        dm = [mul(x,t) for x,t in zip(dm,d)]
        w = mm(mm(mm(diag(dm),y),dag(diag(dm))),dag(y))
        trace = dot([z1]*n,[w[i][i] for i in range(n)])
        pairs = z0
        for i,j in product(range(n),repeat=2):
            c = reprod(y[i][j],y[i][j])
            phase = mul(dm[i],(dm[j][0],-dm[j][1]))
            pairs = add(pairs,mul((c,F()),phase))
        assert trace == pairs


def dyadic():
    for s in range(1,78):
        total = 1 << (s-1).bit_length()
        for k in range(s+1):
            # binary prefixes decompose into at most one node per scale
            pos, covered, levels = 0, [], set()
            for h in range(total.bit_length()-1,-1,-1):
                if (k>>h)&1:
                    step = 1 << h
                    assert pos % step == 0 and h not in levels
                    levels.add(h)
                    covered.extend(range(pos, pos+step))
                    pos += step
            assert covered == list(range(k))
    # Angular ties and wraparound: every circular short arc uses <=3 equal cells.
    for L in (3,7,11,30):
        # rational circumference proxy 22/7*2, ceiling exactly as for 2pi on these L
        M = (44*L + 6)//7
        assert F(44,7*M) <= F(1,L) < F(88,7*M)


if __name__ == "__main__":
    n = finite_masks()
    differential_and_echo()
    dyadic()
    print(f"PASS: {n} exhaustive U(2)/U(3) binary covariance masks; signed masks, "
          "row/column shifts, Haar U2 through eighth moment, adversarial two-atom counts.")
    print("PASS: exact rational complex U(3) Laplacian/gradient and eight full echo identities; "
          "all dyadic prefixes for 1..77 labels and moving/wrapped interval cell budgets.")
    print("Finite normalization and controls only; no native asymptotic is computationally proved.")
