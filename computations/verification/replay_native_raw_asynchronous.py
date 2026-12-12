#!/usr/bin/env python3
"""Exact finite controls for the raw asynchronous response and crossover.

No floating-point calculations, random sampling, files, or external packages.
The finite controls do not establish any rate or onset in the asymptotic law.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, gcd, prod

C = Counter()


def tensor(T, v, r):
    """Apply a tensor product of integer matrices without building the power."""
    m = len(T)
    assert len(v) == m**r
    for i in range(r):
        d = m**i
        w = [0]*len(v)
        for b in range(0, len(v), d*m):
            for j in range(d):
                col = [v[b+j+d*k] for k in range(m)]
                for l, row in enumerate(T):
                    w[b+j+d*l] = sum(x*y for x, y in zip(row, col))
        v = w
    return v


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def tensors():
    # Q0=(2P+R)/3 where P is a shift and R reverses the order. All
    # fractions below use the common denominator den=3*m*v.
    for m in (2, 3, 4, 5):
        P = [[int((i+1) % m == j) for j in range(m)] for i in range(m)]
        R = [[int(i+j == m-1) for j in range(m)] for i in range(m)]
        for u, v in ((0,1), (1,4), (2,3), (4,5), (1,1)):
            den = 3*m*v
            T = [[(v-u)*3 + u*m*(2*P[i][j]+R[i][j]) for j in range(m)]
                 for i in range(m)]
            H = [[(v-u)*3 + 3*u*m*(i == j) for j in range(m)]
                 for i in range(m)]
            assert all(sum(row) == den for X in (T, H) for row in X)
            for r in range(7):
                x = [((j*23+1)**3+13*j+7*r) % 37-18 for j in range(m**r)]
                y = [((j*31+7)**4+8*j+11*r) % 43-21 for j in range(m**r)]
                pair = dot(x, tensor(T, y, r))
                mx, my = dot(x, tensor(H, x, r)), dot(y, tensor(H, y, r))
                assert pair**2 <= mx*my
                assert 0 <= mx <= den**r*dot(x, x)
                assert 0 <= my <= den**r*dot(y, y)
                if r <= 3:
                    # Independent entrywise formula for the coupled tensor.
                    dates = list(product(range(m), repeat=r))
                    direct = sum(x[a]*y[b]*prod(T[i][j] for i,j in zip(J,K))
                                 for a,J in enumerate(dates)
                                 for b,K in enumerate(dates))
                    assert pair == direct
                    C["direct_tensor_entries"] += len(dates)**2
                C["tensor_powers"] += 1


def gaussmul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def sq(x):
    return dot(x, x)


def polar(z):
    return ((1,0), (0,1), (-1,0), (0,-1))[z % 4]


def poisson_coefficients():
    # The identity A3 coefficientwise through degree three, for a
    # nonsymmetric rational B and toy root arrays on the quarter-lattice.
    # The total impulse rate and Poisson factorials divide both sides.
    m = 3
    B = [[2,1,0],[0,2,1],[1,0,2]]
    X = [[(j+h*j+h,h*h+j*j+2*h) for j in range(m)] for h in range(4)]
    beta = [(1,-2),(0,3),(3,1),(-2,1)]
    def harmonic(x,n):
        return x[n//2]*(-1)**(n%2)
    def obs(J,Ns):
        out = [0,0]
        for x,a in zip(X,beta):
            v = gaussmul(a, polar(sum(harmonic(x[j],n) for j,n in zip(J,Ns))))
            out = [out[0]+v[0],out[1]+v[1]]
        return out
    for r in range(4):
        lhs = [0,0]
        dates = list(product(range(m),repeat=r))
        for ns in product(range(4),repeat=r):
            A = [obs(J,ns) for J in dates]
            x = [a[0] for a in A]
            y = [a[1] for a in A]
            u, v = tensor(B,x,r), tensor(B,y,r)
            lhs[0] += dot(x,u)+dot(y,v)
            lhs[1] += dot(y,u)-dot(x,v)
            C["poisson_harmonic_lists"] += 1
        rhs = [0,0]
        for a,x in zip(beta,X):
            for b,y in zip(beta,X):
                h = sum(B[j][k]*polar(harmonic(x[j],n)-harmonic(y[k],n))[0]
                        for j,k,n in product(range(m),range(m),range(4)))
                t = gaussmul(a,(b[0],-b[1]))
                rhs[0] += t[0]*h**r
                rhs[1] += t[1]*h**r
        assert lhs == rhs


def count_parseval():
    # The free-list generating polynomial truncated to degree three per
    # harmonic. The rate for each harmonic is one. We omit the common
    # positive factor exp(-4), as it cancels on both sides of Parseval.
    # Bare toy weights and date phases are Gaussian integers.
    m = 4
    data = [[((5*j+j*j+3*h+2*j*h) % 4, (h*h+j*h+2*j+3) % 4)
             for j in range(m)] for h in range(7)]
    beta = [(j-2, j*j % 5-2) for j in range(7)]
    rows = []
    for orbit in data:
        v = []
        for h in range(4):
            a = [polar((-1)**(h % 2)*xy[h//2]) for xy in orbit]
            v.append(tuple(sum(x[i] for x in a) for i in range(2)))
        rows.append(v)
    terms = {}
    tilt = [2, 1, Q(1,2), Q(1,2)]
    for r in product(range(4), repeat=4):
        norm = prod(factorial(v) for v in r)
        ys = []
        for w, coeff in zip(rows, beta):
            x = coeff
            for h in range(4):
                for _ in range(r[h]):
                    x = gaussmul(x, w[h])
            ys.append(x)
        mean = tuple(Q(sum(x[i] for x in ys), m**sum(r)) for i in range(2))
        terms[r] = tuple(t/norm for t in mean)
        if sum(r) <= 4:
            # Jensen with asymmetric tilt, conditional on all counts.
            labels = [h for h, count in enumerate(r) for _ in range(count)]
            total = [0, 0]
            mass = 0
            for J in product(range(m), repeat=sum(r)):
                x = [0, 0]
                for orbit, b in zip(data, beta):
                    angle = sum((-1)**(h%2)*orbit[j][h//2] for j,h in zip(J,labels))
                    pair = gaussmul(b, polar(angle))
                    x = [x[i]+pair[i] for i in range(2)]
                total = [total[i]+x[i] for i in range(2)]
                mass += sq(x)
                C["free_date_tuples"] += 1
            z = prod(t**a for t,a in zip(tilt,r))
            assert tuple(Q(x, m**sum(r)) for x in total) == mean
            assert z*sq(mean) <= z*mass/Q(m**sum(r))
            C["count_jensen"] += 1
    lhs = sum(sq(x) for x in terms.values())
    rhs = 0
    for u in product(range(4), repeat=4):
        y = [0,0]
        for r, x in terms.items():
            w = gaussmul(x, polar(dot(r,u)))
            y = [y[i]+w[i] for i in range(2)]
        rhs += sq(y)
        C["parseval_grid_points"] += 1
    assert lhs*4**4 == rhs > 0


def doubly(m, d):
    rows = [x for x in product(range(d+1), repeat=m) if sum(x) == d]
    def rec(A, free):
        if len(A) == m-1:
            yield A+[free]
            return
        for x in rows:
            if all(a <= b for a,b in zip(x,free)):
                yield from rec(A+[x], tuple(b-a for a,b in zip(x,free)))
    yield from rec([], (d,)*m)


def pack(m, d, A):
    # Decompose a fractional matching with entries x_ij/L, total d
    # and row/column sums <=1. Here d is floor before rescaling;
    # build L matchings of size exactly d, forcing every saturated
    # row and column at each step. Exhaustive small finite test only.
    L = sum(sum(row) for row in A)
    if d == 0:
        return
    X = [[x*d for x in row] for row in A]
    out = [[0]*m for _ in range(m)]
    for left in reversed(range(1,L+1)):
        satR = {i for i in range(m) if sum(X[i]) == left}
        satC = {j for j in range(m) if sum(X[i][j] for i in range(m)) == left}
        E = None
        for p in permutations(range(m)):
            good = [i for i,j in enumerate(p) if X[i][j]]
            forced = {i for i,j in enumerate(p) if i in satR or j in satC}
            if len(good) >= d and len(forced) <= d and forced.issubset(good):
                select = sorted(forced)+[i for i in good if i not in forced]
                E = [(i,p[i]) for i in select[:d]]
                break
        assert E is not None and len(E) == d
        assert all(i != j for i,j in E)
        for i,j in E:
            X[i][j] -= 1
            out[i][j] += 1
        assert all(0 <= sum(row) < left for row in X)
        assert all(0 <= sum(col) < left for col in zip(*X))
        C["equal_size_matchings"] += 1
    assert out == [[x*d for x in row] for row in A]


def matchings():
    for m, den in ((2,7), (3,5), (4,2), (5,1)):
        for B in doubly(m, den):
            h = []
            for lag in range(m):
                A = [[B[i][(j-lag)%m] if i != j else 0 for j in range(m)]
                     for i in range(m)]
                x = sum(sum(row) for row in A)
                h.append(x)
                pack(m, x//den, A)
                C["rotated_matrices"] += 1
            assert sum(h) == den*m*(m-1)
            assert sum(2*x < m*den for x in h) <= 1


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


def physical(m, Ns, all_masks=True):
    X,R,M = roots(m)
    assert Q(2*3**35,SCALE)+Q(35**(DEG+1),factorial(DEG+1)) < Q(1,10**55)
    P = pi_scaled()
    cos = [taylor(P*j//R,"cos") for j in range(2*R)]
    V = [[max(0,SCALE-(cos[2*i]+cos[2*k])//2) for k in range(R)]
         for i in range(R)]
    # Damping at t=1/3 and the critical integral. All B chosen here
    # are symmetric, so swapping X,Y cancels the imaginary parts.
    masks = [("flat", [[1]*m for _ in range(m)], m)]
    if all_masks:
        masks += [
            ("near", [[1+(m-1)*m*(i == j) for j in range(m)] for i in range(m)], m*m),
            ("flip", [[1+m*(j == m-1-i) for j in range(m)] for i in range(m)], 2*m),
            ("sync", [[int(i == j) for j in range(m)] for i in range(m)], 1)]
    for name,B,den in masks:
        assert all(sum(row)==den for row in B)
        assert all(B[i][j]==B[j][i] for i,j in product(range(m),repeat=2))
        # Collapse identical angle/loss pairs before evaluating any kernels.
        # For flat B one can first collapse to unordered orbit occupations.
        if name == "flat":
            counts = Counter((a,tuple(sorted(orb))) for a,orb in X)
            Y = [(a,orb,h) for (a,orb),h in counts.items()]
        else:
            Y = [(a,orb,1) for a,orb in X]
        byloss = {}
        for i,(a,orb,h) in enumerate(Y):
            for j in range(i+1):
                b,orb2,h2 = Y[j]
                S = sum(B[jj][kk]*V[(x-xp)%R][(y-yp)%R]
                        for jj,(x,y) in enumerate(orb)
                        for kk,(xp,yp) in enumerate(orb2))//den
                w = h*h2*(1 if i==j else 2)
                byloss.setdefault(S, Counter())[(a-b)%(2*R)] += w
        assert sum(sum(row.values()) for row in byloss.values()) == M*M
        C["ordered_sector_pairs"] += M*M
        vals = {N:[0,0,0] for N in Ns}
        for S,dist in byloss.items():
            g = taylor(S//3, "exp")
            k = taylor(S, "K")
            for N in Ns:
                w = sum(t*cos[(N*l)%(2*R)] for l,t in dist.items())
                vals[N][0] += w
                vals[N][1] += w*g
                vals[N][2] += w*k
            C["distinct_loss_bins"] += 1
        for N,(p,g,k) in vals.items():
            assert N%2 and m<=4
            torsion = sum((N*orb[0][0])%R == (N*orb[0][1])%R == 0
                          for _,orb in X)
            assert abs(Q(p,M*SCALE)-torsion) <= M*Q(1,10**51)
            # Every bare phase estimate costs <1e-55 by Taylor and
            # Machin, as all x<35 and arguments move by <5/SCALE.
            # Smooth loss errors summed over weights of total m<=4
            # cost <1e-51 in each full summand, including the rounding
            # and 1-Lipschitz exp(-u/3), K2(u). With M^2 pairs and
            # bare modulus 1/M this gives the first term below.
            # At tau=1e-80 OT §§7–8 and D0 give amplitude cost
            # M*(exp(4*tau*N*m)-1), and position shift <=1e14*tau
            # per coordinate per date; V0 partials <=pi<4.
            tau = Q(1,10**80)
            assert 4*tau*N*m < Q(1,2)
            err = M*(Q(1,10**51)+8*tau*N*m+16*m*10**14*tau)
            assert err < Q(1,10**35)
            def fmt(x,up):
                y = x*10**15
                n = -(-y//1) if up else y//1
                sign = "-" if n < 0 else ""
                return f"{sign}{abs(n)//10**15}.{abs(n)%10**15:015d}"
            def show(x):
                w = Q(x,M*SCALE**2)
                return "["+fmt(w-err,False)+","+fmt(w+err,True)+"]"
            C["physical_intervals"] += 2
            print(f"N={N} m={m} {name} trace^2 near {torsion}",
                  "t=1/3", show(g), "K2", show(k))


if __name__ == "__main__":
    tensors()
    poisson_coefficients()
    count_parseval()
    matchings()
    physical(2, (3,5))
    physical(3, (3,5,7,11))
    physical(4, (3,5,7,11,17), False)
    for key,val in sorted(C.items()):
        print(key, val)
    print("PASS: exact integer/rational and outward physical interval checks")
