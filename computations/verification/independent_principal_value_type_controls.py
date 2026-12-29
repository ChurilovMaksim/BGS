#!/usr/bin/env python3
"""Independent periodic multipole CDF, balanced shells, all complex directions and mixture witnesses."""
if not __debug__:raise SystemExit('refuses -O/-OO')
import math,json,itertools as it
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import scipy.optimize as so
import mpmath as mp
C=Counter();pi=math.pi
def ck(b,key):
 if not b:raise AssertionError(key)
 C[key]+=1
# Multipole periodic H(s), strictly increasing from -infinity to +infinity
# on each pole gap; solve separately and sum occupied gap lengths. This tests
# correlated cotangent summands (not a sum of independent Cauchy variables).
for P,atoms,mults in [(3,[.19,.84,2.1],[1,1,1]),(4,[.213,.73,1.31,2.49],[3,1,4,2]),(7,[.53,1.73,2.51,4.24,6.51],[2,5,1,4,2])]:
 rho=sum(mults)/P
 def H(s):return pi/P*sum(k/math.tan(pi*(a-s)/P) for a,k in zip(atoms,mults))
 for y in (-40,-11,-3,-.25,0,.7,3,13,31):
  L=0
  for l,r in zip(atoms,atoms[1:]+[atoms[0]+P]):
   t=so.brentq(lambda s:H(s)-y,l+1e-10,r-1e-10,xtol=1e-14);L+=t-l;ck(abs(H(t)-y)<1e-8,'multipole_each_monotone_inverse_branch')
  cdf=.5+math.atan(y/(pi*rho))/pi;ck(abs(L/P-cdf)<2e-13,'periodic_correlated_cotangent_exact_cauchy_cdf')
 for shift in (.113,.613):
  for n in (71,250,911):
   T=P*n+.133
   xs=np.concatenate([np.repeat(a-shift+np.arange(-5*n,5*n+1)*P,k) for a,k in zip(atoms,mults)])
   hard=(1/xs[abs(xs)<=T]).sum();ck(abs(hard-H(shift))<15*rho/T,'direct_hard_pv_multipole_to_cotangent')
   for a,b in ((.42,2.6),(1.6,.6),(1.29,1.29)):
    asym=(1/xs[(xs>=-a*T)&(xs<=b*T)]).sum();ck(abs(asym-hard-rho*math.log(b/a))<(38*rho/T),'asymmetric_gauge_both_orientations')
   for y in (T/4,.7*T,1.3*T):
    g=lambda t:(np.where(abs(t)<=1,1.,0.)-1/(1+t*t))/t
    ar=(y*y/(xs*(xs*xs+y*y))).sum();hardY=(1/xs[abs(xs)<=y]).sum();ck(abs((hardY-ar)-g(xs/y).sum()/y)<3e-12,'independent_nonsymmetric_abel_hard_identity')
# Complex magnetic gauge: exact periodic minimal product and analytic type.
# Direct independent maximization over full circle, including near-axis sectors.
mp.mp.dps=55
for P,atoms,mults in [(3,[.23,1.41],[1,1]),(9,[.43,5.27],[1,1]),(22,[1.11,4.23,7.44],[2,1,3])]:
 rho=sum(mults)/P; den=sum(k*math.log(abs(math.sin(pi*x/P))) for x,k in zip(atoms,mults));
 def logsin(ang,im):
  v=abs(im)
  if v>18:return v-math.log(2)+.5*math.log1p(math.exp(-4*v)-2*math.exp(-2*v)*math.cos(2*ang))
  z=math.sin(ang)**2+math.sinh(v)**2
  return .5*math.log(z) if z else -1e300
 for u,v in [(0,0),(.9,-.35),(-1.7,-.9),(5,.01),(17,0),(-.1,4.4)]:
  predicted=math.hypot(u,pi*rho+abs(v))
  for R in (73,222,751):
   def ray(th):
    x,y=R*math.cos(th),R*math.sin(th)
    return (u*x-v*y+sum(k*logsin(pi*(a-x)/P,-pi*y/P) for a,k in zip(atoms,mults))-den)/R
   ntheta=1101;vals=[ray(2*pi*j/ntheta) for j in range(ntheta)];i=int(np.argmax(vals));th=2*pi*i/ntheta;res=so.minimize_scalar(lambda t:-ray(t),bounds=(th-2*pi/ntheta,th+2*pi/ntheta),method='bounded');best=-res.fun
   ck(abs(best-predicted)<15/R,'full_maximum_modulus_type_complex_gauge')
   for ss in (-1,1):
    for t in (0.,1e-7,.002,.07):
     angle=ss*t;ck(ray(angle)<=predicted+15/R,'near_real_axis_type_not_pointwise_lower')
# The strict event probability by direct normal-ratio Gaussian angular measure,
# independent of cotangent sampling or arctan rearrangements in the author script.
for rho in (0,.05,.22,.33,.51,.73,.975,1):
 a=1-rho;b=math.sqrt(max(0,1-rho*rho));angles=(np.arange(18001)+.217)*2*pi/18001
 # D=pi(1-rho)*Y/X for isotropic (X,Y), same unit-circle angle law.
 frac=np.mean(a*abs(np.sin(angles))>b*abs(np.cos(angles)))
 ck(abs(frac-math.acos(rho)/pi)<2/len(angles),'gaussian_ratio_strict_type_event')
# In a nonergodic random-multiplicity stationary lattice, conditional Cauchy
# characteristic functions mix; replacing component intensity by its mean is false.
for tau in (.015,.03,.19,.4):
 avg=.5*np.exp(-pi*tau)+.5*np.exp(-5*pi*tau);ck(avg>np.exp(-3*pi*tau),'nonergodic_mixture_cannot_replace_components')
print(json.dumps({'status':'PASS','finite':dict(C),'scope':'finite independent controls, not existence of an actual native weak law'},sort_keys=True))
