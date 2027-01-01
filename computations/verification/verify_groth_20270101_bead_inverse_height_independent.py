#!/usr/bin/env python3
"""Finite exact/analytic-calibrated controls for bead inverse-height dissipation.
The periodic clock with deterministic mean-one marks is a genuine stationary
fixed-level bead law (uniform translation). Finite conditional mark arrays
check algebra/moment identity only, not infinite uniqueness or variance theorem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,json,itertools
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(20270101);checks={};maxerrs={}
def ck(v,name):
 if not v:raise AssertionError(name)
 checks[name]=checks.get(name,0)+1

def err(a,b,name,tol):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));maxerrs[name]=max(maxerrs.get(name,0),e);ck(e<=tol,name)

def F(z):
 q=np.exp(2j*np.pi*z);return 1j*np.pi*(q+1)/(q-1)
def Fp(z):
 q=np.exp(2j*np.pi*z);return 4*np.pi**2*q/(q-1)**2
x=np.arange(4096)/4096;nodes,weights=leggauss(64)
def H(z,h):return -1j*np.log(z-h)
def integr(a,b,fun):
 ys=(a+b)/2+(b-a)*nodes/2
 return (b-a)/2*sum(w*fun(y) for w,y in zip(weights,ys))
for h in [-9.,-1.,0.,.75,8.]:
 root=math.atan2(math.pi,h)/math.pi
 for R,T in [(0.035,.13),(.10,.3),(.22,.6),(.6,1.4)]:
  B=(R+T)/2
  def v(y):return -F(x+1j*y).imag
  def D(y):return (-F(x-root+1j*y).imag)-v(y)
  def ell(y):return np.log(np.abs(F(x+1j*y)-h))
  z=x+1j*R;delta=F(z-root)-F(z);der=Fp(z)/(F(z)-h)
  err(delta,der,'exact_clock_field_transport',2e-10)
  err(D(R),-der.imag,'increment_sign',2e-10)
  ck(np.max(np.abs(D(R)))<=1/R+1e-10,'bounded_increment')
  err(2*np.mean(v(R)*D(R))+np.mean(D(R)**2),0,'stationary_difference_of_squares',2e-10)
  a1=np.mean(v(R)*(ell(R)-ell(T)));a2=np.mean(v(T)*(ell(R)-ell(T)))
  e1=integr(R,B,lambda y:np.mean(D(y)**2));e2=integr(B,T,lambda y:np.mean(D(y)**2))
  err(a1,e1,'first_inverse_height_identity',2e-10)
  err(a2,e2,'second_inverse_height_identity',2e-10)
  A=F(x+1j*R)-F(x+1j*T);Bh=H(F(x+1j*R),h)-H(F(x+1j*T),h)
  err(np.mean(A*Bh),0,'analytic_covariance_vanishes',2e-10)
  err(np.mean(np.conj(A)*Bh).real,2*(e1-e2),'conjugate_energy_identity',2e-10)
  ck(np.min(np.real(np.conj(F(z)+1j*np.pi)*(H(F(z),h)-H(-1j*np.pi,h))))>=-1e-11,'positive_log_monotonicity')
# Exact conditional mean/variance and negative log barycenter controls for independent two-point positive marks.
for tr in range(45):
 R=10**float(rng.uniform(-1,2));p=np.sort(rng.uniform(-7*R,7*R,6));coeff=1/(1j*R-p);v=-coeff.imag.sum()
 a=[.2,1e-7,.5][tr%3];marks=np.asarray(list(itertools.product([a,2-a],repeat=len(p))));xi=(marks-1)@coeff
 evar=(1-a)**2;err(np.mean(xi),0,'conditional_centered_mark_noise',2e-12);err(np.mean(abs(xi)**2),evar*v/R,'conditional_mark_variance',2e-10)
 s=marks@(-coeff.imag)/v
 ck(np.all(s>0),'strict_positive_weighted_imaginary')
 ck(np.mean(np.maximum(-np.log(s),0)**2)<=.5*max(-math.log(a),0)**2+1e-10,'negative_log_barycenter_jensen')
 ck(np.mean(abs(xi)**4)<=20*(v/R)**2,'conditional_fourth_moment_upper')
# Rational shifted-height kernel denominator inequality exactly; adverse uncompensated sign already checked numerically.
for A in [Q(2),Q(5,2),Q(4),Q(9),Q(50)]:
 for R in [Q(1,7),Q(1),Q(13,3)]:
  for sfrac in [Q(-1,2),Q(-1,3),Q(0),Q(1,4),Q(1,2)]:
   s=sfrac*A*R
   for u in [Q(-32),Q(-7,3),-s,Q(0),Q(9,5),Q(32)]:
    kr=R/(R*R+(u+s)**2);ka=A*R/(A*A*R*R+u*u)
    ck(ka>=kr/(2*A),'exact_broad_kernel_lower_bound')
print(json.dumps({'status':'PASS','scope':'genuine stationary periodic clock at fixed level with deterministic marks; finite iid-mark conditional moment and rational kernel controls; no infinite rigidity formalization','checks':checks,'total':sum(checks.values()),'maximum_absolute_errors':maxerrs},sort_keys=True,indent=2))
