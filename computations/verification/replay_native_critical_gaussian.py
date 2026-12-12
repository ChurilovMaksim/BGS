"""Exact finite tests of Gaussian graph multipliers, triangularity and critical products.

The rational moving frames are synthetic symplectic models, not samples of
the physical kernel or a proof of the analytic asymptotic.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from collections import Counter
from math import comb

stats = Counter()
zero,one = F(0),F(1)


def matmul(a,b):
    return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2))
                       for j in range(2)) for i in range(2))


def inv(a):
    assert a[0][0]*a[1][1]-a[0][1]*a[1][0] == 1
    return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))


def data(i,seed):
    u = -F(707+((i*3+seed)%7-3),1000)
    s = F(707+((i+seed*3)%9-4),1000)
    a = F(1000+(i*5+seed)%7,1000)
    b = 1/(a*(s-u))
    E = ((a,b),(a*u,b*s))
    inv(E)
    return u,s,a,b,E


def even_moment(n,var):
    if n%2:
        return zero
    ans=one
    for j in range(1,n,2):
        ans *= j*var
    return ans


def gauss(n,t,var):
    p = tuple(comb(n,k)*t**k*even_moment(n-k,var) for k in range(n+1))
    assert p[-1] == t**n
    assert all(not a or (n-k)%2==0 for k,a in enumerate(p))
    return p


def check_moment_rec(t,var):
    g = [gauss(n,t,var) for n in range(7)]
    for n in range(2,7):
        a,b=g[n-1],g[n-2]
        rec = tuple((t*a[k-1] if k else zero) +
                    ((n-1)*var*b[k] if k<len(b) else zero) for k in range(n+1))
        assert rec==g[n]
        stats["Gaussian Hermite recurrences"] += 1
    # Test that the even normalization changes no nonconstant coefficient,
    # and kills the constant of the normalized perturbation at the output.
    var_test = F(5,14)
    for k in (1,2,3,4,6):
        p = list(g[k])
        mu = sum(coef*even_moment(i,var_test) for i,coef in enumerate(p))
        p[0] -= mu
        assert p[-1] == t**k
        assert sum(coef*even_moment(i,var_test) for i,coef in enumerate(p))==0
        assert (mu==0) == bool(k%2)
        stats["normalized polynomial jets"] += 1



def main():
    for seed in range(12):
        E0 = data(0,seed)[-1]
        prev = ((one,zero),(zero,one))
        rprod = Rprod = Lprod = one
        force = zero
        for i in range(32):
            u,s,a,b,E = data(i,seed)
            U,S,Aq,Bq,G = data(i+1,seed)
            r = F(5828+((i*7+seed*5)%13-6),1000)
            tR, tL = a/(r*Aq), Bq/(r*b)
            B = (s-u)/(one/tR-tL)
            A = u+B/tR
            C = B*tR-U
            assert 0 < tR < F(18,100) and 0 < tL < F(18,100)
            assert A>0 and C>0 and A*C>B*B and B>0
            assert B/(A-u) == tR and B/(C+S)==tL
            assert -C+B*B/(A-u)==U and A-B*B/(C+S)==s
            jac = ((A/B,-1/B),(B-C*A/B,C/B))
            assert jac == matmul(matmul(G,((r,zero),(zero,1/r))),inv(E))
            stats["symplectic Riccati transfers"] += 1
            check_moment_rec(tR,1/(2*(A-u)))
            check_moment_rec(tL,1/(2*(C+S)))
            prev = matmul(jac,prev)
            rprod *= r
            Rprod *= tR
            Lprod *= tL
            assert Rprod * rprod == E0[0][0]/Aq
            assert Lprod * rprod == Bq/E0[0][1]
            assert prev == matmul(matmul(G,((rprod,zero),(zero,1/rprod))),inv(E0))
            assert max(sum(abs(q) for q in row) for row in inv(prev))*Rprod < 4
            assert max(sum(abs(q) for q in row) for row in prev)*Lprod < 4
            force = one + r*tR*force
            assert F(98,100)*(i+1) <= force <= F(102,100)*(i+1)
            if Rprod*rprod != one:
                stats["omitted right endpoint rejected"] += 1
            if Lprod*rprod != one:
                stats["omitted left endpoint rejected"] += 1
            stats["two-sided critical product controls"] += 1

    assert F(172,1000)*F(5829,1000)>1
    assert F(18,100)**3 * F(5829,1000)**2 < 1
    assert F(18,100)**2 * F(5829,1000) < 1
    assert F(18,100)*F(5829,1000)/5 < 1
    print(dict(stats))


if __name__ == '__main__':
    main()
