#!/usr/bin/env python3
"""Finite controls for permutation histograms and reversed intervals.

No randomness, external files or floating point. Uses the rational enclosure
routines of the asynchronous controls, included here for a standalone run.
The exact finite identities do not imply an asymptotic onset.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, gcd, prod

C = Counter()


def histogram():
    # P6: two arbitrary signed features, three labels with repetitions.
    # Omit the common denominator 6**d and average exactly over d!.
    for d in range(1, 7):
        data = {}
        hist = {}
        for h in product(range(3), repeat=d):
            A = sum((j+1)**3*(x+1) for j,x in enumerate(h))
            B = sum((j+3)**2*(x+2) for j,x in enumerate(h))
            x, y = (A**2+B) % 53-23, (B**2+2*A) % 59-27
            a = tuple(h.count(n) for n in range(3))
            w = prod(1+v for v in h)
            data[h] = x,y,w
            hist.setdefault(a,[0,0,0,w])
            u = hist[a]
            u[0] += 1
            u[1] += x
            u[2] += y
            assert u[3] == w
        lhs = 0
        for p in permutations(range(d)):
            for h,(x,y,w) in data.items():
                h1 = tuple(h[j] for j in p)
                lhs += w*x*data[h1][1]
                C["permuted_label_lists"] += 1
        rhs = xx = yy = 0
        for a,(n,x,y,w) in hist.items():
            assert n*prod(factorial(j) for j in a) == factorial(d)
            rhs += Q(w*x*y,n)
            xx += Q(w*x*x,n)
            yy += Q(w*y*y,n)
            C["histograms"] += 1
        assert rhs*factorial(d) == lhs
        assert rhs**2 <= xx*yy
        # Factorial moments of fixed-offset agreements against a
        # partially admissible prescribed row-column correspondence.
        for m in range(d+1):
            for j in range(d+1):
                counts = [sum(p[k]==k for k in range(m))
                          for p in permutations(range(d))]
                num = sum(prod(range(x-j+1,x+1)) for x in counts)
                assert num <= factorial(d)
                C["partial_matching_moments"] += 1

    # P9: (1+sqrt(q/p))^4 >= 16 q/p, exactly in Q(sqrt(q/p)).
    # Difference factors as (z-1)^2(z^2+6z+1), z=sqrt(q/p).
    def conv(a,b):
        out = [0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                out[i+j] += x*y
        return out
    assert conv([1,-2,1],[1,6,1]) == [1,4,-10,4,1]


def frame_labels():
    # For unit labels along four independent axes, a pair of arbitrary
    # centres, and all fourth roots of unity, check the positive deficit
    # from comparisons with the origin in P7. Raw weights are (4,1,1,1,1).
    axis = list(product(range(4), repeat=4))
    gauss = [(1,0),(0,1),(-1,0),(0,-1)]
    for z in axis:
        for u in axis:
            x, y = 4, 0
            deficit = 0
            for j in range(4):
                a,b = gauss[(z[j]+u[j])%4]
                x += a
                y += b
                deficit += (1-a)**2+b*b
            assert 64-x*x-y*y >= 4*deficit
            C["histogram_localizations"] += 1


def ge(x,y):
    # Exact sign test x + y sqrt(2) >= 0.
    if x >= 0:
        return y >= 0 or x*x >= 2*y*y
    return y > 0 and 2*y*y >= x*x


def maxroot(a,b):
    return a if ge(a[0]-b[0],a[1]-b[1]) else b


def coord(q,p):
    # Twice the absolute expanded coordinate.
    return (2*q,p) if ge(2*q,p) else (-2*q,-p)


def radii(q,p,Q0,P0):
    return tuple(maxroot(coord(q,s*p),coord(Q0,s*P0)) for s in (1,-1))


def cones():
    # Four coordinates, including modes where different copies
    # dominate each cone. Perturb both output chords by h/scale.
    for u in product(range(-4,5), repeat=4):
        h = max(map(abs,u))
        if not h:
            continue
        q,p,a,b = [200*x for x in u]
        pos,neg = radii(q,p,a,b)
        s = 1 if ge(pos[0]-neg[0],pos[1]-neg[1]) else -1
        r = maxroot(pos,neg)
        for x,y,z,w in product((-h,h),repeat=4):
            pos2, neg2 = radii(3*q+s*2*p+x, s*4*q+3*p+y,
                               3*a+s*2*b+z, s*4*a+3*b+w)
            assert ge(s*(pos2[0]-neg2[0]),s*(pos2[1]-neg2[1]))
            r2 = maxroot(pos2,neg2)
            assert ge(r2[0]-5*r[0],r2[1]-5*r[1])
            assert ge(7*r[0]-r2[0],7*r[1]-r2[1])
            C["four_coordinate_cones"] += 1


def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def kron(A,B):
    return [[x*y for x in row for y in col] for row in A for col in B]


def transpose(A):
    return [list(x) for x in zip(*A)]


def word(X):
    A = X[0]
    for B in X[1:]:
        A = mm(B,A)
    return A


def tr(X):
    return sum(X[i][i] for i in range(len(X)))


def reverse():
    # V4 chronology, fully noncommuting real matrices in both arms,
    # using every mask omission pattern up to six dates.
    I = [[1,0],[0,1]]
    def M(j,k):
        return [[2*j-k,3*j+7*k],[4*j*k+1,j-6*k]]
    for m in range(1,7):
        T = [M(j+1,2) for j in range(m)]
        U = [M(j-1,5) for j in range(m)]
        for flags in product((0,1),repeat=m):
            A = [M(j,4) if flags[j] else I for j in range(m)]
            B = [M(j,3) if flags[(-j)%m] else I for j in range(m)]
            lhs = tr(word([mm(t,a) for t,a in zip(T,A)]))*tr(
                    word([mm(u,b) for u,b in zip(U,B)]))
            steps = []
            for j in range(m):
                # Input of reversed arm before this step is y_{-j}.
                steps.append(kron(mm(T[j],A[j]),
                       mm(transpose(U[(-j-1)%m]),transpose(B[(-j)%m]))))
            assert lhs == tr(word(steps))
            C["reverse_words"] += 1


def marginal_majorization():
    # V10 plus the squarefree rescaling, for a concrete correlated
    # array of row and column totals with independence within each list.
    # The offset order is reversed in the second list.
    m = 3
    weight = Counter()
    marg = Counter()
    for b in product((0,1), repeat=m*m):
        x = tuple(sum(b[i*m+j] for j in range(m)) for i in range(m))
        y = tuple(sum(b[i*m+(-j)%m] for i in range(m)) for j in range(m))
        weight[x,y] += 1
        marg[x[0]] += 1
    Z = 2**(m*m)
    for E in product((0,1), repeat=m):
        hist = Counter()
        for (x,y),w in weight.items():
            a = tuple(q for j,q in enumerate(x) if E[j])
            b = tuple(q for j,q in enumerate(y) if E[j])
            H = sum(z >= 2 for z in x+y)
            hist[a,b] += 2**H*w
        for (a,b),w in hist.items():
            def weighted(a):
                off = sum(marg[q]*4**(q>=2) for q in marg)
                return prod(marg[q]*4**(q>=2) for q in a)*off**(m-len(a))
            assert w*w*Z**(2*m-2) <= weighted(a)*weighted(b)
            C["weighted_partial_label_events"] += 1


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
    if kind in ("K","exp"):
        assert x >= 0
        x = -x
    y = 0
    for k in reversed(range(DEG+1)):
        if kind == "K":
            c = 2*SCALE//(k+2)
        elif kind == "exp":
            c = SCALE
        elif kind == "cos":
            c = (1, 0, -1, 0)[k % 4]*SCALE
        else:
            assert kind == "sin"
            c = (0, 1, 0, -1)[k % 4]*SCALE
        y = c + (x*y)//(SCALE*(k+1))
    return y


def roots(m):
    # Coordinates are represented in units of the inverse exponent
    # R of Fix(L^m); phases are in units of 1/(2R). R8 of the raw
    # synchronized analytic proof: Q=([X,n_X]+n_q*n_p)/2 mod 1.
    a, b, c = 1, 0, 0
    for _ in range(m):
        a,b,c = 3*a+4*c, 4*a+3*b, 2*a+3*c
    a -= 1
    M = b*c-a*a
    R = M//gcd(a,c)
    X = []
    for q,p in product(range(R), repeat=2):
        n1, t1 = divmod(a*q-b*p,R)
        n2, t2 = divmod(a*p-c*q,R)
        if t1 or t2:
            continue
        angle = (p*n1-q*n2+R*n1*n2) % (2*R)
        x, y, orbit = q, p, []
        for _ in range(m):
            orbit.append((x,y))
            x, y = (3*x-4*y)%R, (-2*x+3*y)%R
        assert (x,y) == (q,p)
        X.append((angle,orbit))
    assert len(X) == M and M <= 1152
    return X,R,M


def physical(m, Ns):
    X,R,M = roots(m)
    assert Q(2*3**35,SCALE)+Q(35**(DEG+1),factorial(DEG+1)) < Q(1,10**55)
    P = pi_scaled()
    cos = [taylor(P*j//R,"cos") for j in range(2*R)]
    V = [[max(0,SCALE-(cos[2*i]+cos[2*k])//2) for k in range(R)]
         for i in range(R)]
    # Decompose all permutations into independent cyclic relabellings
    # of the two roots. Every class here contains a self-inverse
    # representative and therefore its raw totals are real.
    perms = set(permutations(range(m)))
    ident = tuple(range(m))
    flip = tuple((-j)%m for j in range(m))
    averages = {N:[0,0] for N in Ns}
    while perms:
        if ident in perms:
            p = ident
        elif flip in perms:
            p = flip
        else:
            p = min(q for q in perms if all(q[q[j]]==j for j in range(m)))
        assert all(p[p[j]] == j for j in range(m))
        cell = {tuple((p[(j+a)%m]+b)%m for j in range(m))
                for a,b in product(range(m),repeat=2)}
        assert cell.issubset(perms)
        perms -= cell
        C["permutations_covered"] += len(cell)
        byloss = {}
        permuted = [[x[j] for j in p] for _,x in X]
        for i,(a,A) in enumerate(X):
            for j in range(i+1):
                b = X[j][0]
                S = sum(V[(q-x)%R][(p0-y)%R]
                        for (q,p0),(x,y) in zip(A,permuted[j]))
                if S not in byloss:
                    byloss[S] = Counter()
                byloss[S][(a-b)%(2*R)] += 1 if i==j else 2
        assert sum(sum(d.values()) for d in byloss.values()) == M*M
        C["ordered_class_pairs"] += M*M
        vals = {N:[0,0,0] for N in Ns}
        for S,dist in byloss.items():
            k = taylor(S,"K")
            g = taylor(S//3,"exp")
            for N in Ns:
                w = sum(t*cos[(N*l)%(2*R)] for l,t in dist.items())
                vals[N][0] += w
                vals[N][1] += w*g
                vals[N][2] += w*k
        for N,(p0,g,k) in vals.items():
            assert N%2 and m<=4
            torsion = sum((N*orb[0][0])%R == (N*orb[0][1])%R == 0
                          for _,orb in X)
            assert abs(Q(p0,M*SCALE)-torsion) <= M*Q(1,10**51)
            # As in the asynchronous replay, all trig arguments move
            # <5/SCALE, and rounding/Taylor errors cost <10^-51 per
            # bare summand including exp(-S/3), K2(S) (1-Lipschitz).
            # At the literal pin, OT §§7–8 and D0 add amplitude
            # M*(exp(4*tau*N*m)-1), position shifts <=1e14*tau at
            # each date and partial derivatives bounded by 4.
            tau = Q(1,10**80)
            assert 4*tau*N*m < Q(1,2)
            err = M*(Q(1,10**51)+8*tau*N*m+16*m*10**14*tau)
            assert err < Q(1,10**35)
            def fmt(x,up):
                y = x*10**15
                n = -(-y//1) if up else y//1
                sign = "-" if n < 0 else ""
                return f"{sign}{abs(n)//10**15}.{abs(n)%10**15:015d}"
            def show(x,e0):
                return "["+fmt(x-e0,False)+","+fmt(x+e0,True)+"]"
            g0, k0 = Q(g,M*SCALE**2), Q(k,M*SCALE**2)
            averages[N][0] += len(cell)*g0**2
            averages[N][1] += len(cell)*k0**2
            assert abs(g0) <= M+1 and abs(k0) <= M+1
            C["physical_response_intervals"] += 2
            print(f"N={N} m={m} perm={p} multiplicity={len(cell)}",
                  "t=1/3", show(g0,err), "K2", show(k0,err))
    for N, (ag,ak) in averages.items():
        assert (2*M+3)*Q(1,10**35) < Q(1,10**30)
        print(f"N={N} m={m} permutation mean-square",
              "t=1/3", show(ag/factorial(m),Q(1,10**30)),
              "K2", show(ak/factorial(m),Q(1,10**30)))
        C["physical_square_intervals"] += 2


if __name__ == "__main__":
    histogram()
    frame_labels()
    cones()
    reverse()
    marginal_majorization()
    physical(2,(3,5))
    physical(3,(3,5,7))
    physical(4,(3,5,7,11,17))
    for key,value in sorted(C.items()):
        print(key, value)
    print("PASS: integer/rational and outward physical interval controls")
