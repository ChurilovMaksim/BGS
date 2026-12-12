#!/usr/bin/env python3
"""Exact controls for angular baselines J1-J11. Standard library only.

The algebraic fixtures test cone orientation, dilation, exterior products and
one centered telescoping insertion. They are NOT an asymptotic proof. The last
part encloses actual finite complete-rooted K2 totals at the literal coupling
with and without time-varying phases, using R8's bare autocorrelation identity.
Only integer and rational arithmetic is used, including the displayed digits.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod

C = Counter()


def ge_sqrt2(x, y):
    """x + y sqrt(2) >= 0."""
    if x >= 0:
        return y >= 0 or x*x >= 2*y*y
    return y > 0 and 2*y*y >= x*x


def cones():
    # r=|q|+|p|/sqrt(2); sign(q p) selects the two cones.
    # Perturb both before and after the linear step by at most .01*r
    # per coordinate, a wider unwrapped envelope than in J5.
    for a, b in product(range(-18, 19), repeat=2):
        h = max(abs(a), abs(b))
        if not h:
            continue
        q, p = 200*a, 200*b
        for x, y, z, w in product((-h, 0, h), repeat=4):
            u, v = q+x, p+y
            s = 1 if a*b >= 0 else -1
            Q0, P0 = 3*u+s*2*v+z, s*4*u+3*v+w
            assert s*Q0*P0 > 0
            assert ge_sqrt2(2*(abs(Q0)-5*abs(q)), abs(P0)-5*abs(p))
            C["cone_paths"] += 1


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def mul(A, B):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*B)]
            for row in A]


def scale(a, A):
    return [[a*x for x in row] for row in A]


def plus(A, B):
    return [[a+b for a, b in zip(u, v)] for u, v in zip(A, B)]


def transpose(A):
    return list(zip(*A))


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def word(A):
    out = ident(len(A[0]))
    for T in A:
        out = mul(T, out)
    return out


def hs2(A):
    return sum(x*x for r in A for x in r)


def dilation():
    # Two blocks of the rational rotation (3,4; -4,3)/5 times
    # diagonal defects. The first two input coordinates can only land
    # in the first two output coordinates; check J6 with zero leakage.
    U = [[3, 4, 0, 0], [-4, 3, 0, 0], [0, 0, 3, 4], [0, 0, -4, 3]]
    assert mul(transpose(U), U) == scale(25, ident(4))
    for d in product((0, 3, 4, 5), repeat=4):
        M = [[a*b for a, b in zip(row, d)] for row in U]
        for x in product((-1, 0, 1), repeat=4):
            y = [sum(a*b for a, b in zip(row, x)) for row in M]
            loss = 625*sum(a*a for a in x)-sum(a*a for a in y)
            assert loss == 25*sum((25-v*v)*u*u for u, v in zip(x, d))
            assert (625*sum(a*a for a in x[:2])
                    <= sum(a*a for a in y[:2])+loss)
            assert sum(a*a for a in y[2:]) <= 625*sum(a*a for a in x[2:])
            C["dilations"] += 1


def exterior(A, p):
    idx = list(combinations(range(len(A)), p))
    perms = []
    for pi in permutations(range(p)):
        sign = (-1)**sum(pi[i] > pi[j] for j in range(p) for i in range(j))
        perms.append((sign, pi))
    def det(rows, cols):
        return sum(s*prod(A[i][cols[pi[j]]] for j, i in enumerate(rows))
                   for s, pi in perms)
    return [[det(i, j) for j in idx] for i in idx]


def ranks():
    # At most k-1 unattenuated inputs per full block, and every other
    # singular value 3/5. Integer matrices are scaled by 5*n.
    n = 6
    for k in (1, 2, 3):
        p = 2*k
        for missing in range(32):
            F, G = ident(n), ident(comb(n, p))
            full = 0
            for j in range(5):
                v = [1 if ((i+1)*(j+2)) % 7 < 3 else -1 for i in range(n)]
                H = [[n*(i == l)-2*v[i]*v[l] for l in range(n)] for i in range(n)]
                assert mul(transpose(H), H) == scale(n*n, ident(n))
                gap = (missing >> j) & 1
                full += 1-gap
                d = [5 if gap or (i+j) % n < k-1 else 3 for i in range(n)]
                T = [[x*a for x, a in zip(row, d)] for row in H]
                F = mul(T, F)
                G = mul(exterior(T, p), G)
                assert exterior(F, p) == G
                bound = Q(3, 5)**(2*k*full)*comb(n, p)
                assert Q(hs2(G), (5*n)**(2*p*(j+1))) <= bound
                C["exterior_steps"] += 1


def centered():
    # Exact noncommuting 2x2 controls, common mean 1, centered signs +/-Z.
    Z = [[1, 0], [0, -1]]
    I = ident(2)
    t = Q(1, 17)
    A = [scale(Q(1, 5), [[3, -4], [4, 3]]), [[0, 1], [-1, 0]]]
    for q in range(1, 8):
        for bits in product((0, 1), repeat=q):
            B = [A[b] for b in bits]
            Y = [(-1)**(j+bits[j]) for j in range(q)]
            damp = [mul(U, plus(scale(1-t, I), scale(-t*y, Z)))
                    for U, y in zip(B, Y)]
            mean = [scale(1-t, U) for U in B]
            prefix, vectors, first, tel = I, [], 0, 0
            for j in range(q):
                V = mul(transpose(prefix), mul(Z, prefix))
                vectors.append(V)
                direct = B[:j]+[mul(B[j], Z)]+B[j+1:]
                assert word(direct) == mul(word(B), V)
                first += Y[j]*tr(word(direct))
                tel += -t*Y[j]*tr(word(damp[:j]+[mul(B[j], Z)]+mean[j+1:]))
                prefix = mul(B[j], prefix)
            assert tel == tr(word(damp))-tr(word(mean))
            assert first == sum(y*tr(mul(word(B), V))
                                for y, V in zip(Y, vectors))
            gram = [[Q(tr(mul(transpose(u), v)), 2) for v in vectors]
                    for u in vectors]
            cap = max(sum(map(abs, row)) for row in gram)
            observed = sum(abs(tr(mul(word(B), v))) for v in vectors)
            assert observed**2 <= 4*q*cap
            C["centered_windows"] += 1


# Fixed-point rational Taylor enclosures, including the damping integral.
SCALE = 10**80
DEG = 260


def pi_scaled():
    def atan(n):
        a = sum(Q((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(65))
        return a-Q(1, 131*n**131), a
    a, b = atan(5)
    c, d = atan(239)
    # Machin: tan(4 atan(1/5))=120/119.
    assert (Q(120,119)-Q(1,239))/(1+Q(120,119*239)) == 1
    lo, hi = 16*a-4*d, 16*b-4*c
    p = int(lo*SCALE//1)
    assert 3 < lo < hi < 4 and hi*SCALE-p < 2
    return p


def taylor(x, kind):
    # x is an integer, the actual argument is x/SCALE. At each descending
    # Horner step the recurrence has rounding error <2/SCALE. The sum of
    # its amplification factors is at most exp(35)<3**35; degree-260
    # Taylor remainders use derivatives <=1 of cosine, sine and K2 on
    # nonnegative arguments (for sin/cos this holds also for negative).
    assert abs(x) <= 35*SCALE
    if kind == "K":
        assert x >= 0
        x = -x
    y = 0
    for k in reversed(range(DEG+1)):
        if kind == "K":
            c = 2*SCALE//(k+2)
        elif kind == "cos":
            c = (1, 0, -1, 0)[k % 4]*SCALE
        else:
            assert kind == "sin"
            c = (0, 1, 0, -1)[k % 4]*SCALE
        y = c + (x*y)//(SCALE*(k+1))
    return y


def physical(N, m):
    # Weights a_j^0=exp(i sin(2*pi*(qx-qy))/(4*(j+1))) or 1, with V0.
    # At tau=0 the weight is a function of the displacement alone. R8's
    # exact odd quadratic polarization leaves precisely the N-torsion
    # points in Fix(L^m), each with coefficient 1. Opposite points give
    # conjugate terms. In the physical expression exchanging x and y
    # still conjugates, so the intervals below are real.
    assert N % 2 == 1 and m <= 16
    assert (Q(2*3**35, SCALE)+Q(35**(DEG+1), factorial(DEG+1))
            < Q(1, 10**55))
    P = pi_scaled()
    sn = [taylor(2*P*j//N, "sin") for j in range(N)]
    cs = [taylor(2*P*j//N, "cos") for j in range(N)]
    a, b, c = 1, 0, 0
    for _ in range(m):
        a, b, c = 3*a+4*c, 4*a+3*b, 2*a+3*c
    den = 2*(a-1)
    baseline = krit = plain = count = 0
    for q, p in product(range(N), repeat=2):
        if ((a-1)*q-b*p) % N or ((a-1)*p-c*q) % N:
            continue
        count += 1
        S, phase, u, v = 0, 0, q, p
        for j in range(m):
            S += SCALE - (cs[u]+cs[v])//2
            phase += sn[u]//(4*(j+1))
            u, v = (3*u-4*v) % N, (-2*u+3*v) % N
        assert (u, v) == (q, p)
        K = taylor(max(0, S), "K")
        angle = taylor(phase, "cos")
        baseline += angle
        plain += K
        krit += K*angle
    d = gcd(a-1, c)
    assert den % d == 0 and count == gcd(N, d)*gcd(N, den//d)
    # Each input trig arg differs by <5/SCALE. All real derivatives
    # of sin and cos and K2's first derivative have modulus <=1 in use.
    # <=16 additions and a single product therefore cost <1e-51 per
    # torsion point (including all the fixed-point divisions).
    # For the literal pin, OT §§7-8 give den*(exp(4 tau Nm)-1)
    # for all translated terms containing a kick. D0 moves each of four
    # physical coordinates at each date by <=10^14*tau. Each derivative
    # of a_j^0 exp(-t V0) has modulus <=pi/2+pi<5 for t in [0,1].
    # Telescoping and the unit mass of 2t dt give the same uniform error.
    tau = Q(1, 10**80)
    assert 4*tau*N*m < Q(1,2)
    error = count*Q(1,10**51) + den*(8*tau*N*m+20*m*10**14*tau)
    assert error < Q(1,10**35)
    def out(x, up):
        n = x*10**16
        v = -int(-n//1) if up else int(n//1)
        return f"{v//10**16}.{v%10**16:016d}"
    def show(x):
        assert x > error
        return "[" + out(x-error, False) + "," + out(x+error, True) + "]"
    print(f"N={N} m={m} torsion={count}",
          "plain K2", show(Q(plain,SCALE)),
          "angular L0", show(Q(baseline,SCALE)),
          "angular K2", show(Q(krit,SCALE**2)))


if __name__ == "__main__":
    cones()
    dilation()
    ranks()
    centered()
    for key, val in sorted(C.items()):
        print(key, val)
    for N, m in ((3, 4), (5, 6), (7, 3), (9, 8), (11, 12), (17, 16), (19, 16)):
        physical(N, m)
    print("PASS (integer/rational controls and outward real intervals)")
