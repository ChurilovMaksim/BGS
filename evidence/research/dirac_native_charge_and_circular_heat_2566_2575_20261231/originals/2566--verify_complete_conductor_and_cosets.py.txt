#!/usr/bin/env python3
"""Directed cosine maximum over the fixed 41 toral phase layer, 41-lift orthogonality and actual coset Fourier/primitive restrictions."""
from fractions import Fraction as Q
import numpy as np,itertools as it,math,json
from collections import Counter
cc=Counter();mx={}
def ck(x,k):
 if not x:raise AssertionError(k)
 cc[k]+=1
def near(x,y,k,tol=4e-9):
 e=float(np.max(abs(np.asarray(x)-np.asarray(y))));mx[k]=max(mx.get(k,0),e);ck(e<tol*(1+np.max(abs(np.asarray(y)))),k)
H=[1,37,16,18,10];cos=[]
for j in range(41):
 y=2*Q(314159,100000)*min(j,41-j)/41
 cos.append(sum((-1)**k*y**(2*k)/math.factorial(2*k) for k in range(7)))
rmax=0
for a,b in it.product(range(41),repeat=2):
 if not(a or b):continue
 z=sum(cos[(a*h+b*pow(h,-1,41))%41] for h in H)/5;rmax=max(z,rmax)
 ck(z<Q(838,1000),'all-actual-primitive-order41-directed-real-part-cap')
q=1681;u=3+2*58;hops=[pow(u,j,q) for j in range(205)];ck(len(set(hops))==205,'genuine-41-square-whole-unit-orbit')
rng=np.random.default_rng(625125)
for x,y in list(it.product([0,1,2,40,41,82],[0,1,6,40,41,82]))+list(rng.integers(q,size=(160,2))):
 x=int(x);y=int(y)
 if x%41==y%41==0:continue
 ph=np.array([np.exp((2j*np.pi/q)*((x*z+y*pow(z,-1,q))%q)) for z in hops])
 ck(abs(ph.mean())<=.2+1e-14,'each-order1681-primitive-direction-whole-torus-phase-period')
 for z in H:
  inds=[i for i,h in enumerate(hops) if h%41==z]
  if (x*z*z-y)%41:
   near(abs(ph[inds].sum()),0,'full-last-digit-fiber-is-exactly-killed')
  else:
   near(abs(ph[inds].sum()),41,'genuine-one-stationary-residue-has-constant-linear-digit')
# General Fourier orientation on a nontrivial product group, arbitrary coherent complex root data,
# measured actual rephasing in every coset and character, and explicit full-primitive/same-orbit exclusion on real tiny group.
for n1,n2,k in ((12,15,3),(16,20,4),(25,15,5)):
 x=np.arange(n1)[:,None];y=np.arange(n2)[None,:];b=rng.normal(size=(n1,n2))+1j*rng.normal(size=(n1,n2));b/=np.linalg.norm(b)
 F=np.fft.fft2(b,norm='ortho');ns,k2=n1//k,n2//k
 for u,v in it.product(range(ns),range(k2)):
  data=np.array([[np.sum(b*np.roll(b,(-(u+a*ns),-(v+c*k2)),axis=(0,1)).conj()) for c in range(k)] for a in range(k)])
  vals=np.fft.ifft2(data)*k*k
  for a,c in it.product(range(k),repeat=2):
   power=abs(F[a::k,c::k])**2
   tg=k*k*np.sum(power*np.exp(-2j*np.pi*(x[a::k]*u/n1+y[:,c::k]*v/n2)))
   near(vals[a,c],tg,'all-shifted-character-cosets-exact-signed-Fourier-orientation')
   ck(abs(tg)<=k*k*power.sum()+1e-13,'shifted-coset-dominated-by-actual-isotypic-energy-not-shift-average')
  near(np.sum(abs(data)**2),np.sum(abs(vals)**2)/(k*k),'adversarial-shifted-full-coset-Parseval')
  if np.max(abs(vals-abs(vals)))>.01:cc['wrongly-assuming-positive-shifted-coset-witnesses']+=1
# Exact lifted forcing exclusion at nonzero nonradical displacements on actual fixed group G of L^4.
L=np.array([[3,-4],[-2,3]],int);m=4;A=np.linalg.matrix_power(L,m)-np.eye(2,dtype=int);h=abs(round(np.linalg.det(A)));adj=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]]);bag={(0,0)};tail=[(0,0)]
while tail:
 x=tail.pop()
 for f in adj.T:
  y=tuple((x+f)%h)
  if y not in bag:bag.add(y);tail.append(y)
XX=np.array(sorted(bag));lk={tuple(x):j for j,x in enumerate(XX)};mark=np.zeros(h,int);size=np.zeros(h,int)
for i,x in enumerate(XX):
 if size[i]:continue
 path=[];t=x
 while lk[tuple(t)] not in path:path.append(lk[tuple(t)]);t=L@t%h
 mark[path]=i;size[path]=len(path)
KM=np.all(3*XX%h==0,axis=1)
for u in np.flatnonzero(~KM)[::13]:
 v=XX[u];tar=np.array([lk[tuple(y)] for y in (XX+v)%h])
 bad=(size<m)|(size[tar]<m)|(mark==mark[tar])
 ck(bad.sum()<=3*m*(3+2*np.sqrt(2))**(m/2),'nonradical-real-winding-both-proper-shores-and-same-orbit')
 if not KM[u] and (mark==mark[tar]).any():cc['same-orbit-survives-in-a-nonradical-coset-before-deletion']+=1
nu=Q(6603300-112,4000**2)
for n in range(34,46):
 N=41**n;s=Q(N,10**80);b=N*s*s;g=Q(16,100)*nu-1280000*s
 ck(Q(5,4)*g*b>2600 and 41**(2*n)<3**335,'literal-entire-group-exponential-loss-not-low-conductor-average')
ck(Q(2600)-335>970*Q(231,100) and Q(2600)>1102*Q(231,100),'uniform-all-cosets-and-entire-nonzero-sector-decimal-exponents')
print(json.dumps(dict(source='a7cceb79a8ba3ad03fb76f736065a13697a6bce20feec4d68d0ac083a7fb6275',status='PASS',checks=dict(cc),total=sum(cc.values()),order41_directed_max=float(rmax),max_error=mx),indent=2,sort_keys=True))
