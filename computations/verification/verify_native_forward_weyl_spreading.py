#!/usr/bin/env python3
"""Finite cubic packet, cone/area and native-mechanics tests, not proofs of asymptotic bounds."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction as F
from math import pi,exp,comb
import numpy as np
import json
rng=np.random.default_rng(411023)
# Explicit cubic Taylor packet cancellation at zero on all three mixed monomials; true midpoint phase.
tay=jet=twirls=0;worst=0
for N in (21,41,81,121,257):
 x=np.arange(-(N//2),N//2+1);freq=range(-3,4)
 def gu(s,j=0):
  out=np.zeros_like(x,float)
  for l in (-1,0,1):
   t=x+s+l*N;a=pi/N;z=np.exp(-a*t*t)
   out+=z*(1 if j==0 else (-2*a*t if j==1 else 4*a*a*t*t-2*a))
  return out
 norm=np.linalg.norm(gu(0));G=lambda s,j=0:gu(s,j)/norm
 def wk(a,b):return np.exp(1j*pi*a*b/N+2j*pi*b*x/N)*G(a)
 for a,b in product(freq,repeat=2):
  if a==b==0:continue
  q=2j*pi*b*x/N;f0=G(0);first=q*f0+a*G(0,1);second=(2j*pi*a*b/N+q*q)*f0+2*q*a*G(0,1)+a*a*G(0,2)
  err=np.linalg.norm(wk(a,b)-f0-first-second/2);ratio=err*N**1.5/(abs(a)+abs(b))**3
  assert ratio<14;worst=max(worst,ratio);tay+=1
 for axes in (((1,0),(1,0),(1,0)),((0,1),(0,1),(0,1)),((1,0),(0,1),(1,1)),((1,2),(-2,1),(1,-1))):
  f={}
  for mask in product((0,1),repeat=3):
   p=tuple(sum(h*k[j] for h,k in zip(mask,axes)) for j in (0,1)); f[p]=f.get(p,0)+(-1)**(3-sum(mask))
  for i,j in ((0,0),(1,0),(0,1),(1,1),(2,0),(0,2)):assert sum(c*a**i*b**j for (a,b),c in f.items())==0
  actual=sum(c*wk(*k) for k,c in f.items());base=sum(abs(c)*(1+abs(k[0])+abs(k[1]))**3 for k,c in f.items());assert np.linalg.norm(actual)*N**1.5<=14*base;jet+=1
 if N<=81:
  # exact identity of the discrete Weyl projector twirl numerically, via cyclic translations and all modulations.
  S=np.zeros((N,N),complex)
  for a in range(N):
   v=np.roll(G(0),a); ph=np.exp(2j*pi*np.outer(x,np.arange(N))/N)*v[:,None];S+=ph@ph.conj().T
  assert np.linalg.norm(S/N-np.eye(N),2)<5e-14;twirls+=1
# Exact algebraic leading Moyal cancellations; nonmatching f,g generally fail.
f={(1,0):2,(-1,1):-1,(2,-2):3,(0,0):-4};g={(1,2):3,(-2,1):1}
def conv(a,b,poi=False):
 h={}
 for k,u in a.items():
  for l,v in b.items():
   z=(k[0]+l[0],k[1]+l[1]);h[z]=h.get(z,0)+u*v*((k[0]*l[1]-k[1]*l[0]) if poi else 1)
 return {k:v for k,v in h.items() if v}
assert not conv(f,f,True) and not conv(conv(f,f),f,True) and conv(f,g,True)
# Exact det-one jittered hyperbolic derivative products and common-cone tests, in adapted coordinates.
cone=0;deg=0;mix=0
S=((3,4),(2,3));
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for m in range(1,11):
 for ss in range(9):
  D=((1,0),(0,1));C=D
  for k in range(m):
   j=F((3*k+7*ss)%11-5,10**5);D=mul(mul(((1,j),(0,1)),S),D);C=mul(S,C)
  tr=D[0][0]+D[1][1];det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
  assert det==1 and tr-2>F(16,25)*5**m and C[0][0]+C[1][1]-2<6**m; cone+=1
  assert all(D[a][b]>=1 for a,b in product(range(2),repeat=2));mix+=4
  for n in (3,7,9,13,17):
   cnt={}
   for a,b in product(range(n),repeat=2):
    z=(((C[0][0]-1)*a+C[0][1]*b)%n,(C[1][0]*a+(C[1][1]-1)*b)%n);cnt[z]=cnt.get(z,0)+1
   assert max(cnt.values())==min(cnt.values())<=C[0][0]+C[1][1]-2;deg+=1
# Literal tau is below standard float resolution at these N and is NOT numerically resolved here.
# Test exact bare metaplectic with arbitrary marks and ALL native Weyl coefficients, not merely diagonal traces.
we=ip=smallfour=0
for N in (11,21,31,41):
 ix=np.arange(N);xx=ix[:,None]; yy=ix[None,:];C=np.exp(2j*pi*((-pow(8,-1,N)*(3*xx*xx-2*xx*yy+3*yy*yy))%N)/N)/np.sqrt(N)
 Fourier=np.exp(2j*pi*np.outer(ix,ix)/N)/np.sqrt(N);Q=np.eye(N,dtype=complex)
 for m in range(1,6):
  a,b=rng.integers(0,N,size=2);trans=np.roll(np.eye(N),a,axis=0)*np.exp(2j*pi*b*ix/N)[:,None];Q=C@trans@Q
  cs=np.array([np.fft.fft(Q[(ix+a)%N,ix])/N for a in range(N)]);pr=(abs(cs)**2).ravel()
  assert abs(sum(pr)-1)<1e-12 and max(pr)*N*N<=min(N*N,6**m)+1e-8;we+=N*N
  assert 1/sum(pr**2)>=1/max(pr)-1e-8;ip+=1
  for A in (Q,Fourier@Q,Q@Fourier.conj().T,Fourier@Q@Fourier.conj().T):assert np.max(abs(A))**2*N<=min(N,6**m)+1e-8;smallfour+=1
print(json.dumps(dict(cubic_packet_Taylor_cases=tay,triple_vanishing_symbol_tests=jet,exact_grid_state_twirls=twirls,noncommuting_poisson_negative_control=1,det_one_forward_derivative_and_cones=cone,finite_displacement_sheet_counts=deg,four_channel_transverse_Jacobians=mix,bare_all_weyl_coefficients=we,participation_checks=ip,bare_four_quadrature_blocks=smallfour),sort_keys=True,indent=2))
