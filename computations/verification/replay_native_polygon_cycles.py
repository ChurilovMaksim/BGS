"""Exact independent checks for directed polygon permutations; no physical asymptotic."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from collections import Counter
from itertools import permutations
from math import comb, factorial

stats = Counter()


def target(p):
    n = len(p)
    order = [0]
    i = p[1]
    while i:
        order.append(i)
        i = p[(i+1)%n]
    return tuple(order) if len(order)==n else ()


def cycle_type(p):
    seen = set()
    sizes = []
    for i in range(len(p)):
        if i not in seen:
            k = 0
            while i not in seen:
                k+=1
                seen.add(i)
                i = p[i]
            sizes.append(k)
    return tuple(sorted(sizes))


def count_type(qs):
    n = sum(qs)
    tot = factorial(n)
    poly = [1]
    for q in qs:
        tot //= q
        a = [(-1)**k*comb(q,k) for k in range(q)]
        b = [0]*(len(a)+len(poly)-1)
        for i,k in enumerate(poly):
            for j,l in enumerate(a):
                b[i+j]+=k*l
        poly = b
    for v in Counter(qs).values():
        assert tot%factorial(v)==0
        tot //= factorial(v)
    prob = sum(F(x,j+1) for j,x in enumerate(poly))
    assert 0<=prob<=1
    assert (prob==0)==bool((n-len(qs))%2)
    result = tot*prob
    assert result.denominator==1
    return int(result)


def recover(p,order):
    n = len(p)
    gaps = tuple(20 + (i*(i+3)+p[i])%4 for i in range(n))
    m = sum(gaps)
    cuts = [0]
    for l in gaps[:-1]:
        cuts.append(cuts[-1]+l)
    offsets = []
    for i in order:
        offsets.extend([(cuts[i]-len(offsets))%m]*gaps[i])
    sw = [t for t in range(m) if offsets[t-1]!=offsets[t]]
    rec = {(t+offsets[t-1])%m:(t+offsets[t])%m for t in sw}
    assert sorted(rec)==cuts and len(sw)==n
    assert all(rec[cuts[i]]==cuts[p[i]] for i in range(n))
    stats["recovered switches"]+=n
    stats["rooted schedules"]+=1



def main():
    expected = {}
    for n in range(2,10):
        ct = Counter()
        types = set()
        for p in permutations(range(n)):
            stats["permutations"]+=1
            if any(i==j for i,j in enumerate(p)):
                continue
            stats["derangements"]+=1
            qs = cycle_type(p)
            types.add(qs)
            order = target(p)
            if not order:
                continue
            assert (n-len(qs))%2==0
            ct[qs]+=1
            if n<=8:
                recover(p, order)
        for qs in types:
            assert count_type(qs)==ct[qs]
            stats["cycle type counts"]+=1
        expected[n]=sum(ct.values())
        stats["one-cycle targets"]+=sum(ct.values())

    # A fixed cut artificially inserted in the first arc is only a subdivision.
    before = ("AB","CD","EF")
    after = ("A","B","CD","EF")
    p,pp=(1,2,0),(2,1,3,0)
    assert target(p)==(0,2,1) and target(pp)==(0,1,3,2)
    assert "".join(before[j] for j in target(p))=="".join(after[j] for j in target(pp))
    assert target(tuple(range(4)))==(0,1,2,3)

    # In this rational chart Q=u, P=v+c*u*v^2/2+u^3; rho=1+c*u*v.
    # The additional exact u^3 du term telescopes on a closed polygon.
    c=F(1,4)


    def rho(u,v):
        return 1+c*u*v


    def j(u,v):
        return u*v+c*u*u*v*v/4


    def pcoord(u,v):
        return v+c*u*v*v/2+u**3


    def f(u,v):
        return 5+3*u+v-7*u*v+u**3*v**2


    def D(u,v):
        return f(u,0)+f(0,v)-f(0,0)-f(u,v)


    for q in range(2,26):
        for seed in range(1,25):
            us=[F(0)] + [F((i*seed*7+3*i*i)%19-9,24) for i in range(1,q)] + [F(0)]
            vs=[F(0)] + [F((i*i*seed+5*i)%17-8,20) for i in range(1,q)] + [F(0)]
            action = polygon = chord = scalar = rows = F(0)
            amp2 = direct2 = F(1)
            for i in range(q):
                a,b,v = us[i],us[i+1],vs[i]
                action -= j(a,v)-j(b,v)
                polygon += (b-a)*v + c*(b*b-a*a)*v*v/4+(b**4-a**4)/4
                chord += (b-a)*(pcoord(a,v)+pcoord(b,vs[i+1]))/2
                scalar += f(b,v)-f(a,v)
                rows += D(a,v)-D(b,v)
                amp2 *= rho(b,v)/rho(a,v)
                if i>=1:
                    direct2 *= rho(b,v)/rho(a,v)
                assert rho(a,v)>0 and rho(b,v)>0
            assert action==polygon and scalar==rows and amp2==direct2
            if q>=3 and chord:
                stats["noncancelling direct chords"]+=1
            if q>=3 and scalar != sum(f(us[i+1],vs[i])-f(us[i],vs[i]) for i in range(1,q)):
                stats["omitted row-zero correction rejected"]+=1
            stats["rational polygons"]+=1

    assert stats["omitted row-zero correction rejected"]>400
    assert stats["noncancelling direct chords"]>400
    print("admissible totals",expected)
    print(dict(stats))


if __name__ == '__main__':
    main()
