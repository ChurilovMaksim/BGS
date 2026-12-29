#!/usr/bin/env python3
"""Independent continuous H² minimization, explicit centered extremizing sequence, and N=41 windows."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import factorial,pi
from collections import Counter
import json, numpy as np
import scipy.linalg as la
from numpy.polynomial.legendre import leggauss
C=Counter()
# Polynomial times exp(-a u) on one exterior half-line: direct exact rational integration.
def add(x,y):return [a+b for a,b in zip(x+[0]*max(0,len(y)-len(x)),y+[0]*max(0,len(x)-len(y)))]
def der(x):return [j*x[j] for j in range(1,len(x))]
def D(x,a):return add(der(x),[-a*b for b in x])
def inner(x,y,a):return sum(u*v*F(factorial(i+j),1)/(2*a)**(1+i+j) for i,u in enumerate(x) for j,v in enumerate(y))
def en(x,y,a):return (inner(D(D(x,a),a),D(D(y,a),a),a)+2*a*a*inner(D(x,a),D(y,a),a)+a**4*inner(x,y,a))/(4*a**3)
for a in [F(i,3) for i in range(1,12)]:
 f=[F(1),a];assert en(f,f,a)==F(1,2)
 for deg in range(2,9):
  for sign in (-1,1):
   p=[F(0)]*deg+[F(sign,7),F(2,3)];assert en(f,p,a)==0 and en(add(f,p),add(f,p),a)==F(1,2)+en(p,p,a);C['exact_rational_half_line_variations']+=1
# Reconstruct the continuum evaluation representer directly from its differential boundary distributions
# mu=a/4 dx+(delta_l+delta_r)/2+(delta'_l-delta'_r)/(4a). No inverse dictionary solve.
ratios=[]
for a in (.37,1.1,2.4):
 for W in (.8,2.7,4.2):
  cap=1+a*W/4
  for n in (16,64,256,512):
   x=np.linspace(-W/2,W/2,n+1);v=np.ones(n+1)*a*W/(4*n);v[[0,-1]]/=2;v[[0,-1]]+=.5+n/(4*a*W); v[[1,-2]]-=n/(4*a*W)
   K=lambda t:(1+a*abs(t))*np.exp(-a*abs(t));G=K(x[:,None]-x[None,:]);gram=v@G@v;mean=K(x)@v;cent=gram-mean**2;ratio=(v.sum()-mean)**2/cent/(cap-1)
   assert abs(v.sum()-cap)<1e-12 and cap*gram>=cap**2-2e-10 and ratio<=1+3e-7
   if n==512:assert ratio>.993;ratios.append(ratio)
   C['two_sided_edge_derivative_extremizing_sequences']+=1
# A literal full N=41 noncommuting kicked matrix, at a scaled nonzero center .47; the real tiny
# base strength differs from its bare limit by far less than this binary64 resolution.
n=41;i=np.arange(n);x=i[:,None];y=i[None,:];z=np.exp(2j*pi*i/n); M=z[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n); A=np.zeros_like(M)
def env(j):return (1-np.real(z[(7*j)%n]))*(1+np.real(z[j%n]))
A[i,i]=np.real(z[7*i%n])+env(i)*(.1+np.imag(z[i])/100)-.1
A[i,(i+1)%n]=(-3-4j)/1000*env(i+pow(2,-1,n));A[(i+1)%n,i]=np.conj(A[i,(i+1)%n]);av,Q=la.eigh(A);U=Q.conj().T@M@Q
ms=np.arange((5*n+3)//4,7*n//4+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2;budget=sum(w);center=.47
B=1.75*(max(av)-min(av))+.05
# Full energy uses one true coherent matrix at every clock and both signs of the same center.
def vf(h):
 ev=la.eigvals(np.exp(1j*(center+h)*av/n)[:,None]*U);return float(w@(abs(np.mean(ev[None,:]**ms[:,None],axis=1))**2))
V0=vf(0);r=1.7;leg,weights=leggauss(12);cases=[]
for ell in (6,12,22):
 H=2*ell/r; freq=B+2*r;loc=np.arange(1,int(H*freq/pi)+1)*pi/freq;edges=np.sort(np.r_[-H,-loc,0,loc,H]);masses=np.zeros(2);reads=np.zeros(2)
 for l,t in zip(edges,edges[1:]):
  if t-l<1e-12:continue
  hs=(l+t)/2+(t-l)/2*leg
  ker=np.sin(freq*hs)/(pi*hs)*np.sinc(r*hs/(2*pi))**2*np.sinc(r*hs/(ell*pi))**ell
  v=np.array([vf(h) for h in hs]);k=(weights*(t-l)/2)*ker;pos=np.maximum(k,0);neg=np.maximum(-k,0)
  masses+=[sum(pos),sum(neg)];reads+=[v@pos,v@neg]
 signed=masses[0]-masses[1];estimate=(reads[0]-reads[1])/signed;tail=4*2**(-ell)/(pi*r**2*H**2)
 assert all(masses>.01) and abs(signed-1)<tail+2e-13 and abs(estimate-V0)<2*budget*tail/(1-tail)+3e-11
 for val,pr in zip(reads,masses):assert 0<val/pr<budget;C['true_first_tower_full_positive_windows']+=1
 cases.append([ell,format(V0,'.11g'),format(estimate,'.11g'),format(reads[0]/masses[0],'.9g'),format(reads[1]/masses[1],'.9g')])
print(json.dumps(dict(counts=C,least_centered_sharpness_ratio_on_513_point_dict=format(min(ratios),'.8g'),N41_two_means=cases,scope='Physical N=41 finite numerical chart, same literal coupling path up to a binary64-negligible base shift; exact continuum norm controls. No limit of positive means.'),indent=2,sort_keys=True))
