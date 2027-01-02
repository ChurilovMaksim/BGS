"""Finite two-shear audits: nonlinear Fourier kernel vs independent product distribution and terminal/initial exact estimates. No giant quantum simulation."""
from collections import Counter
import math,cmath,hashlib,json,random
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.special import sici
from numpy.polynomial.legendre import leggauss
P=Path(__file__).parent;checks=Counter();adverse=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 checks[k]+=1
def bad(k,t):
 if not t:raise AssertionError(k)
 adverse[k]+=1
ck("frozen_new_proof",hashlib.sha256((P/'native_rough_hyperbolic_trace_recovery_near_half_lyapunov_time.md').read_bytes()).hexdigest()=="0950bfbdca8875e9eca5b63a78af2f5ceddc9918ab92bc96e5193ec661b36cc2")
al=.99;ga=.29;gx,gw=leggauss(15);gx=(gx+1)/2;gw=gw/2
def onek(T,w,N,r,sgn,gamma):
 # exact product law integral of a nonlinear density depending on u*y.
 # endpoint singular log(T/k) is eliminated by t^6 at the first panel.
 m=max(1,int(math.ceil(T*4)));T0=T/m
 x=np.r_[T0*gx**6,(T0*(np.arange(1,m)[:,None]+gx[None,:])).ravel()]
 jac=np.r_[T0*gw*6*gx**5,np.broadcast_to(T0*gw,(m-1,len(gw))).ravel()]
 A=(1+gamma*(x/N/r)**al)**.5*(1+gamma*(x/N)**al)**.5
 ph=(1-1/r)*x+gamma*(x/N)**al*x*(1-r**(-1-al))/(1+al)**2
 return sum(jac*A*np.exp(sgn*1j*w*ph)*np.log(T/x))
def flat_sici(A,B,V1,V2,r):
 w=2*math.pi*(1-1/r); y=0j
 for X,ss in [(B,1),(-A,-1)]:
  # combine at the singular lower limits before summation; logs of the finite branch cancel separately in opposite x.
  y+=(ss*1/(1j*w))*(sici(w*X*V2)[1]-sici(w*X*V1)[1]+1j*(sici(w*X*V2)[0]+sici(w*X*V1)[0]))
 return y
r0=random.Random(3107)
for r in [5.82,5.84,33.,987.]:
 c=1-1/r;w=2*math.pi
 for N in [11,41,433,4099,65003,1030001]:
  V=N**.497;A=.60+.13*r0.random();B=.56+.2*r0.random(); V1=V*(.6+.2*r0.random());V2=V*(.58+.21*r0.random())
  def integ(g):
   return sum(onek(x*y,w,N,r,s1*s2,g) for x,s1 in [(A,-1),(B,1)] for y,s2 in [(V1,-1),(V2,1)])
  flat=flat_sici(A,B,V1,V2,r);Ip=integ(ga);I0=integ(0)
  ck("full_box_linear_limit_by_independent_Si_Ci_vs_product_distribution",abs(flat-I0)<1.9e-10)
  ck("nonflat_complete_double_box_obeys_stated_uniform_error",abs(Ip-1/c) < 9*(V*N**-al+(V/N)**al+1/min(V1,V2)))
  ck("rough_nonlinear_minus_exact_flat_rectangle",abs(Ip-I0)<4*(V*N**(-al)+(V/N)**al+1/min(V1,V2)))
  for k in range(1,21):
   y=V2**(k/20)
   for xx in [-A,B]:
    K=abs(xx*y/N)**al;z=y*(1+ga*K*(1-r**(-1-al))/(c*(1+al)**2))
    der=1+ga*K*(1-r**(-1-al))/(c*(1+al));delta=(z/(y*der))-1
    ck("nonlinear_face_log_measure_change_uniform",abs(delta)<(abs(y)/N)**al and der>0 and z>0)
    # sup and Holder in the u-coordinate controlled at the matching time/first base.
    for u0,u1 in [(A,-B),(.63,.61),(-.54,-.54+2**-10),(.020,.0),(-.027,0)]:
     def den(u):return 1+ga*abs(u*y/N)**al
     ck("scaled_terminal_Holder_uses_true_pullback_size",abs(den(u0)-den(u1))<=ga*(y/N)**al*abs(u0-u1)**al+6e-16)
# Finite variable-period terminal density identity, including fast logarithmic modulation that makes the naive sup->Holder shortcut invalid.
for d in range(1,10):
 R=[5+r0.random() for _ in range(d)];rr=math.prod(R);omega=2*math.pi/math.log(rr);off=[0.0]
 for z in R[:-1]:off.append(off[-1]+math.log(z))
 def rho(i,u,s):return 1+.17*abs(u*s)**al*(1+.41*math.cos(omega*(math.log(abs(u))-off[i]))) if u*s else 1.
 for ix in range(d):
  for t in range(0,21):
   iy=(ix+t)%d;RT=math.prod(R[(ix+j)%d] for j in range(t)); N=7*RT**2;v=N/RT
   for b in (-1.35,-.091,.108,1.26):
    y=v*b
    for u in (-.81,-.43,.045,.93):
     for z in [y,y/rr,(y+y/rr)/2]:
      ck("true_local_Holder_scale_verified_on_periodic_variable_phase_and_both_lifts",abs(rho(iy,u,z/N)-rho(ix,u/RT,z*RT/N))<9e-16)
    ck("both_true_initial_and_terminal_variables_remain_bounded",max(abs(y/rr/RT),abs(y/RT))<10*N/RT**2)
# The integral w remainder may not be controlled just from a small sup norm. Concrete false inference exposed with cap epsilon^alpha.
for k in range(4,20):
 eps=2.**-k;dx=eps*math.pi/2
 semin=eps**al/dx**al
 bad("small_sup_alone_does_not_imply_small_alpha_seminorm",semin>.60 and eps**al<.07)
# Exact L1 exponent ledger; square root vs form factor is a genuine distinction near full L.
q=F(492,1000); amax=F(490004,10**6);w=F(557,10**6)
ck("complete_true_square_weighted_budget",q-amax-w>F(1,1000))
ck("upper_and_lower_boundaries_independently_affordable",min(F(99,100)*F(49699,10**5),F(99,100)-F(49701,10**5),F(49699,10**5))>q)
bad("single_near_frequency_Taylor_cannot_reach_half_slip",F(97,400)<amax/2)
bad("no_uniform_squared_error_beyond_half_slip_from_root_count",q-2*amax<0)
print(json.dumps(dict(total=sum(checks.values())+sum(adverse.values()),checks=checks,adverse=adverse,scope='nonflat invariant-area prototype and actual range arithmetic, not giant FM001 spectrum or mixing claim'),indent=2,sort_keys=True))
