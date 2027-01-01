#!/usr/bin/env python3
"""Finite arithmetic controls for db9271eb. Synthetic cyclic orbit/monodromy and small cat groups, not native large-N proof."""
from fractions import Fraction as F
from math import gcd
import numpy as np
import itertools

def require(c, label):
    if not c: raise RuntimeError(label)

def div(n): return [d for d in range(1,n+1) if n%d==0]

def mob(n):
    k=n; p=2; s=1
    while p*p<=k:
        if k%p==0:
            k//=p; s=-s
            if k%p==0: return 0
        p+=1
    return -s if k>1 else s
# Synthetic original primitive orbit, original return shift d and all divisors.
orbit_checks=phase_checks=0
for l in range(1,28):
    for d in range(1,25):
        g=gcd(l,d); seen=set(); cycles=[]
        for x in range(l):
            if x in seen: continue
            cyc=[]; y=x
            while y not in seen:
                seen.add(y); cyc.append(y); y=(y+d)%l
            require(y==x and len(cyc)==l//g,'return orbit')
            cycles.append(cyc)
        require(len(cycles)==g and len(seen)==l,'splitting'); orbit_checks+=1
        # Character phases for one block chosen with period g along cyclic root registration;
        # actual repeated block phase is its exact scalar power.
        for t in (1,2,3):
            B=np.exp(2j*np.pi*(d/g)*t/37)*.7**(d/g)
            phases=np.exp(2j*np.pi*np.arange(g)/g)
            mon=[B*phases[cyc[0]%g] for cyc in cycles]
            for k in (1,l//g,2*l//g,3*l//g):
                k0=l//g
                if k%k0: continue
                Cret=sum(k0* b**(k//k0) for b in mon)
                Croot=sum((B*phases[x%g])**(k//k0) for x in range(l))
                require(abs(Cret-Croot)<1e-10,'powered scalar repeat'); phase_checks+=1
# Pure finite triangular reflection no seam for clocks k<N/2.
seam=0
for N in range(3,42,2):
    for k in range(1,(N+1)//2):
        for p in range(k+1):
            for r in range(p+1):
                for s in range(p+1):
                    require(r+s<N and p+N-r-s>k,'no seam'); seam+=1
# Actual cat subgroup via a finite dual quotient, small m and q: Fourier inversion of
# exact period characteristic, compared to subgroup probability and Mobius expression.
def matmul(A,B,q):
    return [[sum(A[i][k]*B[k][j] for k in range(2))%q for j in range(2)] for i in range(2)]
T=[[3,2],[4,3]]; I=[[1,0],[0,1]]
checks=0
for q in range(2,22):
    allz=np.indices((q,q)).reshape(2,-1).T
    A=I; powers=[]
    for j in range(1,401):
        A=matmul(T,A,q); powers.append(A)
        if A==I: break
    require(A==I,'cat finite order'); period=len(powers)
    exact_per=np.zeros(q*q,dtype=int)
    for j in div(period):
        mask=np.all((allz@np.array(powers[j-1]).T-allz)%q==0,axis=1)
        exact_per[(exact_per==0)&mask]=j
    require(np.all(exact_per>0),'all periods')
    for d in div(period):
        E=(exact_per==d).astype(float).reshape(q,q)
        inv=np.fft.fft2(E)/(q*q)
        M=np.zeros((q,q),dtype=complex)
        l1budget=0
        for e in div(d):
            c=mob(d//e)
            block=(e%exact_per==0).astype(float).reshape(q,q)
            P=np.fft.fft2(block)/(q*q)
            require(np.max(np.abs(P.imag))<1e-11 and P.real.min()>-1e-11,'probability')
            require(abs(np.sum(P.real)-1)<1e-10,'normalization')
            M+=c*P; l1budget+=abs(c)
        require(np.max(np.abs(M-inv))<2e-10,'period Mobius interpolation')
        require(np.sum(np.abs(inv))<=l1budget+1e-10,'L1')
        checks+=1
# Arithmetic clock aggregation of plateau allocation.
c=F(4,5)+F(40,5*(41**3-1)); z=-F(4,3)*c; other=-F(4,3)*(1-c)
require(c==F(6893,8615) and z==F(-27572,25845) and other==F(-2296,8615) and z+other==F(-4,3),'canonical')
print('return cycle controls',orbit_checks,'scalar repetition',phase_checks,'triangular seam',seam,'cat period Möbius',checks)
print('canonical matched allocation',c,z,other,'PASS')
