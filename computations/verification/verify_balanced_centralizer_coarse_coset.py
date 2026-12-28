#!/usr/bin/env python3
"""Exact finite kernels for arbitrary low-determinant centralizer blocks.
Huge integral dates, algebraic unit balancing, shortest-lag fused determinant,
zero-map exclusion and actual low-exponent coarse quotient preimages.
No physical W6 asymptotic simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from functools import lru_cache
from math import gcd,lcm
import random

# Integral quadratic ring Z[sqrt(2)].  L eigenvalue lambda=3+2sqrt(2).
def qadd(x,y):return (x[0]+y[0],x[1]+y[1])
def qneg(x):return (-x[0],-x[1])
def qmul(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def qconj(x):return (x[0],-x[1])
def qnorm(x):return x[0]**2-2*x[1]**2
def qsign(x):
    a,b=x
    if not b:return (a>0)-(a<0)
    if not a:return (b>0)-(b<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    z=a*a-2*b*b
    assert z!=0
    return (1 if a>0 else -1) if z>0 else (1 if b>0 else -1)
def qle(x,y):return qsign(qadd(y,qneg(x)))>=0
LAM=(3,2);LAMINV=(3,-2);ONE=(1,0)
@lru_cache(None)
def qpow(t):
    if t<0:return qconj(qpow(-t))
    z=ONE
    for _ in range(t):z=qmul(z,LAM)
    return z

def balance(x):
    det=abs(qnorm(x));assert det>0;t=0
    # Compare squared algebraic eigenvalues exactly, not floating logs.
    low=qmul((det,0),qpow(-2));high=qmul((det,0),qpow(2))
    while not qle(qmul(x,x),high):x=qmul(x,LAMINV);t-=1
    while not qle(low,qmul(x,x)):x=qmul(x,LAM);t+=1
    assert qnorm(x)!=0 and qle(qmul(x,x),high) and qle(qmul(qconj(x),qconj(x)),high)
    return x,t

# D=aI+bJ, J=[[0,-2],[-1,0]], eigenvalue a+b sqrt(2), L=3I+2J.
I=((1,0),(0,1));L=((3,-4),(-2,3));Linv=((3,4),(2,3))
def mat(x):a,b=x;return ((a,-2*b),(-b,a))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def addmat(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def scalemat(c,A):return tuple(tuple(c*x for x in row) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
@lru_cache(None)
def powL(m):return mat(qpow(m))
def minusI(A):return addmat(A,scalemat(-1,I))
def mv(A,x,q):return tuple(sum(A[i][j]*x[j] for j in range(2))%q for i in range(2))
def plus(x,y,q):return tuple((a+b)%q for a,b in zip(x,y))
def mul(c,x,q):return tuple(c*a%q for a in x)
@lru_cache(None)
def roots(m,q):
    A=minusI(powL(m));D=det(A);d=abs(D);assert q%d==0
    adj=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));t=q//D
    gens=[(t*adj[0][i]%q,t*adj[1][i]%q) for i in range(2)]
    out={(0,0)};todo=[(0,0)]
    while todo:
        x=todo.pop()
        for g in gens:
            y=plus(x,g,q)
            if y not in out:out.add(y);todo.append(y)
    assert len(out)==d
    return frozenset(out)

def zero_on_G(D,m):
    T=minusI(powL(m));d=abs(det(T));adj=((T[1][1],-T[0][1]),(-T[1][0],T[0][0]))
    return all(v%d==0 for row in mm(D,adj) for v in row)

def balancing_fusions():
    rng=random.Random(801);balanced=huge=cases=nonzero=zero=0
    for _ in range(1000):
        x=(rng.randint(-15,15),rng.randint(-15,15))
        if x==(0,0):continue
        epoch=rng.randint(-350,350);orig=qmul(x,qpow(epoch));b,t=balance(orig)
        assert qnorm(b)==qnorm(orig) and qmul(b,qpow(-t))==orig
        assert mm(mat(orig),L)==mm(L,mat(orig)) and det(mat(orig))==qnorm(orig)
        balanced+=1;huge+=max(abs(v).bit_length() for v in orig)>200
    for _ in range(5000):
        m=rng.randint(10,110);x0=(rng.randint(-8,8),rng.randint(-8,8));y0=(rng.randint(-8,8),rng.randint(-8,8))
        if x0==(0,0):x0=(1,0)
        if y0==(0,0):y0=(1,0)
        x=qmul(x0,qpow(rng.randint(-250,250)));y=qmul(y0,qpow(rng.randint(-250,250)))
        b1,t1=balance(x);b2,t2=balance(y);l1=rng.randint(-250,250);l2=rng.randint(-250,250)
        common=l1-t1;relative=l2-t2-common;d=relative%m
        if d>m//2:d-=m
        B=qadd(b1,qmul(b2,qpow(d)))
        orig=qadd(qmul(x,qpow(l1)),qmul(y,qpow(l2)))
        red=qmul(B,qpow(common))
        assert zero_on_G(mat(qadd(orig,qneg(red))),m)
        cap=4*max(abs(qnorm(x)),abs(qnorm(y)))
        bound=qmul((cap,0),qpow(abs(d)+2))
        assert qle((abs(qnorm(B)),0),bound)
        zz=zero_on_G(mat(B),m)
        if qnorm(B)==0:assert B==(0,0) and zz;zero+=1
        elif abs(qnorm(B))<abs(det(minusI(powL(m)))):assert not zz;nonzero+=1
        cases+=1
    # Exact collapsed equality at arbitrary dates, not literal lag zero.
    unique=0
    for m in range(12,65):
      for e1,e2 in [(120,-170),(-240,190),(0,0)]:
        x=qpow(e1);y=qneg(qpow(e2));allowed=[]
        for ell in range(m):
            if zero_on_G(mat(qadd(x,qmul(y,qpow(ell)))),m):allowed.append(ell)
        assert allowed==[(e1-e2)%m];unique+=1
    return balanced,huge,cases,nonzero,zero,unique

def native_preimages():
    cases=order=nontrivial=quotient_pairs=0
    Ds=[qmul((1,2),qpow(145)),qmul((3,-1),qpow(-177)),qmul((2,0),qpow(90)),qpow(-222),qmul((4,1),qpow(-155))]
    for m in range(1,5):
      for ns in [(),(1,),(2,),(3,),(1,2),(1,3),(2,3)]:
        q=lcm(*(abs(det(minusI(powL(z)))) for z in (m,*ns)))
        G=roots(m,q);Rset=sorted({d for d in (1,2,4,7,8,14,16,28,32,49,56,64) if q%d==0})
        for R in Rset:
          K0={x for x in G if mul(R,x,q)==(0,0)};assert len(K0)<=R**2
          B=set(K0)
          for i,n in enumerate(ns):B={plus(x,mv(mat(Ds[i]),y,q),q) for x in B for y in roots(n,q)}
          T=I
          for n in ns:T=mm(T,minusI(powL(gcd(m,n))))
          for x in Ds:
            A=mat(x);Kg={v for v in G if mv(A,v,q) in B};D=scalemat(R,mm(A,T));bound=abs(det(D));assert len(Kg)<=bound
            for v in Kg:assert mv(D,v,q)==(0,0) and mul(bound,v,q)==(0,0);order+=1
            cases+=1;nontrivial+=len(Kg)>1
            vals=[mv(A,v,q) for v in G];im=set(vals);ker=vals.count((0,0));inter=len(im&K0);assert sum(v in K0 for v in vals)==ker*inter and inter<=R**2;quotient_pairs+=1
    return cases,nontrivial,order,quotient_pairs

if __name__=='__main__':
    print('Exact quadratic unit balancing / huge inputs / fused determinant / nonzero kernel exclusions / zero matrices / unique collapsed lags:',balancing_fusions())
    print('Actual native huge-date centralizer preimages / nontrivial / order checks / quotient kernels:',native_preimages())
    print('PASS; finite constituents only, no W6 asymptotic simulation.')
