#!/usr/bin/env python3
"""Finite cutoff and first-order trace algebra checks (synthetic/calibrated, not native asymptotic)."""
from fractions import Fraction as F
import math,json,itertools
import numpy as np
from scipy.linalg import expm,logm

def need(c,m):
 if not c:raise AssertionError(m)
def tr(a):return np.trace(a)/len(a)
def unit(n,rng,t):
 Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Z=Z+Z.conj().T;Z/=np.linalg.norm(Z,2);return expm(1j*t*Z)
def cantor(n):
 a=[(F(0),F(1))]
 for _ in range(n):a=[v for lo,hi in a for v in ((lo,lo+(hi-lo)/3),(hi-(hi-lo)/3,hi))]
 return a

def cutoffs():
 ct=0;worst=F(0);count=0
 for n in range(1,11):
  E=cantor(n);length=sum(b-a for a,b in E);need(length==F(2,3)**n,'wrong typical length')
  # Piecewise exact g=indicator_E - length, integral zero. Primitive has small sup
  # and derivative matches 1 on every typical support point up to length. The
  # proof smooths enlarged intervals, finite check verifies scalar integral identity only.
  points=sorted(set([F(0),F(1)]+[p for a,b in E for p in (a,b)]));prev=F(0);sup=F(0)
  for p,q in zip(points,points[1:]):
   mid=(p+q)/2;inside=any(a<=mid<=b for a,b in E);g=F(int(inside))-length
   prev+=g*(q-p);sup=max(sup,abs(prev));count+=1
  need(prev==0 and sup<=length,'primitive chart test integral or small sup');worst=max(worst,sup/length)
  ct+=1
 return dict(cantor_cutoff_levels=ct,exact_piecewise_integrals=count,max_primitive_over_typical_length=float(worst))

def traces():
 rng=np.random.default_rng(42);count=0;maxrel=0.;maxtrace=0.
 # Commuting axis toy with exact cyclic rearrangement, conjugating by a small
 # generic unitary builds noncentral K_i. First-order trace residual O(L²k²).
 for n in (3,5,9):
  F1=np.diag(np.exp(2j*np.pi*np.arange(n)/n));F2=np.diag(np.exp(2j*np.pi*(np.arange(n)**2%n)/n))
  for tau in (.0001,.001,.01):
   U=unit(n,rng,tau);Ks=[]
   for Fi in (F1,F2):
    C=U@Fi@U.conj().T@Fi.conj().T;Ks.append(-1j*logm(C))
   k=max(np.linalg.norm(x,2) for x in Ks)
   for a,b in itertools.product(range(-3,4),repeat=2):
    if a==b==0:continue
    P=np.linalg.matrix_power(F1,a)@np.linalg.matrix_power(F2,b)
    exact=abs(tr(U@P@U.conj().T)-tr(P));maxtrace=max(maxtrace,exact)
    resid=abs(a*tr(Ks[0]@P)+b*tr(Ks[1]@P));L=abs(a)+abs(b)
    ref=L*L*k*k
    need(resid<=3*ref+1e-12,'first order cyclic trace defect');maxrel=max(maxrel,resid/ref if ref else 0);count+=1
 return dict(calibrated_divergence_word_checks=count,max_cyclic_trace_error=maxtrace,max_residual_over_L2k2=maxrel)
if __name__=='__main__':print(json.dumps({**cutoffs(),**traces(),'status':'PASS'},sort_keys=True))
