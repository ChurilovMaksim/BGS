#!/usr/bin/env python3
"""Finite arithmetic and exact Fourier checks for 5b5fa314. No native trace simulation."""
from fractions import Fraction as F
from math import gcd
import numpy as np

def require(c, label):
    if not c: raise RuntimeError(label)

def matmul(A,B,q):
    return [[sum(A[i][k]*B[k][j] for k in range(2))%q for j in range(2)] for i in range(2)]

def valuation(x,p):
    if x==0: return 100000
    k=0
    while x%p==0: x//=p; k+=1
    return k

p=41
T=[[3,2],[4,3]]
I=[[1,0],[0,1]]
orders=0
for a in range(1,4):
    q=p**a; d=5*p**(a-1); A=I; count={}
    for j in range(d):
        b=min(a, min(valuation((A[i][k]-(i==k))%q,p) for i in range(2) for k in range(2)))
        count[b]=count.get(b,0)+1
        expected=a if j==0 else (0 if j%5 else min(a,1+valuation(j,p)))
        require(expected==b,('valuation',a,j))
        if j: require(A!=I,('order',a,j))
        A=matmul(T,A,q); orders+=1
    require(A==I,('closure',a))
    mass={0:F(4,5),a:F(1,d)}
    mass.update({b:F(p-1,5*p**b) for b in range(1,a)})
    require(sum(mass.values())==1,'mass')
    require({b:F(n,d) for b,n in count.items()}==mass,('frequency',a))
    prob0=sum(mass[b]*F(1,p**(2*(a-b))) for b in mass)
    require(prob0==(F(p+1,p**a)+F(4-p,p**(2*a)))/5,('zero',a))
    for c in range(1,a+1):
        require(sum(mass[b] for b in mass if b>=c)==F(1,5*p**(c-1)),('fourier',a,c))
        v=c-1
        value=sum(mass[b]*F(1,p**(2*(a-b))) for b in mass if b<=v)
        require(value==F(p**(v+1)+4-p,5*p**(2*a)),('nonzero',a,v))
c0=F(4,5)+F(p-1,25)*(F(p+1,p*p-1)+F(4-p,p**3-1))
require(c0==F(36146,43075),'mean')
require(4*c0==F(144584,43075) and 4*(1-c0)==F(27716,43075),'canonical')
# Rational tent integral by affine substitution t=3/2+s, symmetric integrand; area 2*16*(1/4)/3.
require(F(2*16,12)==F(8,3) and F(3,2)*F(8,3)==4,'weight')
# Synthetic quotient Fourier inversion only: exact group charge tested on small finite cyclic groups.
rng=np.random.default_rng(1282); checks=0
for D,Q in ((8,2),(12,3),(18,6),(20,5),(21,7),(30,10)):
    for rep in range(7):
        z=rng.integers(-2,3,D)+1j*rng.integers(-2,3,D)
        C=np.array([sum(np.roll(z,-v)*z.conj()) for v in range(D)])
        pushed=np.array([sum(C[q::Q]) for q in range(Q)])
        FT=np.array([abs(sum(z*np.exp(2j*np.pi*k*np.arange(D)/Q)))**2 for k in range(Q)])
        inv=np.fft.fft(FT)/Q
        require(np.max(np.abs(pushed-inv))<2e-8,('inversion',D,Q,rep))
        checks+=Q
        # An erroneous physical-cover collapse would set every nonzero charge to zero.
        require(np.any(np.abs(pushed[1:])>1e-8),('wrong-cover control',D,Q,rep))
print('exact p-adic date/period checks',orders,'Fourier charge checks',checks)
print('canonical fractions',c0,4*c0,4*(1-c0),'PASS')
