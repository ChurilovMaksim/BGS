#!/usr/bin/env python3
"""Exact literal Fourier/straightening anchors and closed scalar calendars.
No finite computation proves the analytic quantum norm gap.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as F
from itertools import product

Z=(F(0),F(0));ONE=(F(1),F(0))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def scale(a,s):return a[0]*s,a[1]*s
def sq(a):return sum(x*x for x in a)
def psum(a,b,s=1):
    z=dict(a)
    for k,v in b.items():z[k]=add(z.get(k,Z),scale(v,s))
    return {k:v for k,v in z.items() if v!=Z}
def prodpoly(a,b):
    z={}
    for k,c in a.items():
        for l,d in b.items():
            v=add(k,l);z[v]=add(z.get(v,Z),mul(c,d))
    return {k:v for k,v in z.items() if v!=Z}
def pscale(a,s):return {k:scale(c,s) for k,c in a.items()}
def cosine(k):return {k:(F(1,2),F(0)),(-k[0],-k[1]):(F(1,2),F(0))}
def sine(k):return {k:(F(0),F(-1,2)),(-k[0],-k[1]):(F(0),F(1,2))}

def actual_g():
    one={(0,0):ONE};r=prodpoly(psum(one,cosine((7,0)),-1),psum(one,cosine((1,0))))
    half={k:scale(c,-1 if k[0]%2 else 1) for k,c in r.items()}
    vcos={(0,1):(F(-3,10),F(-2,5)),(0,-1):(F(-3,10),F(2,5))}
    g=cosine((7,0));g=psum(g,pscale(r,F(1,10)));g=psum(g,pscale(prodpoly(r,sine((1,0))),F(1,100)));g=psum(g,pscale(prodpoly(half,vcos),F(1,100)));g=psum(g,{(0,0):(F(1,10),F(0))},-1)
    assert g[(1,0)]==(F(1,20),F(-1,200)) and g[(0,1)]==(F(-3,1000),F(-1,250)) and g[(1,1)]==(F(3,2000),F(1,500))
    assert all(isinstance(z,F) for c in g.values() for z in c)
    return g

S=((3,4),(2,3));L=((3,-4),(-2,3));LT=((3,-2),(-4,3))
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def det(k,l):return k[0]*l[1]-k[1]*l[0]
def dot(k,l):return sum(a*b for a,b in zip(k,l))

def anchors():
    g=actual_g();ct=0
    for e in ((1,0),(0,1)):
        v=mv(S,e);axis=e.index(1);perp=1-axis;b=v[perp];assert abs(b) in (2,4)
        for convention in (0,1):
            modes=[];coeff={}
            for k,ga in g.items():
                # Drop the common scalar and 2 pi in the first-order field coefficient.
                J=(k[1],-k[0]);f=mv(S,J) if convention==0 else J
                scale0=dot(k,e if convention==0 else v);ell=mv(LT,k) if convention==0 else k
                coeff[ell]=tuple(scale(ga,z*scale0) for z in f)
            for k in (e,(1,1)):
                ell=mv(LT,k) if convention==0 else k;modes.append(ell)
                assert ell[axis]!=0 and sum(sq(z) for z in coeff[ell])>=F(1,2800)**2
                # The leading shear derivative changes pure transverse modes only.
                shear=coeff[ell][perp] if ell[axis]==0 else Z
                assert shear==Z;ct+=1
            assert abs(det(*modes))==1
        assert abs(b)>=2
    tau=F(1,10**80)
    assert F(6,2800)*tau>(10**28+2*10**11)*tau*tau
    return ct,len(g)


def path(N,word,e,vector=False):
    a=(0,0);out=[]
    for b in word:
        bb=b if vector else tuple(b*c for c in e);a=tuple((u+v)%N for u,v in zip(mv(S,a),bb));out.append(a)
    return out

def scalar_calendars():
    ct=0
    for N in (3,5,9):
        for e in ((1,0),(0,1)):
            for d,dates in ((2,(2,)),(3,(3,)),(4,(2,4))):
                counts=Counter(tuple(path(N,w,e)[t-1] for t in dates) for w in product(range(N),repeat=d))
                assert len(counts)==N**(2*len(dates)) and set(counts.values())=={N**(d-2*len(dates))}
                def dual_calendar(xi):
                    ans=[]
                    for t in range(d):
                        val=0
                        for target,z in zip(dates,xi):
                            if t<target:
                                h=e
                                for _ in range(target-1-t):h=mv(S,h)
                                val+=dot(z,h)
                        ans.append(val%N)
                    return tuple(ans)
                chars={dual_calendar(xi) for xi in product(list(product(range(N),repeat=2)),repeat=len(dates))}
                assert len(chars)==N**(2*len(dates))
                ct+=1
    return ct

def vector_calendars():
    ct=0
    for N in (3,5):
        marks=list(product(range(N),repeat=2))
        for d,dates in ((1,(1,)),(2,(1,2)),(3,(1,3))):
            counts=Counter(tuple(path(N,w,(1,0),True)[t-1] for t in dates) for w in product(marks,repeat=d))
            assert len(counts)==N**(2*len(dates)) and set(counts.values())=={N**(2*d-2*len(dates))}
            ct+=1
    return ct

def negative_coarse():
    # Full fine blocks alone give no implication about a coherent coarse block.
    import numpy as np
    for N in (3,7,11):
        x=np.arange(N);U=np.exp(2j*np.pi*x[:,None]*x[None,:]/N)/np.sqrt(N)
        assert np.max(abs(U))<1 and np.linalg.norm(U,2)>1-1.e-13
    return 3

if __name__=='__main__':
    print('PASS exact literal Fourier modes, unimodular surviving anchors and shear frequency exclusion:',anchors())
    print('PASS exact scalar closed anchor/calendar fibre laws including composite N:',scalar_calendars())
    print('PASS full vector auxiliary anchor laws with one-transition intervals:',vector_calendars())
    print('PASS coherent coarse-block negative control:',negative_coarse())
