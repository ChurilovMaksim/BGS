"""Finite controls for BGS-TRACE-748. Run directly with standard Python 3.

Integers and fractions only: actual free dilation at 7^1,...,7^7, the 44
finite canonical-band inequalities, and a separate 7-dimensional exact Gram
fixture for the physical-projector algebra. The fixture is NOT the pinned
unitary. No estimate of the infinite limit or the dense complement is tested.
"""
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd, isqrt


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def ranks():
    root = 3
    visits = labels = coarse = 0
    for n in range(1, 8):
        N, T = 7**n, 3 * 7**(n - 1)
        if n > 1:
            lifts = [root + k * (N // 7) for k in range(7)
                     if (root + k * (N // 7))**2 % N == 2]
            check(len(lifts) == 1, "unique split root lift")
            root = lifts[0]
        u = (3 + 2 * root) % N
        seen, cycles = bytearray(N), Counter()
        for start in range(N):
            if seen[start]:
                continue
            x, length = start, 0
            while not seen[x]:
                seen[x] = 1
                length += 1
                x = u * x % N
            check(x == start, "cycle returned to its own start")
            cycles[length] += 1
        expected = {3 * 7**k: 2 for k in range(n)}
        expected[1] = 1
        check(cycles == expected, "actual dilation cycles")
        # A length-h permutation cycle contributes once at each h-th root.
        ds = [0] * T
        for h, mult in cycles.items():
            check(T % h == 0, "relative free clock")
            for s in range(0, T, T // h):
                ds[s] += mult
        check(sum(ds) == N and max(ds) == 2*n + 1, "rank or maximum")
        check(3 * sum(d*d for d in ds) == 8*N - 5, "second rank moment")
        check(3 * sum(d**3 for d in ds) == 26*N - 23 - 30*n, "third rank moment")
        for e in range(1, n // 2 + 1):
            q = 7**e
            grouped = [sum(ds[i::q]) for i in range(q)]
            fixed = [gcd(pow(u, a*(T//q), N) - 1, N) for a in range(q)]
            check(all(v * (q // gcd(a, q)) == N for a, v in enumerate(fixed)),
                  "coarse split fixed-point character")
            check(q * sum(d*d for d in grouped) == sum(v*v for v in fixed),
                  "coarse period Parseval")
            check(7*q*sum(d*d for d in grouped) <= 8*N*N, "coarse collision bound")
            coarse += q
        visits += sum(h*c for h, c in cycles.items())
        labels += len(ds)
    check((visits, labels, coarse) == (960799, 411771, 924), "rank coverage")
    return [visits, labels, coarse]


def finite_window():
    least = None
    for n in range(3, 47):
        N = 7**n
        check(10000*N*N < 57*10**80 and 175*N*N < 10**80, "literal telescope")
        # Independent sum of the increasing left half of the squared tent.
        lo, mid = (5*N + 3)//4, (3*N)//2
        b, h = mid - lo + 1, 4*lo - 5*N
        raw = b*h*h + 8*h*(b*(b-1)//2) + 16*(b*(b-1)*(2*b-1)//6)
        sampled = F(32*raw, N**3)
        r = 1 if N % 4 == 3 else -1
        check(sampled == F(8,3) - F(32,3*N*N) - F(8*r,N**3), "sampled tent")
        if n <= 5:
            direct = sum(16*(N-2*abs(2*m-3*N))**2
                         for m in range(lo, 7*N//4+1))
            check(F(direct, N**3) == sampled, "direct sampled tent")
        lower = F(49,50)**2 * F(8*N-5,3*N) * (F(8,3)-F(32,3*N*N)-F(8,N**3))
        check(lower > F(27,4) and F(9,4)-lower < -F(9,2), "finite signed margin")
        least = lower if least is None else min(least, lower)
    check(least is not None, "nonempty finite range")
    return {"dimensions": 44, "min_conservative_lower": str(least)}


# Gaussian integers as (real, imaginary); no machine complex arithmetic.
def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def conj(a):
    return a[0], -a[1]


def scale(k,a):
    return k*a[0], k*a[1]


def norm(a):
    return a[0]**2+a[1]**2


def total(seq):
    a = (0,0)
    for z in seq:
        a = add(a,z)
    return a


def graph_fixture():
    N, L = 7, 28
    blocks = ((0,), (1,), (2,), (3,4,5,6))
    labels = range(4)
    rs = [isqrt(len(B)) for B in blocks]
    check(all(r*r == len(B) for r,B in zip(rs,blocks)), "exact root rank weights")

    def reflection(v):
        d = sum(map(norm,v))
        return d, [[add((d*int(i==j),0),scale(-2,mul(x,conj(y))))
                    for j,y in enumerate(v)] for i,x in enumerate(v)]

    d1,h1 = reflection([(1,1),(2,0),(0,1),(2,1),(-1,1),(1,0),(0,2)])
    d2,h2 = reflection([(0,1),(1,-1),(2,1),(1,0),(0,-2),(2,0),(1,1)])
    den = d1*d2
    B = [[total(mul(h1[i][v],h2[v][j]) for v in range(N))
          for j in range(N)] for i in range(N)]
    check(all(total(mul(conj(B[i][a]),B[i][b]) for i in range(N)) ==
              (den**2*int(a==b),0) for a in range(N) for b in range(N)),
          "unitary Gaussian-rational eigenbasis")
    roots = [(5,0),(3,4),(4,3),(-3,4),(-4,-3),(0,5),(3,4)]
    check(all(norm(z)==25 for z in roots) and len(set(roots))<N, "unit phases; degeneracy")
    # Entries below are numerators. Q_a initially denotes an eigenvector ray:
    # coalesce repeated eigenphases by their Fourier character before testing.
    C, star = {}, {}
    for a in range(N):
        for b in range(N):
            w = [total(mul(conj(B[i][a]),B[i][b]) for i in blk) for blk in blocks]
            for s in labels:
                for t in labels:
                    C[s,t,a,b] = mul(conj(w[t]),w[s])
            star[a,b] = sum(len(blocks[s])*norm(w[s]) for s in labels)
    check(sum(star.values()) == den**4 * sum(len(k)**2 for k in blocks), "nu-star mass")
    check(any(z[1] for z in C.values()) and any(z[0]<0 for z in C.values()),
          "mixed measure is not a positive measure")
    phase = {(a,b): mul(roots[a],conj(roots[b])) for a in range(N) for b in range(N)}
    grouped = {z:[k for k in phase if phase[k]==z] for z in set(phase.values())}
    pairs = [(s,t) for s in labels for t in labels]
    # L*F_L computed by the original squared Dirichlet sum, not its expansion.
    sf = 25**(2*(L-1))
    kernels = {}
    for z in grouped:
        v, sm = (1,0), (0,0)
        for j in range(L):
            sm = add(sm,scale(25**(L-1-j),v))
            v = mul(v,z)
        kernels[z] = norm(sm)
    check(any(k not in (0,L*L*sf) for k in kernels.values()), "genuine nonzero Fejer wings")
    G = {(s,t,z): total(C[s,t,a,b] for a,b in keys)
         for s,t in pairs for z,keys in grouped.items()}
    mass = {z:sum(star[k] for k in keys) for z,keys in grouped.items()}
    # Compute ||P_t U^j P_s||_HS² independently from actual entries of the
    # fixture's powered matrix. The common omitted denominator is den^4 * sf.
    ordinary = {p:0 for p in pairs}
    central = {p:0 for p in pairs}
    asymmetric = False
    small = []
    powers, zpow = [(1,0)]*N, {z:(1,0) for z in grouped}
    for j in range(L):
        U = [[total(mul(mul(B[i][a],powers[a]),conj(B[k][a])) for a in range(N))
              for k in range(N)] for i in range(N)]
        if j<=13:
            small.append(U)
        for sign in ([1,-1] if j else [1]):
            trace_sum = 0
            for s,t in pairs:
                ht = sum(norm(U[i][k] if sign==1 else U[k][i])
                         for i in blocks[t] for k in blocks[s])
                readout = total(mul(G[s,t,z], zpow[z] if sign==1 else conj(zpow[z]))
                                for z in grouped)
                check(readout == (ht,0), "signed phase-difference vs powered block")
                if sign==1 and j>0 and s<t:
                    asymmetric |= ht != sum(norm(U[i][k]) for i in blocks[s] for k in blocks[t])
                trace_sum += ht
                ordinary[s,t] += (L-j)*ht*(sf//25**j)
                if j<=2*N:
                    central[s,t] += ht*(sf//25**j)
            check(trace_sum==N*den**4*25**j, "unit mass of normalized block transition")
        powers = [mul(x,y) for x,y in zip(powers,roots)]
        zpow = {z:mul(x,z) for z,x in zpow.items()}
    check(asymmetric, "fixture distinguishes reversed lags")
    graphs = tests = 0
    for card in range(1,5):
        for dom in combinations(labels,card):
            for ran in permutations(labels,card):
                edges = list(zip(dom,ran))
                check(all(norm(total(scale(rs[s]*rs[t],C[s,t,a,b]) for s,t in edges))
                          <= star[a,b]**2 for a in range(N) for b in range(N)),
                      "matching variation before coalescing")
                v = {z:total(scale(rs[s]*rs[t],G[s,t,z]) for s,t in edges) for z in grouped}
                check(all(norm(c)<=mass[z]**2 for z,c in v.items()), "matching variation domination")
                if card == len(blocks) and all(s == t for s,t in edges):
                    check(all(val == (mass[z],0) for z,val in v.items()),
                          "identity matching attains weighted envelope")
                fejer = total(scale(kernels[z],val) for z,val in v.items())
                direct = sum(rs[s]*rs[t]*ordinary[s,t] for s,t in edges)
                middle = sum(rs[s]*rs[t]*central[s,t] for s,t in edges)
                check(fejer==(direct,0) and L*middle<=2*direct, "matched Fejer sum normalization")
                check(direct<=sum(kernels[z]*y for z,y in mass.items()), "positive envelope Fejer")
                graphs += 1
                tests += len(grouped)
    check(graphs == 208, "all nonempty partial matchings")
    # Separate exact check of the centered, *ordered* inputs used in (G1).
    def adj(X):
        return [[conj(X[k][i]) for k in range(N)] for i in range(N)]

    def product(X,Y):
        return [[total(mul(X[i][l],Y[l][k]) for l in range(N))
                 for k in range(N)] for i in range(N)]

    c = [[total(U[i][i] for i in blk) for blk in blocks] for U in small]
    aa = [conj(y) for y in c[1]]  # a_s numerator; denominator N*den²*5.
    A = [[[add(scale(N*int(i in blk),conj(small[1][k][i])),
               scale(-int(i==k),aa[s])) for k in range(N)] for i in range(N)]
         for s,blk in enumerate(blocks)]
    changed = False
    for j in range(1,5):
        U = small[j]
        for t in labels:
            Ut = product(product(U,A[t]),adj(U))
            for s in labels:
                lhs = total(mul(conj(A[s][i][l]),Ut[i][l]) for i in range(N) for l in range(N))
                hst = sum(norm(U[i][l]) for i in blocks[s] for l in blocks[t])
                ab = mul(conj(aa[s]),aa[t])
                rhs = add((N*N*den**4*25*hst,0),scale(-N*den**4*25**j,ab))
                check(lhs==rhs, "centered bilinear normalized correlation")
                changed |= (ab != conj(ab))
    check(changed, "mixed centering conjugation is detectable")
    diag = positive = F(0)
    signed_masks = 0
    phases = [(1,0),(0,1),(-1,0),(0,-1)]
    for m in range(9,13):
        weight = F(16*(N-2*abs(2*m-3*N))**2, N*N)
        denom = N*N*den**4*25**m
        diag += weight * F(sum(map(norm,c[m])),denom)
        positive += weight * F(sum(len(blk)*norm(small[m][i][l])
                                   for blk in blocks for i in blk for l in blk),denom)
        x = [add(scale(25*N*den**2,c[m][s]),scale(-1,mul(aa[s],total(c[m+1]))))
             for s in labels]
        check(all(val==total(mul(A[s][i][l],small[m+1][l][i])
                             for i in range(N) for l in range(N)) for s,val in enumerate(x)),
              "normalized adjacent amplitudes")
        for D in (1,2,3,4):
            edges = [(s,(s+d+m)%4) for s in labels for d in range(D)]
            zz = total(mul(phases[(m+s*t)%4],mul(conj(x[s]),x[t])) for s,t in edges)
            check(norm(zz)<=(D*sum(map(norm,x)))**2, "outside-clock signed degree mask")
            signed_masks += 1
    envelope = F(sum(kernels[z]*y for z,y in mass.items()),N*L*den**4*sf)
    check(0 < diag <= positive <= 32*envelope/N, "N^-2 normalized canonical Fejer bound")
    check(diag > positive/N, "one spurious factor N is detectable")
    return {"matchings":graphs, "matching_atom_tests":tests, "matching_ray_tests":graphs*N*N,
            "outside_clock_masks":signed_masks,
            "centered_bilinear_tests":4*len(pairs),
            "difference_atoms":len(grouped), "signed_lag_block_tests":(2*L-1)*len(pairs)}


if __name__ == "__main__":
    print(json.dumps({"rank_checks":ranks(), "canonical_window":finite_window(),
                      "graph_fixture":graph_fixture()}, sort_keys=True))
