#!/usr/bin/env python3
"""Finite constituent checks of exact 18f response-cone extension only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import json, math
import numpy as np
from scipy.special import jv
from scipy.integrate import quad
from scipy.optimize import brentq
rng=np.random.default_rng(20270101); counts={}; residual={}
def ck(k,b,e=0.):
    assert b,(k,e)
    counts[k]=counts.get(k,0)+1;residual[k]=max(residual.get(k,0.),float(e))
def triangle(t,a):return np.maximum(0.,1-np.abs(t)/a)
# Isolated harmonic j=-1, exact rational all fixed support bounds.
for l in range(126,175,3):
 for t in range(125,176):
  for j in range(-10,11):
   if j==-1:continue
   ck('isolated_sideband',abs(F(t,100)+j*F(l,100))>F(1,8))
# Direct finite Bessel expansion of triangular Fourier modulation; all phases sign.
for l in (1.26,1.4,1.5,1.62,1.74):
 for a in (.004,.03,.09):
  for t in (l-a,l-a/3,l,l+a/3,l+a,1.25,1.75):
   if not 1.25<=t<=1.75:continue
   for s in (-3,-.6,0,.4,2.1):
    v=sum((1j)**j*jv(j,2*s*t)*triangle(t+j*l,a) for j in range(-25,26));goal=1j*jv(1,2*s*t)*triangle(t-l,a)
    er=abs(v-goal);ck('exact_sideband_chi',er<1e-13,er)
# Same exceptional provisional eigenangles λ x/q give q-independent exact phase speeds.
x=np.linspace(-30,30,517)
for q in (1,2,3,7,31,101):
 for l in (1.26,1.5,1.74):
  u=np.exp(1j*l*x/q); r=(u**q+np.conj(u)**q).real; e=float(np.max(abs(r-2*np.cos(l*x))))
  ck('fixed_q_exact_velocity',e<1e-11,e)
# Positive mixture masses, weak atom approximation including endpoints, and local uniform response.
w=lambda t: 16*max(0.,1-4*abs(t-1.5))**2
canonical=quad(w,1.25,1.75,points=[1.5])[0];ck("canonical_weight_integral",abs(canonical-8/3)<1e-13,abs(canonical-8/3))
atoms=((1.25,2.),(1.43,.5),(1.6,1.2),(1.75,.9));ss=np.linspace(-3,3,61)
truth=np.array([sum(m*jv(1,2*s*l)**2 for l,m in atoms) for s in ss]);last=None
for eps in (.03,.01,.003,.001):
 vals=np.zeros_like(ss)
 for l,m in atoms:
  c=min(1.75-2*eps,max(1.25+2*eps,l));a=eps
  f=lambda t:w(t)*max(0.,1-abs(t-c)/a)**2
  den=quad(f,c-a,c+a,points=[c],epsabs=1e-13)[0];ck('positive_mass_normalizer',den>0)
  mass=quad(lambda t:m/den*f(t),c-a,c+a,points=[c],epsabs=1e-11)[0];ck('normalized_mass',abs(mass-m)<1e-9,abs(mass-m))
  for k,s in enumerate(ss): vals[k]+=quad(lambda t:m/den*f(t)*jv(1,2*s*t)**2,c-a,c+a,points=[c],epsabs=1e-11)[0]
 er=float(np.max(abs(vals-truth)));ck('uniform_measure_approximation',last is None or er<last,er);last=er
 ck('zero_pulse',vals[len(ss)//2]==0.)
ck('final_uniform_response',last<.02,last)
# Exact placement orthogonality using discrete grid length > all clocks, no random inferential shortcut.
for N in (21,41,81):
 m=np.arange(N+1,2*N+1);j=np.arange(4*N+1); k=int(np.sqrt(N))*2
 z=(rng.normal(size=m.size)+1j*rng.normal(size=m.size))*k/2
 b=(rng.normal(size=m.size)+1j*rng.normal(size=m.size))*np.sqrt(N)/2
 wts=rng.random(m.size);c=wts*b*np.conj(z)/N**2
 vals=np.exp(2j*np.pi*j[:,None]*m[None,:]/len(j))@c
 er=abs(np.mean(abs(vals)**2)-np.sum(abs(c)**2));ck('exact_placement_parseval',er<1e-12,er)
print(json.dumps({'scope':'finite harmonic, measure approximation and placement algebra only; no proof of native BGS or full asymptotic comparison','checks':counts,'total':sum(counts.values()),'maximum_residual':residual},indent=2,sort_keys=True))
