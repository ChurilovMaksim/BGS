"""Exact rational-circle controls for proposed BGS-TRACE-2071.

Exhausts subsets of a 9-node rational circular configuration; includes
nonuniform/wraparound stress, independent elementary identity tests and
sharp pair/triple limits. These finite checks are not a formal proof of
all configurations, real Renyi exponents or a native asymptotic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


def main():
    from fractions import Fraction as F
    from itertools import combinations
    from math import prod
    from random import Random

    def amplitudes(ts):
        n = len(ts)
        # t=tan(angle/4) in (-1,1); X=tan(angle/2), sqrt(1+X^2) rational.
        xy = sorted((2*t/(1-t*t), (1+t*t)/(1-t*t)) for t in ts)
        assert len(set(t for t, _ in xy)) == n
        for x, y in xy:
            assert y > 0 and y*y == 1+x*x
        return [y**(n-2)/prod(abs(x-z) for z, _ in xy if z != x) for x, y in xy]

    count = blocks = 0
    def check(ts):
        nonlocal count, blocks
        a = amplitudes(ts); n = len(a); count += 1
        def alt(i, k):
            return sum((1 if j % 2 == 0 else -1)*a[(i+j) % n] for j in range(k))
        for k in range(1, n+1, 2):
            for i in range(n):
                assert alt(i, k) > 0
                blocks += 1
        if n % 2 == 1:
            b = [alt(i+1, n)/2 for i in range(n)]
        else:
            assert alt(0, n) == 0
            # b_(n-1)=h, b_0=a_0-h, b_1=a_1-a_0+h, ...
            at_zero = []
            prev = F(0)
            for val in a:
                prev = val-prev; at_zero.append(prev)
            lo = max(-x for x in at_zero[1::2]); hi = min(at_zero[::2]); assert lo < hi
            h = (lo+hi)/2
            b = [x+(-h if i%2==0 else h) for i,x in enumerate(at_zero)]
        assert min(b) > 0 and all(b[i-1]+b[i]==a[i] for i in range(n))
        s = sum(x*x for x in a); p = [x*x/s for x in a]
        # Exact weighted-independent-set maxima on the cycle, allowing wrap.
        def path_max(values):
            prev = cur = F(0)
            for x in values: prev,cur = cur,max(cur,prev+x)
            return cur
        def cycle_max(values): return max(path_max(values[1:]),path_max(values[:-1]))
        assert 2*cycle_max(a) <= sum(a)
        assert cycle_max(p) <= F(2,3)
        if n==2:
            assert p == [F(1,2),F(1,2)]; return p
        assert max(p) < F(2,3) and sum(x*x for x in p) < F(1,2)
        for i in range(n):
            assert max(p[i-1],p[(i+1)%n]) > p[i]/4
        for q in (3,4,7):
            assert sum(x**q for x in p) <= F(2,3)**q+2*F(1,6)**q
        return p

    grid=[F(i,6) for i in (-5,-4,-3,-1,0,1,2,4,5)]
    for n in range(2,len(grid)+1):
        for ts in combinations(grid,n): check(ts)
    rng=Random(2071)
    for n in (3,4,5,8,11,15,20,23,29):
        for _ in range(3): check([F(v,97) for v in rng.sample(range(-95,96),n)])
    for n in range(3,10):
        ext=[F(j,2*n) for j in range(1,n-2)]
        eps=F(1,10**15)
        tri=sorted(check([-eps,F(0),eps]+ext),reverse=True)
        assert max(abs(tri[i]-v) for i,v in enumerate((F(2,3),F(1,6),F(1,6)))) < F(1,10**10)
        pair=sorted(check([F(0),eps]+[F(j,2*n) for j in range(1,n-1)]), reverse=True)
        assert abs(pair[0]-F(1,2))+abs(pair[1]-F(1,2))<F(1,10**10)
    # The degenerate triangle's second moment is fixed, and each higher
    # integer moment decreases along u=1/2,...,1, by exact finite replay.
    for q in range(2,11):
        vals=[]
        for j in range(50,101):
            u=F(j,100); v=u*u+(1-u)**2
            ps=[1/(1+v),u*u/(1+v),(1-u)**2/(1+v)]
            assert sum(x*x for x in ps)==F(1,2)
            vals.append(sum(x**q for x in ps))
        assert all(x>=y for x,y in zip(vals, vals[1:]))
    # Algebraic check for the analytical derivative identity (B), through
    # the exact polynomial numerator recurrence with rational b, no trig.
    for ell in range(1,8):
        n = 2*ell
        for b in (F(-4,3),F(0),F(1),F(11,5)):
            ca=[F(1)]
            for j in range(n):
                cc=[F(0)]*(len(ca)+1)
                for d,x in enumerate(ca):
                    cc[d]+=b*x
                    cc[d+1]+=(n-1-2*j+d)*x
                    if d: cc[d-1]+=d*x
                while len(cc)>1 and cc[-1]==0: cc.pop()
                ca=cc
            assert ca == [prod(b*b+(2*r-1)**2 for r in range(1,ell+1))]
    print(f'PASS: {count} simple rational-circle fixtures; {blocks} strict odd cyclic block inequalities; all edge, independent-set, concentration, sharpness, derivative-polynomial and degenerate-triangle checks passed.')


if __name__ == '__main__':
    main()
