#!/usr/bin/env python3
"""Independent exact/finite boundary tomography checks and clock/Sine flux controls. No simulation of a native limit."""
import numpy as np
from scipy.special import gammainc
from scipy.stats import gamma
from scipy.integrate import quad
from scipy.optimize import brentq
import math,collections,json
from fractions import Fraction as R
from itertools import product
if not __debug__:raise RuntimeError('fail closed')
cnt=collections.Counter();err={}
def ck(k,y):
 if not y:raise AssertionError(k)
 cnt[k]+=1
def nr(k,u,v,tol):
 d=float(abs(u-v));err[k]=max(err.get(k,0),d);ck(k,d<tol)
def sitezero(g,G,t,c,h=3.0):
 # Exterior point at t+h, true exact two-atom Herglotz equation, stable small-root formula.
 # Relative root solves w^2-(h+q(g+G))w+q*g*h=0; q=2i/(1-ic).
 q=2j/(1-1j*c);s=h+q*(g+G);d=np.sqrt(s*s-4*q*g*h)
 plus=(s+d) if abs(s+d)>=abs(s-d) else (s-d)
 return t+2*q*g*h/plus
# Pairing an exact Dirichlet/Gamma face recovered by interior zeros only, no phases read.
z,w=np.polynomial.laguerre.laggauss(14)
for m,c,h in product((1,2,3,7),(-1.9,0,.7,2.4),(1.4,3.8)):
 t=.28;d=1e-8;M=(1+(c-2*z/h)**2)**m;den=np.dot(M,w);want=den/(2**m*math.factorial(m))
 probs=[]; negS=[];bound=[]
 for G0 in z:
  K=c-2*G0/h
  g0=d*(1+K*K)/2
  zz=lambda g:sitezero(g,G0,t,c,h)
  up=brentq(lambda g:zz(g).imag-d,0,g0*1.1,xtol=1e-22,rtol=1e-14)
  zz0=zz(up); slope=(zz0.real-t)/zz0.imag; negS.append(slope)
  probs.append(gammainc(m,up)/d**m)
  ck('true_zero_face_within_isolated_site',abs(zz0.real-t)<.1 and abs(zz0.imag-d)<1e-17)
 val=np.dot(probs,w);nr('exact_boundary_probability_exponent_and_prefactor',val/want,1,1e-4)
 sig=np.array(negS);p=np.array(probs)*w;Kout=-np.dot(p*(1+sig**2)**(-m),sig)/sum(p*(1+sig**2)**(-m))
 nr('recover_signed_exterior_tag_from_tangent_bias',Kout,c-2/h,2e-6)
 # Recover multiplicity exponent by a paired half-depth statistic, known exact one-site Gamma CDF.
 q=(1+c*c)/2;expo=math.log(gammainc(m,d*q)/gammainc(m,d*q/2))/math.log(2)
 nr('integer_multiplicity_from_log_ratio',expo,m,4e-7)
# Gamma mgf for a cluster-free true gap, and independent norm bound for the real part from true rational fields.
g=np.random.default_rng(20270102)
for n in (3,7,13,39):
 for _ in range(50):
  tt=np.r_[g.uniform(-15,-1,n),g.uniform(1,15,n)];E=g.exponential(size=2*n);A=2*np.sum(E/(np.abs(tt)-.5)**2)
  u=g.uniform(-.5,.5);d=10**g.uniform(-5,-1)
  H=2j*np.sum(E/(u+1j*d-tt))+1j*g.normal()
  ck('empty_gap_positive_exterior_Bernstein_bound',H.real<=d*A+1e-13)
  coeff=2/(np.abs(tt)-.5)**2;h=.25/max(coeff)
  ck('summable_Gamma_mgf_upper',sum(-np.log1p(-h*coeff))<=2*h*sum(coeff))
# Exact classical circle expected flux: explicit Fourier/inverse-sine moment identities.
for n in range(2,89):
 inv=sum(R(4*(n-j)*j,1) for j in range(1,n))  # angular integration already sums both signs / csc^2
 force=R((n-1)*(n-2),3*n*n)+inv/n**3
 ck('exact_finite_CUE_flux_mean',force==R(n-1,n))
for n in (5,11,23,55):
 for _ in range(30):
  th=np.sort(g.uniform(.001,2*np.pi-.001,n));gaps=np.diff(np.r_[th,th[0]+2*np.pi]);res=[]
  for j in range(1,n):
   d=(np.roll(th,-j)-th)%(2*np.pi); res.append(np.sum(1/np.sin(d/2)**2)-n/np.sin(np.pi*j/n)**2)
  ck('separate_each_cyclic_lag_Jensen_slack',min(res)>-1e-6)
  x=gaps*n;m=2*np.pi;H=4/x**2-4/m**2+8*(x-m)/m**3
  ck('convex_tangent_gap_and_large_gap_cost',min(H)>-1e-10 and max(x)<10 or min(H)>-1e-10 and all(H[x>30]/x[x>30]>.005))
# Independent analytic integral via triangular law, direct finite cut with an explicit positive tail upper.
I=quad(lambda x: (1-(np.sinc(x/(2*np.pi)))**2)/x**2,0,500,epsabs=1e-11,limit=220)[0]*2
ck('Sine_pair_integral_sandwich',I<np.pi/3<I+2/500+1e-8)
print(json.dumps({'status':'independent constituents; finite tests do not prove infinite reconstruction','counts':cnt,'max_errors':err,'seed':20270102},indent=2,sort_keys=True))
