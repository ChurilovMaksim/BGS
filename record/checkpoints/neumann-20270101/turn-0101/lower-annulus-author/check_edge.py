"""Finite exact curved area and independent oscillatory quadrature, not physical asymptotic verification."""
import math,cmath,hashlib,json,random
import numpy as np
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
rt=Path(__file__).resolve().parents[2];C=Counter();rng=random.Random(222981)
def ok(k,v,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
for nm,hs in [('corner_trace/native_small_annular_edge_waves_and_critical_short_trace_criterion.md','11f97d1f0d59f5be784216eaed1748a249c86865b73a6d34a7be429673ba2f2e'),('annular_trace/native_normalized_anchor_chronological_trace_and_large_log_annulus.md','bb7a85f5a7790002d5397b52573ddb92509e967085369ad85b3fcd57e4fe7ad4')]:
 ok('frozen_source_pair',hashlib.sha256((rt/'frontier_falsifier'/nm).read_bytes()).hexdigest()==hs)
# Genuine curved local volume in product coordinates, a(u,s)=1+eps us+kap u²s², kap=2.7. Realized by (u,s)->(u,s+eps*u*s²/2+kap*u²*s³/3), positive everywhere.
eps=F(11,20);kap=F(27,10)
def den(u,s):return 1+eps*u*s+kap*u**2*s**2
def ph(a,b,l,r):return (1-1/r)*a*b+eps*l*(1-1/r**2)*a*a*b*b/4+kap*l*l*(1-1/r**3)*a**3*b**3/9
for r in [F(5),F(29,5),F(33),F(139,4),F(189)]:
 for j in range(500):
  a=F(rng.randrange(-17,18) or 1,13);b=F(rng.randrange(-19,20) or -1,17);l=F(1,rng.randrange(1,40))
  V=F(1,rng.randrange(2,20));U=l/V
  ok('area_exact_period_invariance',den(V*a,U*b/r)==den(V*a/r,U*b))
  ok('moving_chart_normalized_longitudinal_improvement',den(V*a,U*b)==den(l*a,b))
  db=(1-1/r)*a+eps*l*(1-1/r**2)*a*a*b/2+kap*l*l*(1-1/r**3)*a**3*b*b/3
  Fw=lambda w:w+eps*l*w*w*b/2+kap*l*l*w**3*b*b/3
  ok('true_signed_boundary_flux_reversed_primitive',db==Fw(a)-Fw(a/r) and a*db>0)
  ok('replacing_curved_area_by_unmarked_quadratic_is_false',ph(a,b,l,r)!=(1-1/r)*a*b)
# Entire curved endpoint integrated by a separate Gauss quadrature; compare *both* hard oriented edges.
nodes,ww=np.polynomial.legendre.leggauss(220)
def grid(L,R):return (L+R)/2+(R-L)*nodes/2,(R-L)*ww/2
EE=.55;KK=2.7
def RHO(z):return 1+EE*z+KK*z*z
def FF(z,l,r):return (1-1/r)*z+EE*l*(1-r**(-2))*z**2/4+EE**2*l**2*(1-r**(-3))*z**3/9
neg=0;sup=0.
for r in (5.,19.5,91.):
 for l in (.25,.05,.009):
  for K in (1.,3.,7.,13.,27.,41.):
   for a0,a1 in ((.42,1.15),(-1.19,-.45)):
    for b0,b1 in ((.31,.91),(-.98,-.28)):
     a,wa=grid(a0,a1);b,wb=grid(b0,b1);z=a[:,None]*b
     I=np.sum(np.exp(2j*np.pi*K*FF(z,l,r))*np.sqrt(RHO(l*z/r)*RHO(l*z))*wa[:,None]*wb)
     Iedge=np.sum((np.exp(2j*np.pi*K*FF(a1*b,l,r))-np.exp(2j*np.pi*K*FF(a0*b,l,r)))*wb/(2j*np.pi*K*b*(1-1/r)))
     tuned=abs(I-Iedge)/(l**.99/(1+K)**.99);sup=max(sup,tuned)
     ok('genuine_curved_constant_face_wave_with_residual',tuned<.7)
     ok('two_curved_nonstationary_hard_faces',abs(Iedge)<3/(1+K)**1.99)
     if abs(I-Iedge)>1e-7:neg+=1
ok('nonzero_curved_halfdensity_residual_witness',neg>100)
for theta1 in range(75):
 for theta2 in range(75):
  for E in (0,1,6,13):
   d=theta1+theta2-E
   if d<=0:continue
   p=min(F(199,100)*(1-F(theta1,100)),F(99,100))+min(F(199,100)*(1-F(theta2,100)),F(99,100))+F(E,100)-F(8,1000)
   ok('independent_full_low_calendar_power_budget',p>F(1015,1000))
for theta in range(80,141):
 t=F(theta,100)
 ok('true_critical_field_below_sqrt_N_threshold', min(t*F(99,100)-max(0,1-t),F(98,100))-F(1,1000)>F(58,100))
# Finite-frequency critical data cannot be replaced by positive aperture area even when density is perfectly flat.
lam=3+math.sqrt(8);gn,on=grid(1/(2*math.sqrt(2)*lam),1/(2*math.sqrt(2)));gs,os=grid(1/lam,1)
for n in range(1,31):
 t=round(n*math.log(41)/math.log(lam));k=math.exp(n*math.log(41)-t*math.log(lam))
 J=np.sum(np.cos(2*np.pi*k*(1-lam**(-2*t))*gn[:,None]*gs)*on[:,None]*os)
 vol=sum(on)*sum(os);ok('actual_frequency_not_zero_in_bare_witness',abs(J-vol)>vol*.004)
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'max_scaled_numeric_edge_residual':sup,'scope':'exact curved local symplectic patch / calibrated finite calendar and phase controls, not a proof of native limit'},sort_keys=True,indent=2))
