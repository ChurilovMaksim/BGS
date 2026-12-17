#!/usr/bin/env python3
"""Exact replay of the pure-antipodal quartic chronology bounds at N=41**33."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def choose(n, k):
    return comb(n, k) if n >= k >= 0 else 0


def mul(left, right):
    out = defaultdict(lambda: (0, 0))
    for (a, b), (x, y) in left.items():
        for (c, d), (u, v) in right.items():
            r, i = out[a + c, b + d]
            out[a + c, b + d] = r + x*u - y*v, i + x*v + y*u
    return dict(out)


def native_marks():
    # Use (p,q) labels, Gaussian integers scaled by 4000, before midpoint sign.
    factor = mul({(0, 0): (2, 0), (0, 7): (-1, 0), (0, -7): (-1, 0)},
                 {(0, 0): (2, 0), (0, 1): (1, 0), (0, -1): (1, 0)})
    out = mul(factor, {(0, 0): (100, 0), (0, 1): (0, -5), (0, -1): (0, 5),
                       (1, 0): (-3, -4), (-1, 0): (-3, 4)})
    check(out.pop((0, 0)) == (400, 0), "native constant term")
    for j in (-7, 7):
        a, b = out[0, j]
        out[0, j] = a + 2000, b
    return {v: c for v, c in out.items() if c != (0, 0)}


def native_masses(p):
    marks = native_marks()
    check(len(marks) == 32, "native support")
    check(all(marks[-x, -y] == (a, -b) for (x, y), (a, b) in marks.items()),
          "conjugate native marks")
    check(all((2*y*y-x*x) % p for x, y in marks), "unit split coordinates")
    check(marks[0, 7] == (1800, 0),
          "dominant Gaussian coefficient")
    pos = {v: (a*a+b*b)//25 for v, (a, b) in marks.items() if v > (0, 0)}
    check(all((a*a+b*b) % 25 == 0 for a, b in marks.values()), "mass denominator")
    expected = {(0, 1): 1616, (0, 2): 4, (0, 5): 1, (0, 6): 404,
                (0, 7): 129600, (0, 8): 404, (0, 9): 1,
                (1, 0): 16, (1, 1): 4, (1, -1): 4, (1, 6): 1, (1, -6): 1,
                (1, 7): 4, (1, -7): 4, (1, 8): 1, (1, -8): 1}
    check(pos == expected, "individual pair masses")
    check(Q(pos.pop((0, 7)), 640000) == Q(9, 20)**2, "dominant squared modulus")
    other = sum(Q(x, 640000)**2 for x in pos.values())
    check(other == Q(2938230, 640000**2), "other fourth powers")
    return other


def lift_sqrt2(p, n, root):
    step = p
    for _ in range(1, n):
        roots = [root + j*step for j in range(p)
                 if ((root+j*step)**2 - 2) % (p*step) == 0]
        check(len(roots) == 1, "unique square-root digit")
        root = roots[0]
        step *= p
    return root


def chronology():
    orders = list(permutations(range(4)))
    for signs in ((1, 1, -1, -1), (1, -1, -1, 1)):
        hist = Counter(sum(a > b for a, b in zip(o, o[1:])) for o in orders
                       if all(signs[a] != signs[b] for a, b in zip(o, o[1:] + o[:1])))
        check(hist == {1: 4, 2: 4}, "alternating linear descent histogram")
    for k in range(11, 15):
        weights = [sum(choose(k+3-d, 4) for o in orders
                       if sum(x > y for x, y in zip(o, o[1:])) == d) for d in range(4)]
        check(sum(weights) == k**4, "distinct total chronology mass")
        w = lambda d: d*choose(k+4-d, 4)+(4-d)*choose(k+3-d, 4)
        check(3*(w(1)+w(3)) == k**4+2*k*k, "sorted reverse pair")
        check(6*w(2) == k**4-k*k, "other reverse pair")
        # Physical period assignments of X+,X-,Y+,Y-. In a same-slot tie the
        # internal order does not change the chronological bare type pattern.
        alt = 0
        for turns in product(range(k), repeat=4):
            seq = sorted(range(4), key=lambda i: (turns[i], i//2))
            alt += all(a//2 != b//2 for a, b in zip(seq, seq[1:]))
        check(alt == 4*(choose(k+2, 4)+choose(k+1, 4)), "matched repeats")
        check(3*alt == k*k*(k*k-1), "matched repeated alternating mass")


def toy_count():
    # Independently enumerate two-plus/two-minus distinct slot closures in the
    # split p=7, n=3 tower, one low valuation and one high valuation.
    p, n, base = 7, 3, 3
    N, T = p**n, base*p**(n-1)
    lam = (3 + 2*lift_sqrt2(p, n, 3)) % N
    orbit = [pow(lam, t, N) for t in range(T)]
    check(len(set(orbit)) == T and pow(lam, T, N) == 1, "toy orbit length")
    bins = defaultdict(list)
    for a, b in combinations(range(T), 2):
        x, y = orbit[a], orbit[b]
        bins[(x+y) % N, x*y % N].append((a, b))
    count = Counter()
    inv2 = pow(2, -1, N)
    def phase(signed):
        hs = [(sgn*x, sgn*pow(x, -1, N)) for sgn, x in signed]
        return (inv2*sum(a*d-b*c for (a, b), (c, d) in combinations(hs, 2))) % N
    for pairs in bins.values():
        for a, b in pairs:
            x, y = orbit[a], orbit[b]
            r = 2 if (x-y) % p**2 == 0 else 1 if (x-y) % p == 0 else 0
            for c, d in pairs:
                if len({a, b, c, d}) == 4:
                    check((a+b-c-d) % T == 0, "toy product clock closure")
                    check((a < c < b) == (a < d < b), "toy geometric order")
                    z, w = orbit[c], orbit[d]
                    f = (x+y)*pow(x*y, -1, N) % N
                    check(phase(((1, x), (-1, z), (1, y), (-1, w))) == 0,
                          "toy alternating Weyl area")
                    check(phase(((1, x), (1, y), (-1, z), (-1, w))) == f*(z-y) % N,
                          "toy nonalternating Weyl area")
                    count[r] += 1
    check(count == {1: T*(p-1)*(p**2-p)//2, 2: (base*p)*p*(p-1)*(p-3)//4},
          "toy exact closure counts")


def frequency_and_counts():
    p, n = 41, 33
    N, T, D = p**n, 5*p**(n-1), 10**80
    rho = lift_sqrt2(p, 17, 17)
    lam = 3 + 2*rho
    G = [pow(lam, j, p) for j in range(5)]
    check(G == [1, 37, 16, 18, 10] and pow(lam, 5, p) == 1, "residue torus")
    for xs in product(G, repeat=4):
        for sign in (-1, 1):
            inv = [pow(x, -1, p) for x in xs]
            first = sum(xs[:3]) + sign*xs[3]
            second = sum(inv[:3]) + sign*inv[3]
            check(first % p or second % p, "unbalanced pure signs close modulo 41")
    modulus = p**17
    delta = (pow(lam, 5, modulus)-1) % modulus
    check(delta % p == 0 and delta % p**2 != 0, "exact primitive period lift")
    log = sum((-1)**(j+1)*pow(delta, j, modulus)*pow(j, -1, modulus)
              for j in range(1, 17)) % modulus
    check(log % p == 0, "principal logarithm")
    gamma = 98*pow(rho, -1, p**16)*(log//p) % p**16
    frequency = []
    for r in range(1, 17):
        mod = p**r
        u = gamma % mod
        u = min(u, mod-u)
        check(25*u > 2*mod and u % p, "frequency guard, depth %d" % r)
        frequency.append(u)
    check(frequency[0] == 15, "first sine angle")
    check(1-Q(11*22, 82*7)**2/2 > Q(9, 10), "r=1 cosine lower guard")
    L = [T*(p-1)*(p**32-p**(32-r))//2 for r in range(1, 17)]
    M = p**16
    T17 = 5*M
    check(T17*M == T, "high clock parametrization")
    H, remainder = divmod(T17*M*(M-1)*(M-3), 4)
    check(remainder == 0, "high set count integral")
    n2 = N*N
    check(Q(951, 1000)*n2 < sum(L)+H < Q(952, 1000)*n2, "all distinct")
    check(max(L) < Q(6, 100)*n2 and H < Q(744, 10**6)*n2, "low/high counts")
    low = Q(6, 100)*(Q(12*10, 9*(p-1)) + 75*Q(p, (p-1)*(p*p-1)))
    check(low < Q(23, 1000), "low-depth nonalternating")
    check(Q(951, 1000)-low-3*Q(744, 10**6) > Q(925, 1000), "net distinct")
    check(T*(T-1)//2 < Q(744, 10**5)*n2, "matched count")
    check(Q(463, 1000) < Q(N**3, D*D) < Q(464, 1000), "literal coupling")
    return p, N, T, D, frequency


def main():
    p, N, T, D, frequency = frequency_and_counts()
    other = native_masses(p)
    chronology()
    toy_count()
    dominant = Q(9, 20)**4
    tiny = 4*14**4*Q(N, D)**4*T*p**16*(dominant+other)
    check(tiny < Q(1, 10**24), "singular repeated total")
    guards = (322, 383, 450, 522)
    for k, guard in zip(range(11, 15), guards):
        neg = Q(925, 1000)*Q(463, 1000)**2*dominant*k*k/3
        rep = Q(464, 1000)**2*dominant*k*k*2*Q(744, 10**5)/3
        rest = Q(464, 1000)**2*other*k*k*(4*Q(952, 1000)+2*Q(744, 10**5))/3
        check(neg-rep-rest-tiny > Q(guard, 1000), "pure chronology negative guard")
        print("k=%d: pure coefficient difference < -0.%03d" % (k, guard))
    print("Pure Fourier support, closure, chronology, Hensel and rational guards pass.")


def check_mixed():
    from fractions import Fraction as F
    from itertools import product

    def req(ok, name):
        if not ok:
            raise ArithmeticError(name)

    p = 41
    N = p**33
    m_hi = p**16
    T = 5*N//41
    s = F(N, 10**80)
    a_max = F(1151, 1000)
    sigma = F(66033,160000)
    r = {0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
    marks = []
    for l,b in product(range(-1,2),range(-9,10)):
        re = -3*r.get(b,0) if l else 2000*(abs(b)==7)+100*r.get(b,0)-400*(b==0)
        im = -4*l*r.get(b,0) if l else 5*(r.get(b+1,0)-r.get(b-1,0))
        if re or im:
            marks.append((l,b,l*l-2*b*b,(l+17*b)%p,abs(re)+abs(im),re*re+im*im))
    req(len(marks)==32 and sum(v[5] for v in marks)==6603300, "native support and sigma")
    H = [pow(37,j,p) for j in range(5)]
    iv = [0]+[pow(i,-1,p) for i in range(1,p)]
    def sqrt_unit(a):
        t = next((i for i in range(1,p) if (i*i-a)%p==0),0)
        if not t:
            return ()
        P=p
        for _ in range(1,33):
            t+=P*(((a-t*t)//P)*pow(2*t,-1,p)%p)
            P*=p
        return (t,N-t)
    roots={(u,v):sqrt_unit(v*pow(u,-1,N)%N) for u in set(x[2] for x in marks)
           for v in set(x[2] for x in marks)}
    pairs={}
    is_pure={}
    inverse_extra=[]
    for i,u in enumerate(marks):
        for j,v in enumerate(marks):
            cos=tuple(h*v[3]*iv[u[3]]%p for h in H)
            rr=tuple(t for t in roots[u[2],v[2]] if t%p in cos)
            pairs[i,j]=(cos,rr)
            is_pure[i,j]=(u[:2]==v[:2] or u[:2]==(-v[0],-v[1]))
            if u[2]==v[2] and -1%p in cos and u[:2]!=(-v[0],-v[1]):
                inverse_extra.append((i,j))
    req(len(inverse_extra)==4 and all(marks[i][5]==marks[j][5]==100
                                    for i,j in inverse_extra),
        "exact nonidentical inverse-rail collisions")

    smooth=0
    singular=0
    ns=0
    nc=0
    maxv=0
    for i,u in enumerate(marks):
        for j,k,l in product(range(32),repeat=3):
            if all(is_pure[i,h] for h in (j,k,l)):
                continue
            v,w,z=marks[j],marks[k],marks[l]
            wgt=u[4]*v[4]*w[4]*z[4]
            A,ta=pairs[i,j]
            B,tb=pairs[i,k]
            C,tc=pairs[i,l]
            sm=0; cr=0
            for x,y in product(A,B):
                h=(-1-x-y)%p
                if h not in C:
                    continue
                x0,y0,h0=iv[x],iv[y],iv[h]
                if (u[2]+v[2]*x0+w[2]*y0+z[2]*h0)%p:
                    continue
                if (-v[2]*x0*x0+z[2]*h0*h0)%p or (-w[2]*y0*y0+z[2]*h0*h0)%p:
                    sm+=1
                else:
                    cr+=1
            ns+=sm
            smooth+=wgt*sm
            lift_count=0
            for x,y,h in product(ta,tb,tc):
                v0=(1+x+y+h)%N
                if v0%p:
                    continue
                lift_count+=1
                if v0==0:
                    nc+=1
                    singular+=wgt
                else:
                    req(v0%(p*p)!=0,"non-exact critical lift must have valuation one")
                    maxv=1
            req(lift_count==cr,"critical residue/lift bijection")
    req(ns==109224 and nc==2012 and maxv==1,"mixed unweighted census")
    req(smooth==189788810588616 and singular==6786818405944,"mixed weighted census")

    k=14
    distinct_multiplier=F(k*k,18)*s**4*T
    smooth_bound=distinct_multiplier*F(smooth,4000**4)*N/p
    critical_bound=distinct_multiplier*F(singular,4000**4)*N*(1+F(31*40,41))
    rep22=k*k*s**4*(T*T*sigma*sigma/12+T*a_max**4/6)
    rep211=k*k*s**4*(T*T*sigma/40000+T*2*m_hi*a_max**4)
    total=smooth_bound+critical_bound+rep22+rep211
    req(total < F(1,4),"all mixed + all repeated quartic difference <.25")
    print("smooth",float(smooth_bound),"critical",float(critical_bound),
          "2+2 repeats",float(rep22),"2+1+1 repeats",float(rep211),
          "total",float(total))
    return total


if __name__ == "__main__":
    main()
    from fractions import Fraction
    mixed_upper = check_mixed()
    for k, pure_upper_mils, full_upper_cents in (
        (11, 322, 16), (12, 383, 19), (13, 450, 23), (14, 522, 27)
    ):
        upper = -Fraction(pure_upper_mils, 1000) + mixed_upper * Fraction(k*k, 14*14)
        if not upper < -Fraction(full_upper_cents, 100):
            raise ArithmeticError("complete quartic chronology guard")
        print(f"k={k}: scaled complete real quartic difference < -0.{full_upper_cents:02d}")
