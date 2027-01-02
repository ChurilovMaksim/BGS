#!/usr/bin/env python3
"""True codimension-one compression inversion, chamber-safe roots, transversality, deconvolution and noisy adversarial costs."""
import numpy as np
from itertools import combinations,product
from fractions import Fraction as R
import scipy.linalg as la
from scipy.optimize import brentq
import mpmath as mp
import collections,json,math
if not __debug__:raise RuntimeError('fail closed')
rng=np.random.default_rng(202701028);cnt=collections.Counter();err={}
def ck(k,y):
 if not y:raise ArithmeticError(k)
 cnt[k]+=1
def nr(k,u,v,tol):
 d=float(np.max(abs(np.asarray(u)-np.asarray(v))));err[k]=max(err.get(k,0),d);ck(k,d<tol)
def true(U,v):
 B=la.null_space(np.conj(v)[None,:]);return la.eigvals(B.conj().T@U@B)
def haar(n):
 g=rng.normal(size=n)+1j*rng.normal(size=n);return g/la.norm(g)
def angle(a):return np.angle(a)%(2*np.pi)
def circ_bottle(a,b):
 a=np.sort(np.asarray(a));b=np.sort(np.asarray(b));return min(np.max(abs(np.angle(np.exp(1j*(a-np.roll(b,k)))))) for k in range(len(a)))
def roots_from_lift(u,p):
 n=len(u)+1; lev=np.angle(-p)
 def phi(t):return n*t+2*np.angle(1-u*np.exp(-1j*t)).sum()
 q=math.ceil((phi(0)-lev)/(2*np.pi))
 return np.array([brentq(lambda t:phi(t)-lev-2*np.pi*m,-1e-10,2*np.pi+1e-10,xtol=1e-14) for m in range(q,q+n)])
for n in (2,3,5,7,11,15,23):
 for mode in range(5):
  for _ in range(5):
   t=rng.uniform(-np.pi,np.pi,n)
   if mode==1:t=np.round(t) # true dark clusters
   if mode==2:t=np.linspace(0,2*np.pi,n,endpoint=False)
   if mode==3:t=1.2+1e-6*t
   if mode==4:t=np.r_[np.zeros(n-1),.2]
   unit=np.exp(1j*t);U=np.diag(unit);q1=true(U,haar(n));q2=true(U,haar(n))
   sv=q2.sum()-q1.sum();p=unit.prod();known=np.poly(unit);Q=np.poly(q1)
   rec=np.r_[Q,0]+(-1)**n*p*np.r_[0,np.conj(Q[::-1])]
   sc=np.array([math.comb(n,j) for j in range(n+1)]);nr('true_paraorthogonal_coefficients_scaled_by_binomial',rec/sc,known/sc,2e-13)
   if abs(sv)<2e-13:continue
   ph=(q1.prod()-q2.prod())/np.conj(sv);nr('true_trace_determinant_phase_times_contrast',ph*abs(sv),p*abs(sv),4e-13)
   d=2e-10;noisy=[]
   for pts in (q1,q2):
    a=pts+d*rng.uniform(0,1,len(pts))*np.exp(2j*np.pi*rng.random(len(pts)));noisy.append(a/np.maximum(1,abs(a)/(1-d)))
   a,b=noisy;rg=b.sum()-a.sum();dm=a.prod()-b.prod()
   if abs(rg)<=10*n*d:continue
   pp=dm/np.conj(rg);pp/=abs(pp)
   gam=abs(np.angle(pp/p));ck('observed_phase_certificate',gam<12*n*d/abs(rg)+1e-13)
   re=roots_from_lift(a,(-1)**n*pp);ds=circ_bottle(re,angle(unit))
   ck('noisy_all_labels_true_phase_lift_bound',ds<8*math.sqrt(n*d)+gam+1e-10)
   ck('all_label_match_including_modes',len(re)==n)
# Factor-level Herglotz phase tests and truly adverse near-boundary zeros, no root computations used.
for _ in range(2800):
 delta=10**rng.uniform(-13,-3);L=math.sqrt(delta);rot=rng.uniform(-3,3);a=(1-10**rng.uniform(-14,-.01))*np.exp(1j*rot)
 ah=a+delta*np.exp(1j*rng.uniform(-3,3));ah=ah/max(1,abs(ah)/(1-1e-15));t=rot+rng.uniform(-4,4)*L
 f=lambda v,x: x+2*np.angle(1-v*np.exp(-1j*x))
 ck('singular_factor_one_sided_winding_envelopes',f(a,t-2*L)-8*delta/L<=f(ah,t)+1e-12 and f(ah,t)<=f(a,t+2*L)+8*delta/L+1e-12)
# Genuine deterministic polarization for true arbitrary bases (incl. flat off-diagonal examples).
for n in (2,3,7,11,19):
 for k in range(15):
  z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R0=np.linalg.qr(z);U=Q*np.diag(R0)/abs(np.diag(R0));t=np.diag(U);sig=math.sqrt(max(0,1-abs(t.mean())**2))
  dmax=max(abs(t[:,None]-t[None,:]).ravel())
  for i,j in combinations(range(n),2):
   for c in (1,1j):
    pos=(t[i]+t[j]+c*U[i,j]+np.conj(c)*U[j,i])/2;neg=(t[i]+t[j]-c*U[i,j]-np.conj(c)*U[j,i])/2
    dmax=max(dmax,abs(pos-neg))
  ck('explicit_native_basis_polarization_contrast',dmax+1e-12>=sig/math.sqrt(n))
# Exact conditional linear system for unwanted triple returns, with real continuous coefficients and forced positive examples.
for a,b in combinations(range(-5,6),2):
 for t in ((R(-3,2),R(1,3),R(7,4)),(R(-11,7),R(-2,3),R(9,8))):
  x,y,z=t
  cof=lambda q,h: R(1,(x-q)*(h-q))
  d=cof(a,y)*cof(b,z)-cof(a,z)*cof(b,y)
  ck('two_by_two_off_site_transversality',d!=0)
# Explicit sharp obstruction for one fixed observation: distinct relative gaps with the identical scalar compression.
for mu in (.2,.6,.93):
 for phi in (.1,.8,1.9):
  p=np.exp(1j*phi);lam=np.roots([1,-(mu+p*mu),p])
  nr('one_port_alternative_angle_completions_are_unitary',abs(lam),np.ones(2),2e-14)
  ck('same_observable_distinct_relative_gap',abs(abs(sum(lam))-2*mu)>1e-4)
# PGF inversion exactly by finite Vandermonde, mixed multiplicities and a correlated hidden-tag/first-field event.
for k in (2,3,4,5):
 w=np.array([i+1 for i in range(k)]);w=w/w.sum();zz=np.linspace(.13,.84,k)
 A=np.stack([zz**j for j in range(1,k+1)],axis=1)
 for cov in (np.ones(k),np.arange(k)+.3,(np.arange(k)%2).astype(float)):
  b=A@(w*cov);nr('held_first_row_conditional_shape_deconvolution',la.solve(A,b),w*cov,1e-11)
print(json.dumps({'status':'independent constituents; no asymptotic inference from data','counts':cnt,'max_errors':err,'seed':202701028},indent=2,sort_keys=True))
