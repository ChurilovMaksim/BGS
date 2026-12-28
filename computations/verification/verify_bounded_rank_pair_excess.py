"""Finite discrete kernels for rank-bounded transport of pair excess.

Integer grid with all weakly interlacing moves including closed
endpoints, exact cyclic integration by parts and canonical rational
clock energies. No floating point, asymptotic native claim, or CI bypass.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def counts(x, q):
    out = [0]*q
    for a in x:
        out[a%q] += 1
    return tuple(out)


def prim(d):
    f = [0]
    for v in d:
        f.append(f[-1]+v)
    assert f[-1] == 0
    return f


def conv(k, x):
    q = len(x)
    return [sum(k[(i-j)%q]*y for j,y in enumerate(x)) for i in range(q)]


def pair(k, x):
    return sum(a*b for a,b in zip(conv(k,x),x))


def tv(k):
    return sum(abs(a-k[i-1]) for i,a in enumerate(k))


def grid():
    moves = bounds = centered_saturations = odd_parts = 0
    for q,n in [(4,3),(5,4)]:
        xs = list(combinations_with_replacement(range(q),n))
        arrays = [counts(x,q) for x in xs]
        assert len(set(arrays)) == len(arrays)
        for x,mass in zip(xs,arrays):
            gaps = [range(x[j], (x[j+1] if j+1<n else x[0]+q)+1) for j in range(n)]
            for y in product(*gaps):
                mass2 = counts(y,q)
                d = [b-a for a,b in zip(mass,mass2)]
                f = prim(d)
                assert max(f)-min(f) <= 1
                moves += 1
        kernels = [tuple(i==0 for i in range(q)),tuple((2*i+1)%5-2 for i in range(q))]
        for kernel in kernels:
            transforms = [conv(kernel,x) for x in arrays]
            sums = [pair(kernel,x) for x in arrays]
            totals = tv(kernel)
            for i,a in enumerate(arrays):
                for j,b in enumerate(arrays):
                    d = [v-u for u,v in zip(a,b)]
                    f = prim(d)
                    span = max(f)-min(f)
                    arcs = [sum(d[(k+u)%q] for u in range(s))
                            for k in range(q) for s in range(q+1)]
                    assert max(map(abs,arcs)) == span
                    diff = max(abs(v-u) for u,v in zip(transforms[i],transforms[j]))
                    assert 2*diff <= span*totals
                    assert abs(sums[i]-sums[j]) <= n*span*totals
                    centered_saturations += int(diff>0 and 2*diff==span*totals)
                    # Difference of non-even pairs equals that for their symmetric part.
                    even2 = [kernel[t]+kernel[-t%q] for t in range(q)]
                    if i==0:
                        assert (pair(even2,b)-pair(even2,a))==2*(sums[j]-sums[i])
                        odd_parts += 1
                    bounds += 1
    assert centered_saturations and odd_parts
    return moves,bounds,centered_saturations,odd_parts


def wt(m,n):
    return 16*max(0,n-abs(4*m-6*n))**2  # denominator n^2


def canonical():
    tests = crowd = 0
    for n in (41,64,127,256,1025,4096):
        band = list(range(5*n//4,7*n//4+1))
        s = sum(wt(m,n) for m in band if m%2)
        assert abs(F(s,n**3)-F(4,3)) <= F(32,n)
        for rank in sorted(set([1, min(5,n), n//3, n])):
            direct = sum(wt(m,n)*(n*n-(n-rank+rank*(-1)**m)**2) for m in band)
            assert direct == 4*rank*(n-rank)*s
            tests += 1
    # Mean density one in the common weak unit-clock limit: a large pile
    # of k=o(n) labels added to an (n-k)-clock. For k much greater than
    # sqrt(n) the separate energies diverge but altering ONE piled label
    # changes the energy only O(k/n). Check all exact integer clocks.
    for n,k in ((1000,100),(8000,400),(27000,900)):
        h = n-k
        assert 4*h < 5*n and 8*h > 7*n
        band = range(5*n//4,7*n//4+1)
        vals = [(m, wt(m,n), k+(h if m%h==0 else 0)) for m in band]
        energy_num = sum(w*t*t for m,w,t in vals)
        changed_num = sum(w*(t-1+(-1)**m)**2 for m,w,t in vals)
        assert energy_num == k*k*sum(w for _,w,_ in vals)
        assert energy_num-changed_num == 4*(k-1)*sum(w for m,w,_ in vals if m%2)
        crowd += 1
    return tests,crowd


if __name__ == "__main__":
    inter, cases, sharp, symmetry = grid()
    two, crowded = canonical()
    print(f"PASS: {inter} closed weak-interlacing moves; {cases} exact cyclic "
          f"arc/linear/pair bounds, {sharp} positive saturations, {symmetry} "
          f"even-part tests; {two} rational two-sign canonical readouts and "
          f"{crowded} rare-pile rank-one cases. No native limit tested.")
