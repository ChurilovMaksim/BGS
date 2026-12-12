#!/usr/bin/env python3
"""Independent finite guards for Gaussian flags G, U and weak-pressure C8–10.
Exact integer support/rate checks; separate high-precision (not interval)
quadrature/hypergeometric spot checks. Not a proof of the analytic limits.
Requires Python 3.10+ and mpmath.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from functools import lru_cache
from itertools import permutations
from math import comb, factorial
from fractions import Fraction as Q
import mpmath as mp
import random


def det(a):
    if not a:
        return 1
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]) if x)


def adj(a):
    d=len(a)
    return [[(-1)**(i+j)*det([r[:i]+r[i+1:] for r in a[:j]+a[j+1:]])
             for j in range(d)] for i in range(d)]


def masks(a):
    return [sum((1<<i) for i,x in enumerate(r) if x) for r in a]


def tops(a):
    # Tight row-index sets of a, and the number of longest strict chains.
    rr=masks(a)
    states={}
    for s in range(1<<len(a)):
        c=0
        for i,r in enumerate(rr):
            if s>>i&1:
                c |= r
        if c.bit_count()!=s.bit_count():
            continue
        p=max((n for t,(n,_) in states.items() if not (t & ~s)),default=-1)
        states[s]=(p+1,sum(e for t,(n,e) in states.items()
                              if n==p and not (t & ~s)) or 1)
    return states


def rates(b):
    rr=masks(b)
    return [s.bit_count()-sum(not (r&~s) for r in rr)
            for s in range(1<<len(b))]


def check(a):
    d=len(a)
    if det(a)==0:
        return 0
    b=adj(a)
    assert all(sum(a[i][l]*b[l][j] for l in range(d))==(i==j)*det(a)
               for i in range(d) for j in range(d))
    full=(1<<d)-1
    u,v=tops(a),tops(b)
    delta=rates(b)
    assert min(delta)==0
    assert u[full]==v[full]
    assert set(u)=={s for s,gap in enumerate(delta) if not gap}
    # Enumerate maximal deletion paths in C9, summing only positive rates.
    r,e=u[full]
    jmax,npaths,w=0,0,Q(0)
    for p in permutations(range(d)):
        s=full
        product,z=1,0
        for i in p:
            s-=1<<i
            z+=not delta[s]
            product*=delta[s] or 1
        jmax=max(jmax,z)
        if z==r:
            w+=Q(1,product)
            npaths+=1
    assert jmax==r and npaths>=e and w>0
    # Matched SCC partition/order: independently enumerate its linear extensions.
    p=next(p for p in permutations(range(d)) if all(a[i][p[i]] for i in range(d)))
    reach=[sum(1<<j for j in range(d) if a[i][p[j]]) for i in range(d)]
    for k in range(d):
        for i in range(d):
            if reach[i]>>k&1:
                reach[i]|=reach[k]
    ss=sorted(set(reach))
    assert len(ss)==r
    # Inclusion-reversed reachability lists are exactly the source-first orders.
    assert sum(all((y&~x) or x==y for i,y in enumerate(order)
                   for x in order[i+1:]) for order in permutations(ss))==e
    return 1


def laplace(b,z):
    D=rates(b)
    @lru_cache(None)
    def f(s):
        return (1+sum(f(s^(1<<i)) for i in range(len(b)) if (s>>i)&1))/(z+D[s])
    return f((1<<len(b))-1)


def exact():
    n=0
    for d in (1,2,3):
        for pat in range(1<<(d*d)):
            a=[[(pat>>(i*d+j))&1 for j in range(d)] for i in range(d)]
            n+=check(a)
    rng=random.Random(926753)
    for _ in range(1024):
        a=[[rng.choice([-1,0,0,1]) for _ in range(4)] for _ in range(4)]
        n+=check(a)
    # Exact Laplace transforms of diagonal, full, triangular and cycle cases.
    # Clearing (z(z+1)...(z+d-1))^(d+1) gives numerator degree < d(d+1),
    # apart from the d=1 full calculation where the formulas coincide.
    tests=0
    for d in range(1,8):
        mono=[[int(i==j) for j in range(d)] for i in range(d)]
        dense=[[1+int(i==j) for j in range(d)] for i in range(d)]
        for z0 in range(1,d*(d+1)+3):
            z=Q(z0)
            assert laplace(mono,z)==sum(comb(d,j)*factorial(j)/z**(j+1)
                                            for j in range(d+1))
            assert laplace(dense,z)==1/z+d/z**2
            tests+=2
            if d==2:
                assert laplace([[1,1],[0,1]],z)==1/z+2/z**2+1/z**3
                tests+=1
            if d==3:
                cycle=[[1,1,0],[0,1,1],[1,0,1]]
                assert laplace(cycle,z)==6/z**2-2/z+3/(z+1)
                tests+=1
    print(f'exact: {n} nonsingular matrices, {tests} rational Laplace evaluations')


def J(t):
    # A=[[2,1],[1,2]], det 3. On the projective line z=tan(theta),
    # J=4 int_{-1}^1 |z|^{-t}|(2+z)(1+2z)|^{-q} dz
    # by reciprocity. Cancel each endpoint singularity analytically.
    m=mp.mpf
    q=1-t
    total=0
    for sign, length in ((-1,m('.5')),(1,m('.25'))):
        def fun(u):
            z=-m('.5')+sign*length*u**(1/t)
            return abs(z)**(-t)*abs(2+z)**(-q)
        total+=length**t*2**(-q)/t * mp.quad(fun,[0,1])
    for sign, length in ((-1,m('.25')),(1,m('1'))):
        def fun(u):
            z=sign*length*u**(1/q)
            return abs((2+z)*(1+2*z))**(-q)
        total+=length**q/q * mp.quad(fun,[0,1])
    return 4*total


def numeric():
    mp.mp.dps=65
    fmt=lambda x:mp.nstr(x,20)
    n=0
    for tt in ('0.05','0.01','0.002','0.001'):
        t=mp.mpf(tt)
        a=(1-t)/2
        err=[]
        for ll in ('0.2','1.3','25','100'):
            l=mp.mpf(ll)
            K=mp.exp(l/t)
            # d=1,A=1. Expand cosine for |K|<1 and continue along the real axis.
            val=2**(1-t)*mp.gamma(a)**2*mp.hyp2f1(a,a,mp.mpf('.5'),-K*K)*K
            predicted=2*mp.pi*mp.exp(l)*(1+l)
            err.append(abs(val/predicted-1))
            n+=1
        tj=t*J(t)
        assert max(err)<2*t
        assert abs(3*tj/8-1)<5*t
        print(f't={tt}, max scalar relative onset error {fmt(max(err))}, t J(t)={fmt(tj)}')
    # Fixed positive t: coefficient of K^{-q} log K, compared with G1.
    for tt in ('0.1','0.25','0.5','0.85'):
        t=mp.mpf(tt)
        a=(1-t)/2
        c=2**(1-t)*mp.sqrt(mp.pi)*mp.gamma(a)/mp.gamma(t/2)
        def val(l):
            K=mp.exp(l)
            return 2**(1-t)*mp.gamma(a)**2*mp.hyp2f1(a,a,mp.mpf('.5'),-K*K)*K**(1-t)
        delta=(val(160)-val(80))/80
        assert abs(delta/(2*c)-1)<mp.mpf('1e-55')
        n+=2
    print(f'numerical: {n} hypergeometric evaluations, 4 angular integrals')


if __name__=='__main__':
    exact()
    numeric()
