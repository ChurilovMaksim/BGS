#!/usr/bin/env python3
"""Exact arithmetic replay for the uncharged physical pair and constant harmonics.

Uses only the Python standard library. No data downloads or native-map claim.
The separate Haar-CUE full Toeplitz/Catalan replay is not included.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial

KMAX = 14
LOW, MID, HIGH = Q(5, 4), Q(3, 2), Q(7, 4)
ENDS = (LOW, MID, HIGH)
F = ((0, 0, 400, -640, 256), (0, 0, 784, -896, 256))
ALPHA = {k: Q(100 - 7*k, 100) for k in range(2, KMAX + 1)}
ZERO = Q(0)


def conv(a, b, max_degree=None):
    n = len(a) + len(b) - 2
    if max_degree is not None:
        n = min(n, max_degree)
    out = [0] * (n + 1)
    for i, x in enumerate(a):
        if i > n:
            break
        if x:
            for j, y in enumerate(b[:n - i + 1]):
                if y:
                    out[i + j] += x*y
    return tuple(out)


def addterm(p, n, value):
    if value:
        p[n] += value
        if not p[n]:
            del p[n]


def evaluate(p, x):
    return sum((c*x**j for j, c in p.items()), ZERO)


def integrate(p, A, B):
    return sum((c*(B**(j+1) - A**(j+1))/(j+1)
                for j, c in p.items()), ZERO)


def scaled_add(dst, src, coefficient=1):
    for j, c in src.items():
        addterm(dst, j, coefficient*c)


def tent_moment(n):
    """Integral of w(s)*s^n with w=16 times the squared tent."""
    return sum((Q(64*comb(n, j), 4**(j+1)*(j+1)*(j+2)*(j+3))
                * MID**(n-j) for j in range(0, n+1, 2)), ZERO)


# J(u) = u((1-4u)^(-1/2)-1) and its finite powers.
J = tuple(comb(2*j-2, j-1) if j >= 2 else 0 for j in range(KMAX+1))
JP = [(1,) + (0,)*KMAX]
for _ in range(KMAX//2):
    JP.append(conv(JP[-1], J, KMAX))


def physical_zero_profile():
    out = defaultdict(Q)
    for k in range(2, KMAX+1):
        for c in range(1, k//2+1):
            e = k-c-1
            q = Q((-1)**k*factorial(k-1)*JP[c][k],
                  factorial(c)*factorial(e)*(e+2))
            addterm(out, e, q*ALPHA[k]**e)
    return dict(out)


@lru_cache(None)
def compositions(k, c, minimum):
    if c == 0:
        return ((),) if k == 0 else ()
    return tuple((j,) + tail
                 for j in range(minimum, k-minimum*(c-1)+1)
                 for tail in compositions(k-j, c-1, minimum))


def cycle_zero_profile():
    """Zero frequency in every sewn cycle; not the physical constant."""
    out = defaultdict(Q)
    for k in range(2, KMAX+1):
        for c in range(1, k//2+1):
            if (k-c) % 2:
                continue
            e = k-c-1
            v = ZERO
            for lengths in compositions(k, c, 2):
                terms = (1,)
                prefactor = Q(1)
                for ell in lengths:
                    a = [(-1)**(ell+j)*comb(ell,j) for j in range(ell+1)]
                    a[ell] -= 1
                    terms = conv(terms, tuple(a))
                    prefactor *= Q(comb(2*ell-2, ell-1), ell)
                v += prefactor*sum((Q(x,j+1) for j,x in enumerate(terms)), ZERO)
            addterm(out, e, v*Q(factorial(k-1),factorial(c)*factorial(e))
                    * ALPHA[k]**e)
    return dict(out)


def clock_integral(profile):
    return sum((q*tent_moment(e+2) for e,q in profile.items()), ZERO)


def interior_pair_coefficients(k):
    """Coefficient of v^A (u-v)^B in I_k(u,v)."""
    out = defaultdict(Q)
    for a in range(1,k):
        for b in range(1,k-a+1):
            ell = k-a-b
            for c in range(ell//2+1):
                jc = JP[c][ell]
                if not jc:
                    continue
                prefactor = Q((-1)**k*factorial(k-1)*jc,
                              factorial(c)*(k-c-1))
                for h in range(a):
                    for d in range(b):
                        H = h+d+ell-c
                        if H < 1:
                            continue
                        A, B = a+b-2-h-d, H-1
                        out[A,B] += prefactor*Q(
                            comb(a+h-1,h)*comb(b+d-1,d),
                            factorial(a-1-h)*factorial(b-1-d)*factorial(B))
    if not (all((-1)**k*x >= 0 for x in out.values())): raise AssertionError("exact pair check at original line 138")
    return dict(out)


INTERIOR = {k: interior_pair_coefficients(k) for k in ALPHA}


def piece(k, v):
    """K_k polynomial in v on the open interval containing sample v."""
    alpha = ALPHA[k]
    clock = v/alpha
    out = defaultdict(Q)
    for side, (lo, hi) in enumerate(zip(ENDS, ENDS[1:])):
        if clock >= hi:
            continue
        moving = clock >= lo
        if moving:
            for n, f_n in enumerate(F[side]):
                addterm(out, n+k-2, (-1)**k*2**(k-2)*f_n/alpha**(n+1))
        for (A, B), c in INTERIOR[k].items():
            for n, f_n in enumerate(F[side]):
                if not f_n:
                    continue
                for j in range(B+1):
                    power = n+j+1
                    coeff = c*f_n*(-1)**(B-j)*comb(B,j)*alpha**j/power
                    exp = A+B-j
                    addterm(out, exp, coeff*hi**power)
                    if moving:
                        addterm(out, exp+power, -coeff/alpha**power)
                    else:
                        addterm(out, exp, -coeff*lo**power)
    return dict(out)


def bernstein(p,A,B):
    n = max(p, default=0)
    d = [(B-A)**i*sum((p.get(j,ZERO)*comb(j,i)*A**(j-i)
                        for j in range(i,n+1)), ZERO) for i in range(n+1)]
    return [sum((d[i]*Q(comb(j,i),comb(n,i)) for i in range(j+1)), ZERO)
            for j in range(n+1)]


def sign(x):
    return (x > 0) - (x < 0)


def variations(values):
    seq = [sign(x) for x in values if x]
    return sum(x!=y for x,y in zip(seq,seq[1:]))


BRACKETS = [(Q(x),Q(y)) for x,y in (
    (".11928789",".11928790"),(".31936998",".31937000"),
    (".49676715",".49676717"),(".65582302",".65582304"),
    (".79360591",".79360593"),(".92500114",".92500116"),
    ("1.04971967","1.04971969"),("1.16878477","1.16878479"),
    ("1.28110758","1.28110760"))]


def pair_certificate():
    breaks = sorted({ZERO, Q(1), *(a*s for a in ALPHA.values() for s in ENDS)})
    if not (breaks[-1] == Q("1.505")): raise AssertionError("exact pair check at original line 200")
    lower = upper = total = high = haar = abs_by_k = ZERO
    found = []
    previous_end = None
    for A,B in zip(breaks,breaks[1:]):
        p = defaultdict(Q)
        for k in ALPHA:
            pk = piece(k,(A+B)/2)
            v = integrate(pk,A,B)
            if not ((-1)**k*v >= 0): raise AssertionError("exact pair check at original line 209")
            abs_by_k += abs(v)
            scaled_add(p,pk)
        left,right = evaluate(p,A),evaluate(p,B)
        if previous_end is not None:
            if not (left == previous_end): raise AssertionError("exact pair check at original line 214")
            if not (left != 0): raise AssertionError("exact pair check at original line 215")
        else:
            if not (left < 0): raise AssertionError("exact pair check at original line 217")
        previous_end = right
        b = bernstein(p,A,B)
        vv = variations(b)
        known = [(a,c) for a,c in BRACKETS if A < a < c < B]
        if not (vv == len(known) <= 1): raise AssertionError("exact pair check at original line 222")
        if not known:
            local = abs(integrate(p,A,B))
            lower += local
            upper += local
        else:
            a,c = known[0]
            if not (sign(evaluate(p,a))*sign(evaluate(p,c)) == -1): raise AssertionError("exact pair check at original line 229")
            found.append((a,c))
            local = abs(integrate(p,A,a)) + abs(integrate(p,c,B))
            lower += local
            upper += local + (c-a)*max(map(abs,bernstein(p,a,c)))
        total += integrate(p,A,B)
        if A >= 1:
            high += integrate(p,A,B)
        else:
            if not (B <= 1): raise AssertionError("exact pair check at original line 238")
            pv1 = defaultdict(Q)
            for j,x in p.items():
                addterm(pv1,j+1,x)
                addterm(pv1,j,-x)
            haar += integrate(pv1,A,B)
    if not (previous_end == 0): raise AssertionError("exact pair check at original line 244")
    if not (found == BRACKETS and Q(2224)<lower<=upper<Q(2225)): raise AssertionError("exact pair check at original line 245")
    if not (total == Q("-48845550144231853008217907879026391/236165529600000000000000000000000")): raise AssertionError("exact pair check at original line 246")
    if not (high == Q("3361493935038670694782960307251986877/1430575131178404443616471884160000000")): raise AssertionError("exact pair check at original line 247")
    if not (haar == Q("4328233280624674217737170185818718214776120922507965377242324529/17805968096740870156450012930011955200000000000000000000000000")): raise AssertionError("exact pair check at original line 248")
    if not (abs_by_k == Q("50522474918642124643788148459855293863/236165529600000000000000000000000")): raise AssertionError("exact pair check at original line 249")
    return total,high,haar,abs_by_k,lower,upper


# Independent small-N replay: direct sewing cycles and physical label assignments,
# never using the determinant representation on the left-hand side.
MAX_M = 6


@lru_cache(None)
def cycle_shapes(k):
    shapes = Counter()
    for path in permutations(range(1,k)):
        path = (0,)+path
        inv = {path[(i+1)%k]:path[i] for i in range(k)}
        gamma = [inv[(i+1)%k] for i in range(k)]
        unused = set(range(k))
        shape = []
        while unused:
            j = min(unused)
            l = 0
            while j in unused:
                unused.remove(j)
                l += 1
                j = gamma[j]
            shape.append(l)
        shapes[tuple(sorted(shape))] += 1
    return tuple(shapes.items())


@lru_cache(None)
def elementary_label(degree,singletons,r):
    """Direct multiplication of P and P-1 in positive upper/lower clocks."""
    z = [[0]*(MAX_M+1) for _ in range(MAX_M+1)]
    z[0][0] = 1
    for ell in range(degree):
        a = [[0]*(MAX_M+1) for _ in range(MAX_M+1)]
        for i,j in product(range(MAX_M+1),repeat=2):
            c = z[i][j]
            if not c:
                continue
            if ell >= singletons:
                a[i][j] += c
            for m in range(1,MAX_M-i+1):
                a[i+m][j] += c
            for m in range(1,MAX_M-j+1):
                a[i][j+m] += c
        z = a
    return tuple(z[j+r][j] if j+r<=MAX_M else 0 for j in range(MAX_M+1))


@lru_cache(None)
def distributions(shape,N):
    out = Counter()
    for labels in product(range(N),repeat=len(shape)):
        state = [[0,0] for _ in range(N)]
        for l,a in zip(shape,labels):
            state[a][0] += l
            state[a][1] += l==1
        out[tuple(map(tuple,state))] += 1
    return tuple(out.items())


def direct(k,N,r=0):
    out = [0]*(MAX_M+1)
    for shape, multiplicity in cycle_shapes(k):
        for state,count in distributions(shape,N):
            p = (1,)
            for j,(degree,singletons) in enumerate(state):
                p = conv(p,elementary_label(degree,singletons,r if j<2 else 0),MAX_M)
            for j,c in enumerate(p):
                out[j] += multiplicity*count*c
    return tuple(Q((-1)**k*c,k*N**k) for c in out)


@lru_cache(None)
def D(l,r):
    """Independent binomial-series definition, not the Vandermonde shortcut."""
    return tuple(sum((-1)**d*comb(l,d)*comb(j-d+r+l-1,l-1)*comb(j-d+l-1,l-1)
                     for d in range(min(l,j)+1)) for j in range(MAX_M+1))


def constant_borel(k,N):
    out = [ZERO]*(MAX_M+1)
    for degree in range(k+1):
        for c in range(min(degree,N)+1):
            for lengths in compositions(degree,c,1):
                p = (1,)
                for l in lengths:
                    p = conv(p,D(l,0),MAX_M)
                prefactor = Q((-1)**degree*factorial(k-1)*comb(N,c),
                              factorial(k-degree)*(degree-c+1)*N**degree)
                for j,x in enumerate(p):
                    out[j] += prefactor*x
    return tuple(out)


def pair_borel(k,N,r):
    out = [ZERO]*(MAX_M+1)
    for degree in range(2,k+1):
        for a in range(1,degree):
            for b in range(1,degree-a+1):
                ell = degree-a-b
                for c in range(min(ell,N-2)+1):
                    for lengths in compositions(ell,c,1):
                        p = conv(D(a,r),D(b,r),MAX_M)
                        for l in lengths:
                            p = conv(p,D(l,0),MAX_M)
                        prefactor = Q((-1)**degree*factorial(k-1)*comb(N-2,c),
                                      factorial(k-degree)*(degree-c-1)*N**degree)
                        for j,x in enumerate(p):
                            out[j] += prefactor*x
    return tuple(out)


def finite_replay():
    zero = pair = 0
    for N in (2,3,4):
        for k in range(1,7):
            if not (direct(k,N) == constant_borel(k,N)): raise AssertionError("exact pair check at original line 368")
            zero += MAX_M+1
            for r in range(1,MAX_M+1):
                stop = MAX_M-r+1
                if not (direct(k,N,r)[:stop] == pair_borel(k,N,r)[:stop]): raise AssertionError("exact pair check at original line 372")
                pair += stop
    if not ((zero,pair) == (126,378)): raise AssertionError("exact pair check at original line 374")
    return zero,pair


def main():
    physical = clock_integral(physical_zero_profile())
    cycles = clock_integral(cycle_zero_profile())
    if not (physical == Q("-2828362355715157829954577647813323/118082764800000000000000000000000")): raise AssertionError("exact pair check at original line 381")
    if not (cycles == Q("-3611070839405221355120246931092383/39360921600000000000000000000000")): raise AssertionError("exact pair check at original line 382")
    print("Physical zero harmonic:", physical)
    print("Zero on every sewn cycle:", cycles)
    print("Bernstein sign brackets:", [(str(x),str(y)) for x,y in BRACKETS])
    results = pair_certificate()
    labels = ("Signed pair integral","High-band integral","Haar pair benchmark",
              "Sum of separate L1 norms","Total L1 lower bound","Total L1 upper bound")
    for j,(label,value) in enumerate(zip(labels,results)):
        print(f"{label}: {value if j<4 else float(value)}")
    a,b = finite_replay()
    print(f"PASS: {a} exact constant-harmonic and {b} exact pair-harmonic finite cases.")


if __name__ == "__main__":
    main()
