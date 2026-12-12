#!/usr/bin/env python3
"""Exact alphabet, divisor, cyclotomic and sliding-seam guard; optional
bounded matrix diagnostics are separate. Python standard library only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter
import json

def bad(w):
    s=[(a-6*b+c)%7 for a,b,c in zip(w,w[1:],w[2:])]
    return s in ([0,0,3,0,0],[0,0,4,0,0])
def forced(a,b,h):return (a,b,(-a-b)%7,a,(b+h)%7,(-a-b-h)%7,a)
def count(w):return sum(bad(w[j:j+7])for j in range(len(w)-6))
def linear_oper(t,j):return t[j-1]-6*t[j]+t[j+1]
def labels(n):
    h=(n+1)//2
    cuts=[(2*j*n+7)//14 for j in range(8)]
    L={k:[] for k in range(7)}
    for j in range(7):
        for s in range(cuts[j]+1,cuts[j+1]+1):
            L[(j-3)%7].append((s-h)%n)
    assert sorted(sum(L.values(),[]))==list(range(n))
    return L

def finite(n,w):
    # trace of 6 bare steps, both endpoints in the same cell.
    assert w[0]==w[-1] and bad(w)
    inv8=pow(8,-1,n);L=labels(n);c=[0]*n
    for v in product(*(L[k] for k in w[:-1])):
        v=v+(v[0],)
        e=sum(-inv8*(3*x*x-2*x*y+3*y*y) for x,y in zip(v,v[1:]))
        c[e%n]+=1
    H=sum(c); assert min(c)!=max(c) and H>0 and H%n
    # In prime modulus the only polynomial of degree <p vanishing on
    # zeta_p is a scalar times 1+...+X^(p-1). The field norm of this
    # nonzero algebraic integer is a nonzero integer; every other
    # complex conjugate has magnitude at most H.
    low=F(1,n**3*H**(n-2))
    err=F(12*n*n,10**80)
    assert 2*err<low and low>F(1,10**65)
    return dict(N=n,words=H,exponents=c,cut_and_uncut_true_abs_lower=f'1/{2*low.denominator}',bare_abs_lower=f'1/{low.denominator}',true_error=f'{err.numerator}/{err.denominator}')

def main():
    menu={w for w in product(range(7),repeat=7) if bad(w)}
    assert len(menu)==98 and menu=={forced(a,b,h) for a,b,h in product(range(7),range(7),(-3,3))}
    assert all(w[0]==w[-1] for w in menu)
    assert F(200*51,100)+49*5600*F(1,10**80)<3*35
    for i in range(7):
        t=[int(j==i)for j in range(7)]
        h=[0]+[linear_oper(t,j)for j in range(1,6)]
        assert 35*h[3]==t[0]+t[6]-198*t[3]-h[1]-6*h[2]-6*h[4]-h[5]
    # Check every flagged subset on 16 starts: no separated pair iff
    # nonempty selected starts fit into at most seven consecutive places.
    cls=Counter()
    for b in range(1<<16):
        ix=[j for j in range(16)if b>>j&1]
        if not ix:continue
        spaced=any(y-x>=7 for x,y in combinations(ix,2))
        assert spaced==(ix[-1]-ix[0]>=7)
        if not spaced:cls[len(ix)]+=1
    assert sum(cls.values())<=2**7*16
    # Cross-chunk determination: all windows that meet two chunks
    # use only the last six and the first six labels, cyclic included.
    for h in range(13,40):
        n=3*h
        boundary={x for x in range(n)if x%h<6 or x%h>=h-6}
        for j in range(n):
            ix=[(j+t)%n for t in range(7)]
            if len({x//h for x in ix})>1:assert set(ix)<=boundary
    print(json.dumps(dict(menu_size=len(menu),independent_full_words=7**7,seven_center_identity_basis=7,checked_flags=2**16,short_cluster_counts=cls,cyclic_seam_lengths=list(range(13,40)),literal=[finite(n,forced(0,0,3)) for n in (17,19)]),indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('run without optimization')
    main()
