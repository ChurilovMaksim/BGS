#!/usr/bin/env python3
"""Finite exact scalar/occupation kernels of TRACE2065. No finite onset or signed trace estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import factorial, exp


def signs(r):
    return [(-1)**(r-u.bit_count()) for u in range(1<<r)]


def diff(r,f,j,N):
    return sum(s*f(Q(j+u,N)) for u,s in enumerate(signs(r)))


def exact_differences():
    checks=0
    for r in range(1,11):
        q=signs(r);d=len(q)
        assert q.count(-1)==q.count(1)==d//2
        for k in range(r):
            assert sum(s*u**k for u,s in enumerate(q))==0
            checks+=1
        lead=factorial(r)*2**(r*(r-1)//2)
        assert sum(s*u**r for u,s in enumerate(q))==lead
        for N in (41**2,41**3):
            for j in (0,7,N//4):
                assert diff(r,lambda x:x**r,j,N)==Q(lead,N**r)
                assert diff(r,lambda x:-x**r,j,N)==-Q(lead,N**r)
                assert diff(r,lambda x:x**(r-1),j,N)==0 # zero derivative countertest
                z=diff(r,lambda x:x**r+x**(r+1),j,N)
                assert Q(lead,N**r)<=z<=Q(lead,N**r)*(1+(r+1)*Q(j+d-1,N))
                checks+=4
    return checks


def exact_cube():
    variants=0
    for r in (3,4,5):
        q=signs(r);d=len(q);K=5;N=41**2
        a=[Q(j,N)**r for j in range(K*d)]
        source=[j for j in range(K*d) if q[j%d]<0]+[K*d]*3
        cnt=Counter(source);hist=Counter(cnt.get(j,0) for j in range(K*d+1))
        E=sum(a[j] for j in source if j<K*d)
        for bits in product((0,1),repeat=K):
            target=[j^1 if j<K*d and bits[j//d] else j for j in source]
            tc=Counter(target)
            assert hist==Counter(tc.get(j,0) for j in range(K*d+1))
            assert sum(x!=y for x,y in zip(source,target))==sum(bits)*d//2
            assert sum(cnt.get(j,0)!=tc.get(j,0) for j in range(K*d+1))==sum(bits)*d
            new=sum(a[j] for j in target if j<K*d)
            assert new-E==sum(bits)*Q(factorial(r)*2**(r*(r-1)//2),N**r)
            variants+=1
    return variants


def exact_cyclic_and_sensitivity():
    # Positive noniid, doubly stochastic rational chain, 4 labels, cyclic law.
    P=[[Q(3,8) if i==j else Q(1,8) if (i+j)%2==0 else Q(1,4) for j in range(4)] for i in range(4)]
    assert all(sum(row)==1 for row in P)
    assert all(sum(row[j] for row in P)==1 for j in range(4))
    def elig(word):
        c=Counter(word)
        return sum(c[b]==1 and c[b+1]==0 for b in (0,2))
    m=6;op=Q(0);cy=Q(0);numer=Q(0);checks=0
    for w in product(range(4),repeat=m):
        v=Q(1)
        for i,j in zip(w,w[1:]):v*=P[i][j]
        cp=v*P[w[-1]][w[0]];op+=v/4;cy+=cp
        if elig(w)>0:numer+=cp
        for t in range(m):
            for j in range(4):
                w2=w[:t]+(j,)+w[t+1:]
                assert abs(elig(w)-elig(w2))<=2
                checks+=1
    assert op==1 and cy>=Q(1,2)
    assert 0<numer/cy<1
    # Repeat event calculation by the density identity against open probability.
    scaled=Q(0)
    for w in product(range(4),repeat=m):
        if elig(w)==0:continue
        pr=Q(1,4)
        for i,j in zip(w,w[1:]):pr*=P[i][j]
        scaled+=pr*4*P[w[-1]][w[0]]/cy
    assert scaled==numer/cy
    return checks,cy


def poisson_uniform_fixture():
    vals=[]
    for r in (3,4):
        d=1<<r
        for N in (1000,10000,100000):
            m=3*N//2;s=m/N
            a=1.
            for j in range(d//2):a*=(m-j)/N
            a*=(1-d/N)**(m-d//2)
            p=exp(-s*d)*s**(d//2)
            # Exact combinatorial formula evaluated in floating arithmetic only as illustration.
            assert abs(a/p-1)<.25
            vals.append((r,N,a/p))
    return vals

if __name__=='__main__':
    print('PASS exact signed finite differences + zero-derivative adversary',exact_differences())
    print('PASS exact profile cube occupancy/date/multiplicity/energy',exact_cube())
    print('PASS exact noniid doubly stochastic cyclic density and one-date sensitivity',exact_cyclic_and_sensitivity())
    print('PASS finite uniform-chain Poisson pattern fixture (floating check)',poisson_uniform_fixture())
