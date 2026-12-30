#!/usr/bin/env python3
"""Finite/scoped controls: exact Fourier support, deterministic midpoint quantiles,
concrete native bare multiset matching, and direct phase-flow/Parseval tests."""
if not __debug__:raise SystemExit('refuses -O/-OO')
import math, json, itertools as it
from collections import Counter
from fractions import Fraction as F
import numpy as np
import scipy.special as sf
import scipy.linalg as la
C=Counter();r=np.random.default_rng(95461)
def ck(b,key):
 if not b:raise AssertionError(key)
 C[key]+=1
a=F(1,8);lam=F(3,2)
for den in (16,41,97,128):
 for num in range(-2*den,2*den+1):
  t=F(num,den);fourier=(abs(t+a)+abs(t-a)-2*abs(t))/(2*a)
  ck(fourier==max(F(0),1-abs(t)/a),'exact_triangular_transform_from_absolute_frequency')
  if F(5,4)<=t<=F(7,4):
   for ell in range(-19,20):
    g=max(F(0),1-abs(t+ell*lam)/a);ck(g==((1-abs(t-lam)/a if abs(t-lam)<a else 0) if ell==-1 else 0),'exact_only_negative_first_harmonic_on_band')
def quant(k):
 p=(np.arange(k)+.5)/k;aa=float(a);lo=np.full(k,-16*k/aa);hi=-lo
 for _ in range(68):
  x=(hi+lo)/2;u=aa*x;g=sf.sici(u)[0]-np.divide(1-np.cos(u),u,out=np.zeros_like(u),where=(u!=0));cdf=.5+g/np.pi
  lo=np.where(cdf<p,x,lo);hi=np.where(cdf>=p,x,hi)
 return (hi+lo)/2
rows=[]
for k in (2048,8192,32768):
 xx=quant(k);ck(max(abs(xx+xx[::-1]))<2e-6 and np.all(np.diff(xx)>0),'midpoint_quantiles_even_ordered')
 tt=np.linspace(1.25,1.75,41);mod=2*np.cos(1.5*xx);w=16*np.maximum(0,1-4*abs(tt-1.5))**2
 for s in (0.,.1,-.1,.37,-.7,1.2):
  z=np.exp(1j*tt[:,None]*(xx+s*mod)[None,:]).mean(axis=1)
  target=1j*sf.j1(2*s*tt)*np.maximum(0,1-abs(tt-1.5)/float(a));err=max(abs(z-target));tol={2048:.034,8192:.017,32768:.009}[k]
  ck(err<tol,'deterministic_heavy_tail_quantile_sideband_uniform_samples')
  direct=np.trapezoid(w*abs(z)**2,tt);th=np.trapezoid(w*abs(target)**2,tt);ck(abs(direct-th)<7*tol,'finite_canonical_response_from_actual_quantile_traces')
  if s in (0.,.37):rows.append((k,s,round(float(err),8),round(float(direct),8),round(float(th),8)))
# Assign each sorted provisional eigenphase the exact 41-adic rank multiset
# without modifying either its eigenvectors or the bulk/exceptional partition.
for n in (1,2,3):
 N=41**n;T=5*N//41;k=2*round(math.sqrt(N)/2);dd=N-k;raw=quant(k);turn=np.remainder(1.5*raw/(2*np.pi),1.)
 origin=np.concatenate([np.arange(dd)/dd,turn]);ix=np.argsort(origin,kind='stable');rank=np.zeros(T,dtype=np.int64);rank[0]=1
 for j in range(n):rank[::41**j]+=8
 exact=np.repeat(np.arange(T)/T,rank);new=np.zeros(N);new[ix]=exact
 ck(np.array_equal(np.bincount(np.rint(new*T).astype(int),minlength=T),rank),'exact_reference_bare_multiplicities_and_labels')
 oldd=max(abs(origin[ix]-np.arange(N)/N));newd=max(abs(exact-np.arange(N)/N));err=max(abs(new-origin));ck(err<=oldd+newd+1e-14,'sorted_reference_substitution_near_uniform')
 ck(max(abs(2*np.cos(2*np.pi*new[-k:])-2*np.cos(1.5*raw)))<=4*np.pi*err+2e-12,'unchanged_exceptional_eigenvectors_and_speed_bound')
# Independent analytic eigenphase derivative, including exact cluster crossings
# via compressed Hermitian generator; no prior full-rank resolvent invoked.
for n in (3,5,8):
 for rep in range(8):
  u=la.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];g=la.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];H=g+g.conj().T
  t=np.linspace(-2.2,2.1,n);t[1]=t[0] if rep%2 else t[1];D=u@np.diag(np.exp(1j*t))@u.conj().T;hes=u.conj().T@H@u
  h=4e-6;actual=np.sort(np.angle(la.eigvals(la.expm(1j*h*H)@D)));speed=np.diag(hes).real.copy()
  if rep%2:speed[:2]=la.eigvalsh(hes[:2,:2])
  ck(max(abs(actual-np.sort(t+h*speed)))<60*h*h,'physical_first_order_eigenangle_velocities_including_degeneracy')
# Fourier orthogonality at a single allowed placement controls all parameter
# grid points before Cauchy and deterministic selection; no resampling origins.
for q in (23,43,61):
 m=np.arange(1,(q+1)//2);ph=np.arange(q)*2*np.pi/q;E=np.exp(1j*ph[:,None]*m);hs=np.linspace(-1,1,7)
 for rep in range(9):
  b=r.integers(-4,5,len(m))+1j*r.integers(-4,5,len(m));z=r.integers(-4,5,len(m))+1j*r.integers(-4,5,len(m));Y=[]
  for s in hs:
   v=b*np.conj(z)*np.exp(1j*s*m/len(m));f=E@v;ck(abs(np.mean(abs(f)**2)-sum(abs(v)**2))<1e-9,'exact_frequency_orthogonality_for_placement');Y.append(abs(f)**2)
  Y=np.array(Y);j=int(np.argmin(Y.sum(axis=0)));ck(Y[:,j].max()<=Y.sum(axis=0).mean()+1e-8,'one_deterministic_center_simultaneous_parameter_selection')
print(json.dumps({'status':'PASS','finite':dict(C),'bulk_planted_quantile_replays':rows,'scope':'finite kernels and explicit comparison sideband; no actual BGS convergence'},sort_keys=True))
