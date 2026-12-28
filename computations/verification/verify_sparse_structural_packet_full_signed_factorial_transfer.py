"""Finite/adversarial BGS-TRACE-2027 controls; no native asymptotic is tested.

Exact finite groups, rational continuous cardinal splines at rational points,
Gaussian-integer character sums, product and block-rank enumerations.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache, reduce
from itertools import product
from math import comb, factorial, gcd, prod


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def scale(x, a):
    return a*x[0], a*x[1]


def conj(z):
    return z[0], -z[1]


def sq(z):
    return z[0]**2+z[1]**2


def gsum(xs):
    return reduce(add, xs, (0, 0))


def gprod(xs):
    return reduce(mul, xs, (1, 0))


I4 = ((1, 0), (0, 1), (-1, 0), (0, -1))
A = tuple(product(range(4), repeat=2))


def lin(a, x):
    return (a[0]*x[0]+a[1]*x[1]) % 4


def fd(f, a):
    return gsum(mul(y, I4[lin(a, x)]) for x, y in f.items())


def subgroup_tests():
    f = {x: (2*x[0]+x[1]-3, x[1]**2-x[0]) for x in A}
    ordinary = sum(sq(z) for z in f.values())
    count = 0
    for M, P in ((3, 5), (4, 4), (4, 6), (8, 2)):
        G = tuple(product(range(M), range(P)))
        for v in ((1, -3, 6, 0), (2, 4, -6), (4, 8), (6, -12, 0), (0, 0, 5)):
            g = reduce(gcd, v, 0)
            image = {((g*x) % M, (g*y) % P) for x, y in G}
            law = Counter({(0, 0): 1})
            for k in v:
                nxt = Counter()
                for (u, w), n in law.items():
                    for x, y in G:
                        nxt[(u+k*x) % M, (w+k*y) % P] += n
                law = nxt
            assert set(law) == image and len(set(law.values())) == 1
            assert sum(law.values()) == len(G)**len(v)
            ker = [a for a in G if not (a[0]*g % M or a[1]*g % P)]
            assert len(ker) == gcd(g, M)*gcd(g, P) <= g*g
            assert len(image)*len(ker) == len(G)
            if M == P == 4:
                left = F(sum(sq(fd(f, a)) for a in image), len(image))
                right = sum(mul(z, conj(f[y]))[0] for x, z in f.items()
                            for y in A if ((x[0]-y[0]) % M, (x[1]-y[1]) % P) in ker)
                assert left == right <= ordinary*len(ker)
            count += 1
    # Maximal torsion is real, including coefficients k=(4,8):
    const = {x: (1, 0) for x in A}
    assert sq(fd(const, (0, 0))) == len(A)**2 > sum(sq(z) for z in const.values())
    return count


@lru_cache(maxsize=None)
def spline(t, L, s):
    """Irwin-Hall, periodized; unit integral, even s and sh <= 1 here."""
    assert s % 2 == 0 and s <= L
    z = (t + F(1, 2)) % 1 - F(1, 2)
    if abs(z)*L >= F(s, 2):
        return F(0)
    return F(L, factorial(s-1))*sum((-1)**j*comb(s,j)*max(F(0), L*z+F(s,2)-j)**(s-1)
                                    for j in range(s+1))


def splines_and_partition():
    n = 0
    for L, s in ((8, 4), (12, 6), (14, 8)):
        for t in (F(i, 2*L+1) for i in range(-2*L, 2*L+1)):
            vals = [spline(t-F(i,L),L,s) for i in range(L)]
            assert sum(vals) == L and min(vals) >= 0 and max(vals) <= L
            assert sum(v != 0 for v in vals) <= s
            assert abs(t % 1-F(1,2)) <= F(1,2)
            n += 1
    # Finite truncations of the gcd sum versus its elementary divisor majorant
    # and coordinate-product factorization; nonprimitive modes and axes retained.
    for r, s, t, L, cap in ((4,4,2,2,3), (4,4,2,3,4), (5,6,3,2,2)):
        weights = {k: (F(1) if abs(k)<=L else F(L,abs(k))**s) for k in range(-cap,cap+1)}
        lhs=sum(reduce(gcd,v,0)**t * prod(weights[x] for x in v)
                for v in product(weights,repeat=r) if any(v))
        rhs=sum(a**t * ((sum(w for k,w in weights.items() if not k%a))**r-1)
                for a in range(1,cap+1))
        assert lhs <= rhs
        n+=1
    return n


def packet_tests():
    # Physical root group Z/4 x Z/4; complex signed amplitudes invariant under
    # coordinate swap. All cell translates, including carrier-dependent choices.
    L, s, r = 8, 4, 4
    f = {x:(1+x[0]*x[1], x[0]+x[1]-3) for x in A}
    F2=sum(sq(v) for v in f.values())
    masks = (lambda x,y:True,lambda x,y:sorted(x)==sorted(y),
             lambda x,y:sorted(x)!=sorted(y))
    carriers = (((1,0),(0,1),(3,2),(2,2)), ((2,0),(0,0),(0,0),(0,0)))
    cells=tuple(product(range(L),repeat=r))
    count=0
    for Xi in carriers:
        base=[]
        for mask in masks:
            a = defaultdict(lambda:(0,0))
            for x in A:
                for y in A:
                    if mask(x,y):
                        v=tuple((u-v)%4 for u,v in zip(x,y))
                        a[v]=add(a[v],mul(f[x],conj(f[y])))
            base.append(a)
        # Discrete Fourier transform on G of the signed displacement atlas is
        # exact on the full and same-orbit groups. The latter is not m times it.
        for a,b,off in zip((base[0],),(base[1],),(base[2],)):
            for chi in A:
                assert fd(a,chi)==(sq(fd(f,chi)),0)
                class_term=sum(sq(fd({x:z for x,z in f.items() if tuple(sorted(x))==O},chi))
                               for O in {tuple(sorted(v)) for v in A})
                assert fd(b,chi)==(class_term,0) and fd(off,chi)==(sq(fd(f,chi))-class_term,0)
                count+=1
        assert F2 <= gsum(base[1].values())[0]
        # Tabulate rational strengths via separable cardinal-spline tables,
        # exact integers on common denominator Q. Full sum of packet masses,
        # and sup absolute discrepancy dominates their total variation.
        tables=[[spline(F(j,4)-F(b,L),L,s) for b in range(L)] for j in range(4)]
        den=1
        for row in tables:
            for v in row:
                den=den*v.denominator//gcd(den,v.denominator)
        mats=[[int(v*den) for v in row] for row in tables]
        q=L**r; Q=den**r
        for a in base:
            total=gsum(a.values())
            assert total[1]==0
            cvals=[]
            for b in cells:
                g=gsum(scale(z,prod(mats[lin(c,v)][j] for c,j in zip(Xi,b))) for v,z in a.items())
                cvals.append(g)
            assert gsum(cvals)==scale(total,q*Q)
            # l1 bound via stronger taxicab norm on each complex error
            ds=[abs(g[0]-Q*total[0])+abs(g[1]-Q*total[1]) for g in cvals]
            assert sum(ds)<=q*max(ds)
            if a is not base[2]:
                assert cvals[0][1]==0 and cvals[0][0]>=total[0]*Q
            count+=len(cvals)
        # Degenerate carrier collapses the support of multiple bins.
        assert any(all(prod(mats[lin(c,v)][j] for c,j in zip(carriers[1],b))==0
                       for v in A) for b in cells)
    return count


def partitions(k):
    def go(j, blocks):
        if j==k:
            yield tuple(tuple(x) for x in blocks);return
        for i in range(len(blocks)):
            b=[x[:] for x in blocks];b[i].append(j);yield from go(j+1,b)
        yield from go(j+1,blocks+[[j]])
    return tuple(go(0,[]))


def factorial_tests():
    # Pivot-key injectivity of EVERY zero-block stratum, not only generic tuples.
    n=0
    for k in range(2,6):
        E=2
        ms=[(*a,-sum(a)) for a in product(range(-E,E+1),repeat=k-1) if abs(sum(a))<=E]
        for pi in partitions(k):
            allcases=defaultdict(set)
            for m in ms:
                vals=[sum(m[i] for i in B) for B in pi]
                zero=tuple(i for i,v in enumerate(vals) if not v)
                nonzero=[i for i,v in enumerate(vals) if v]
                if not nonzero:
                    continue
                assert len(nonzero)>=2
                piv={pi[i][0] for i in (*zero,nonzero[0])}
                key=tuple(x for j,x in enumerate(m) if j not in piv)
                assert len(key)==k-1-len(zero) and key not in allcases[zero]
                allcases[zero].add(key);n+=1
            assert all(len(case)<=(2*E+1)**(k-1-len(z)) for z,case in allcases.items())
    # Toy three-phase unitary, compare complete factorial Fourier coefficient,
    # including zero block factors N, negative powers and twisted positions.
    # Hard-coded independent DFT split checked by explicit Cartesian averaging.
    labels=(0,1,2); N=len(labels)
    for k in (2,3):
        for a in product(range(-2,3),repeat=k-1):
            m=(*a,-sum(a));piavg=(0,0)
            for pi in partitions(k):
                clocks=[sum(m[i] for i in B) for B in pi]; active=[j for j,t in enumerate(clocks) if t]
                nu=prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in pi)
                p=gprod(gsum(I4[x*t%4] for x in labels) for t in clocks)
                if active:
                    # Rank-one toy packet (partition identity independent of r).
                    # Character coefficients depend on block POSITIONS even if clocks coincide.
                    bins=[]
                    for b in range(8):
                        z=(0,0)
                        for xs in product(labels,repeat=len(active)):
                            arg=sum((j+1)*x for j,x in zip(active,xs))%4
                            val=I4[sum(clocks[j]*x for j,x in zip(active,xs))%4]
                            z=add(z, scale(val,spline(F(arg,4)-F(b,8),8,4)*N**(len(pi)-len(active))))
                        bins.append(z)
                    assert gsum(bins)==scale(p,8)
                else:
                    assert p==(N**len(pi),0)
                piavg=add(piavg,scale(p,nu))
            direct=gsum(I4[sum(x*t for x,t in zip(xs,m))%4] for xs in product(labels,repeat=k)
                        if len(set(xs))==k)
            assert direct==piavg;n+=1
    # Why independent carriers on repeated shores in ALL orders matter:
    # f=1 on Z/4 yields F=4 with prob 1/4, else zero.
    vals=[abs(gsum(I4[(i*j)%4] for i in range(4))[0]) for j in range(4)]
    assert sum(prod(v) for v in product(vals, repeat=4)) == 4**4
    assert F(sum(v**4 for v in vals),4) > F(sum(v*v for v in vals),4)**2
    return n


if __name__=="__main__":
    print("image/index/coset checks:",subgroup_tests())
    print("spline and divisor checks:",splines_and_partition())
    print("exact signed packet and character checks:",packet_tests())
    print("zero-stratum pivots and signed factorial checks:",factorial_tests())
    print("PASS; finite algebra/controls only, no native limit asserted")
