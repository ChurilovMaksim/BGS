#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import permutations
from collections import Counter
import json

def need(ok,tag):
    if not ok: raise RuntimeError(tag)
ZERO=(F(0),F(0));ONE=(F(1),F(0))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def mag(a):return a[0]*a[0]+a[1]*a[1]
def conj(a):return (a[0],-a[1])
def scale(a,q):return (a[0]*q,a[1]*q)
def div(a,b):return scale(mul(a,conj(b)),1/mag(b))
def powc(a,n):
    if n<0:return powc(div(ONE,a),-n)
    v=ONE
    while n:
        if n&1:v=mul(v,a)
        n//=2;a=mul(a,a)
    return v

def poly_mul(p,q):
    v=[ZERO]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): v[i+j]=add(v[i+j],mul(a,b))
    return v

def inner_coeffs(z,q,M):
    numerator=[ONE]; denominator=[ONE]
    for a in z:
        numerator=poly_mul(numerator,[scale(conj(a),-q),ONE])
        denominator=poly_mul(denominator,[ONE,scale(a,-q)])
    c=[]
    for k in range(M+1):
        v=numerator[k] if k<len(numerator) else ZERO
        for j in range(1,min(k+1,len(denominator))):v=sub(v,mul(denominator[j],c[k-j]))
        c.append(v)
    return c

def determinant(a):
    a=[row.copy() for row in a];v=ONE
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]!=ZERO),None)
        if k is None:return ZERO
        if k!=i:a[k],a[i]=a[i],a[k];v=neg(v)
        p=a[i][i];v=mul(v,p)
        for j in range(i+1,len(a)):
            h=div(a[j][i],p)
            if h!=ZERO:
                for t in range(i+1,len(a)):a[j][t]=sub(a[j][t],mul(h,a[i][t]))
    return v

def heat_values(z,q,M):
    N=len(z);base=tuple(range(N));power=[{k:powc(a,k) for k in range(-M,N+M)} for a in z]
    def det(seq):return determinant([[p[k] for k in seq] for p in power])
    den=det(base); out=[];cache={}
    for m in range(1,M+1):
        h=(F(min(m,N)),F(0))
        for i in range(N):
            if i+m<N:continue
            for j in range(N):
                if j==i or j-m>=0:continue
                seq=list(base);seq[i]=i+m;seq[j]=j-m
                sgn=(-1)**sum(seq[a]>seq[b] for a in range(N) for b in range(a+1,N))
                sorted_seq=tuple(sorted(seq))
                if sorted_seq not in cache:cache[sorted_seq]=div(det(sorted_seq),den)
                n=m+i-j
                h=add(h,scale(cache[sorted_seq],sgn*q**(2*n)))
        need(h[1]==0 and 0<=h[0]<=N*N,('heat positive',N,m))
        out.append(h[0])
    return out

def overlaps(lo,hi,lo2,hi2):return max(lo,lo2)<=min(hi,hi2)
roots=[ONE,(F(3,5),F(4,5)),(F(-3,5),F(4,5)),(F(-1),F(0)),(F(0),F(-1))]
checks=Counter();M=32
for N in [1,3,5]:
  for z in [roots[:N]]:
    for r,q in [(F(2,3),F(3,4)),(F(1,2),F(4,5)),(F(3,4),F(2,3))]:
      x=r*r;y=q*q; dA=(1-x)**2/x;dB=(1-y)**2/y
      c=inner_coeffs(z,q,M); c2=inner_coeffs(z,r,M)
      b=[mag(v) for v in c]; b2=[mag(v) for v in c2]
      L=sum(x**k*v for k,v in enumerate(b)); L2=sum(y**k*v for k,v in enumerate(b2));
      tail=x**(M+1);tail2=y**(M+1)
      need(b[0]==y**N and b2[0]==x**N,'constant coefficients')
      need(overlaps(L,L+tail,L2,L2+tail2),'two-height detector symmetry');checks['detector_symmetry']+=1
      floor=(x**N+y**N-2*(x*y)**N)/(1-(x*y)**N)
      need(L+tail>=floor,'subharmonic lower')
      if N>1:need(L>floor,'strict nonregular floor')
      checks['floor']+=1
      S=sum(x**m*v for m,v in enumerate(heat_values(z,q,M),1));Stail=N*N*x**(M+1)/(1-x)
      S2=sum(y**m*v for m,v in enumerate(heat_values(z,r,M),1));S2tail=N*N*y**(M+1)/(1-y)
      a0=(L-y**N)/dB+(1-L)/dA; a1=(L+tail-y**N)/dB+(1-L-tail)/dA
      need(overlaps(S,S+Stail,min(a0,a1),max(a0,a1)),'direct alternant vs detector')
      need(S+S2<=(1-x**N)/dA+(1-y**N)/dB<=S+S2+Stail+S2tail,'offshell reciprocity tail')
      checks['direct_heat_scan']+=2*M;checks['offshell_formula']+=2
# Exact coincident/equispaced structural case via Blaschke coefficients (no confluent determinant needed).
for N,z in [(2,[ONE,(F(-1),F(0))]),(4,[ONE,(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))])]:
    q=F(3,4);r=F(2,3);x=r*r;y=q*q
    b=[mag(v) for v in inner_coeffs(z,q,M)]
    need(all(b[k]==0 for k in range(1,M+1) if k%N),'regular frequency support')
    floor=(x**N+y**N-2*(x*y)**N)/(1-(x*y)**N)
    L=sum(x**k*v for k,v in enumerate(b))
    need(L<=floor<=L+x**(M+1),'regular floor exact interval');checks['regular']+=M
print(json.dumps({'scope':'exact rational finite controls; direct Weyl alternant heat, independent inner coefficient recurrence, rigorous tails','checks':dict(checks),'total':sum(checks.values())},sort_keys=True))
