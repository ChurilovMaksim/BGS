"""Finite guards for raw_uniform_chord_gap G1-G10. Python standard library.

The exact N=5 matrix is a nontrivial arithmetic *comparison*, not the
literal kick. The symbol/alias guards and finite-size lower bound concern
the actual kick. This script does not test an unknown asymptotic onset.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from collections import Counter



def physical():
    # OT (2.3) modular symbol, using the *unshifted* r(q).
    # Real part on (1,0), modulus on (0,1), unaliased min of the three
    # gradient harmonics of (5.2), all determined by r alone.
    r = {0: F(1)}
    for j, c in [(1, F(1, 2)), (7, -F(1, 2)),
                 (6, -F(1, 4)), (8, -F(1, 4))]:
        r[j] = r[-j] = c
    assert sum(map(abs, r.values())) == 4
    for N in range(3, 22, 2):
        coeff = lambda t: sum(c for k, c in r.items() if (k-t) % N == 0)
        q = coeff(1)/10 + sum(F(1, 2) for k in (-7, 7) if (k-1)%N == 0)
        p = coeff(0)/200
        if N == 7:
            assert q == p == 0 and all(not coeff(t) for t in range(7))
        else:
            assert min(q, p) >= F(1, 400)
            if N >= 11:
                assert q == F(1, 20) and p == F(1, 200)
    assert min(r[1]/10, r[0]/200, r[1]/200) >= F(1, 400)

    # G11: list *all* nonzero determinant pairs in the four harmonics.
    pairs = {l: [(j, k) for j in sorted(r) for k in sorted(r)
                 if j < k and j+k == l] for l in (8, 13, 14, 15)}
    assert pairs == {8: [(0, 8), (1, 7)], 13: [(6, 7)],
                     14: [(6, 8)], 15: [(7, 8)]}
    assert min(abs(c)/200 for c in r.values()) == F(1, 800)
    eps = F(1, 1000)
    assert 17*eps < 1
    basic = 6**4 * (4*eps/800)**2
    second = 6**4 * (36*16*(1-eps)*(1-7*eps)/400**2
                     -64*8**2*7*eps**2/(200*800))
    assert min(basic, second) > F(1, 10**8)
    tau = F(1, 10**80)
    err = 2*10**40*tau
    assert F(1, 10**8)-4*10**7*err-2*err**2 > F(1, 10**9)
    assert F(1, 16*400)*4-10**42*tau > F(1, 10**4)
    # G9: at N*tau<=1e-7 the column tail relative to tau*|r|
    # is <= 520 N*tau. Here pi<22/7 in the first commutator bound.
    assert 2*F(22,7)*20<130 and 4*F(1, 10**7) < F(1, 2)
    assert F(1,400)-520*F(1,10**7)>F(1,500)
    print("literal: 10 odd alias checks N=3:2:21, G11 determinant pairs", pairs)


# Exact Q(zeta_5) arithmetic via Z[t]/(t^5-1), identifying constant-vector
# differences with zero (Phi_5). H=sqrt(5)*K, so no division is needed.
N = 5
zero = (0,)*N
index = list(range(N))
labels = list(product(index, repeat=2))
def root(j):
    return tuple(int(i == j % N) for i in index)
one = root(0)
def add(x, y):
    return tuple(a+b for a, b in zip(x, y))
def scalar(x, n):
    return tuple(a*n for a in x)
def reduce(x):
    return tuple(t-x[-1] for t in x)
def times(x, y):
    if x == zero or y == zero:
        return zero
    a, b, c, d, e = x
    A, B, C, D, E = y
    return (a*A+b*E+c*D+d*C+e*B, a*B+b*A+c*E+d*D+e*C,
            a*C+b*B+c*A+d*E+e*D, a*D+b*C+c*B+d*A+e*E,
            a*E+b*D+c*C+d*B+e*A)
def star(x):
    return x[:1]+x[:0:-1]
def normsq(x):
    return reduce(times(x, star(x)))
def total(values):
    t = zero
    for a in values:
        t = add(t, a)
    return reduce(t)
def matrix(f):
    return tuple(tuple(f(i, j) for j in index) for i in index)
def adj(A):
    return matrix(lambda i,j: star(A[j][i]))
def mul(A, B):
    return matrix(lambda i,j: total(times(A[i][k], B[k][j]) for k in index))
def scale(A, x):
    return matrix(lambda i,j: reduce(times(A[i][j], x)))
def trace(A):
    return total(A[i][i] for i in index)
def bracket(n, r):
    return n[1]*r[0]-n[0]*r[1]
def plus(n, r):
    return tuple((a+b)%N for a,b in zip(n,r))


def compare():
    # Modular Weyls T_n differ from the physical W_n by a sign, invisible
    # to Ad and P, and appearing identically on both sides of (G5).
    W = {(q,p): matrix(lambda i,j:
        root(q*(i+3*p)) if j==(i+p)%N else zero) for q,p in labels}
    I = W[0,0]
    H = matrix(lambda i,j: root(i**3+i*j+j**3))
    assert mul(H, adj(H)) == scale(I, scalar(one, N))
    V = {n: mul(H, W[n]) for n in labels}
    K = {n: mul(V[n], adj(H)) for n in labels}  # N K W_n K*
    shifts = {n: mul(mul(W[n], H), adj(W[n])) for n in labels}
    P = {(r,n): normsq(trace(mul(adj(W[r]), K[n]))) for n in labels for r in labels}
    den = N**4  # numerator convention for P
    for n in labels:
        assert total(P[r,n] for r in labels) == scalar(one, den)
        assert total(P[n,r] for r in labels) == scalar(one, den)
    assert P[(0,0),(0,0)] == scalar(one, den)
    assert any(p not in [zero, scalar(one, den)] for p in P.values())
    F0 = matrix(lambda i,j: root(i*j))
    for n in labels:
        T = mul(mul(F0,W[n]),adj(F0))
        col = [normsq(trace(mul(adj(W[r]),T))) for r in labels]
        assert col.count(zero)==24 and col.count(scalar(one, den))==1

    f = {r: 1+2*r[0]-3*r[1]+r[0]*r[1] for r in labels}
    pt = {n: total(scalar(P[r,n], f[r]) for r in labels) for n in labels}
    energy = reduce(add(scalar(one, den**2 * sum(x*x for x in f.values())),
                         scalar(total(normsq(v) for v in pt.values()), -1)))
    # Conditional variance identity (G3) multiplied by den^3.
    defect = total(times(P[r,n],normsq(add(scalar(one,den*f[r]),scalar(pt[n],-1))))
                   for r in labels for n in labels)
    assert defect == scalar(energy,den)
    comm = zero
    for n in labels:
        left = mul(H, adj(shifts[n]))
        for r in labels:
            A = mul(mul(K[n], W[r]), adj(K[n])) # N^2 A_n W_r
            echo = mul(mul(left, shifts[plus(n,r)]),adj(shifts[r]))
            assert A == scale(mul(echo, W[r]),root(bracket(n,r)))
            # Sum over shifts and output: commutator Parseval=2 |G| E.
            for d in labels:
                s = plus(r,d)
                # tr(W_s^* A) from the single nonzero diagonal of W_s.
                tr = total(times(star(W[s][j][(j+s[1])%N]),
                                 A[j][(j+s[1])%N]) for j in index)
                comm = add(comm, scalar(normsq(tr),(f[s]-f[r])**2))
    # A scaled by N^2, raw trace=N*tr, total N^6 (|G|=N^2).
    assert reduce(comm) == scalar(energy,2)
    # G2. For m=1,2 the denominators on both sides are N^(4m).
    M1 = total(times(normsq(trace(V[n])),normsq(trace(V[n]))) for n in labels)
    assert M1 == total(P[n,n] for n in labels)
    marks = [normsq(trace(mul(V[r],V[s]))) for r in labels for s in labels]
    M2 = total(times(x,x) for x in marks)
    assert M2 == total(times(P[r,s],P[s,r]) for r in labels for s in labels)
    assert total(marks)==scalar(one,N**6)
    print("comparison N=5: 625 exact echoes; 15,625 commutator entries;")
    print("25 + 625 fourth-moment words; bare control: permutation")
    print(" Tr(P),Tr(P^2) numerators in 1,t,t²,t³,t⁴:", M1, M2)
    print(" denominators:", den, den**2)


if __name__=="__main__":
    physical()
    compare()
