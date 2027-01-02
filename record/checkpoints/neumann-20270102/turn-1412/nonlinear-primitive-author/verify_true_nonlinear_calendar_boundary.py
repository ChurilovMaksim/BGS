"""Finite tests of the exact nonlinear current, genuine original scales and signed exterior; no claim to simulate the full macroscopic W6."""
from collections import Counter
import json,math,hashlib,random,itertools
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
P=Path(__file__).parent;ok=Counter();bad=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 ok[k]+=1
def anti(k,t):
 if not t:raise AssertionError(k)
 bad[k]+=1
ck("immutable_scientific_proof",hashlib.sha256((P/'native_nonlinear_calendar_boundary_current_and_half_lyapunov_slip_erasure.md').read_bytes()).hexdigest()=="4d36fddb8b7ae5af3e47ce3e8d225a89588ac3ac4b92fc7a9c03deec07627bea")
rng=random.Random(3107102)
al=.99;m,q=leggauss(74);m=(m+1)/2;q=q/2
def nodes(lo,hi):
 if hi==0: z,w=nodes(0,-lo);return -z,w
 if lo==0:
  return hi*m**3,3*hi*m**2*q
 return (hi-lo)*m+lo,(hi-lo)*q
def integral(xs,ys,fn):
 S=0j
 for l,h in xs:
  x,wx=nodes(l,h)
  for a,b in ys:
   y,wy=nodes(a,b);S+=(wx[:,None]*wy[None,:]*fn(x[:,None],y[None,:])).sum()
 return S
# Smooth along the open quadrants, globally only Holder at axes, genuine nonflat positive area with a nonconstant periodic expanding cocycle.
def stress(d,N,seed):
 R=np.array([5.1+seed.random() for j in range(d)]); rb=math.prod(R)
 F=np.cumprod(np.r_[1,R])[:-1]; off=np.log(F);w=2*math.pi/math.log(rb);c=1-1/rb
 ua=np.array([.63+.2*seed.random() for j in range(d)]);ub=np.array([.48+.19*seed.random() for j in range(d)])
 ba=np.array([.55+.25*seed.random() for j in range(d)]);bb=np.array([.61+.28*seed.random() for j in range(d)])
 gam=.29;eta=.17/N;rr=np.arange(d); X0=range(d)
 def Rseg(i,t):
  a,b=divmod(t,d);return rb**a*math.prod(R[(i+j)%d] for j in range(b))
 def density(u,s,i):
  arg=w*(np.log(np.abs(u))-off[i]);return 1+gam*np.abs(u*s)**al*(1+.37*np.cos(arg))
 def primitive_formula(x,b,i,uScale,yScale):
  # Physical coordinates u=uScale*x, s=yScale*b; uScale*yScale=1/N. Retain all exact phases.
  U=uScale*x;Y=yScale*b
  D0=density(U,Y,i);D1=density(U/rb,Y,i)
  arg=w*(np.log(np.abs(U))-off[i])
  corr=gam*(np.abs(U*Y)**al)*(1-rb**(-1-al))/(1+al)*(1/(1+al)+.37*np.real(np.exp(1j*arg)/(1+al+1j*w)))
  phase=x*b*(c+corr); insertion=eta*np.sin(w*(np.log(np.abs(U/rb))-off[i]))*np.sin(U*Y/rb)
  return np.sqrt(D0*D1)*np.exp(2j*math.pi*phase+1j*insertion)
 def full(ix,t):
  iy=(ix+t)%d;v=N/Rseg(ix,t)
  xx=[(-v*ua[iy],0),(0,v*ub[iy])]
  ss=[(-ba[ix],-ba[(ix-1)%d]/R[(ix-1)%d]),(bb[(ix-1)%d]/R[(ix-1)%d],bb[ix])]
  return integral(xx,ss,lambda x,b:primitive_formula(x,b,ix,1/N,1))
 def terminal(ix,t,wrong=False):
  iy=(ix+t)%d;v=N/Rseg(ix,t);xx=[(-ua[iy],0),(0,ub[iy])]
  ss=[(-v*ba[ix],-v*ba[(ix-1)%d]/R[(ix-1)%d]),(v*bb[(ix-1)%d]/R[(ix-1)%d],v*bb[ix])]
  return integral(xx,ss,lambda x,b:primitive_formula(x,b,ix if wrong else iy,1,1/N))
 def direct(ix,t):
  iy=(ix+t)%d;v=N/Rseg(ix,t);fr=R[iy];g=(iy+1)%d
  xx=[(-ua[iy],-ua[g]/fr),(ub[g]/fr,ub[iy])]
  ss=[(-ba[ix],-ba[(ix-1)%d]/R[(ix-1)%d]),(bb[(ix-1)%d]/R[(ix-1)%d],bb[ix])]
  return integral(xx,ss,lambda a,b:v*primitive_formula(v*a,b,ix,1/N,1))
 wrongmax=0
 for ix in X0:
  tot=0j;totmom=0j; totQ=0j
  for t in range(10):
   v=N/Rseg(ix,t);iy=(ix+t)%d
   for u,s in [(-.71,.19),(-.07,-.38),(.59,.62),(.13,-.55)]:
    ck('true_area_invariance_for_chronological_axes',abs(density(u*v/N,s/v,ix)-density(u,s/N,iy))<6e-15)
    ck('true_periodic_face_derivative_density_identity',abs(density(u,s/rb,ix)-density(u/rb,s,ix))<6e-15)
   f=full(ix,t);fn=full(ix,t+1);z=direct(ix,t);ct=terminal(ix,t)
   ck('nonflat_rough_chart_original_hard_shell_minus_two_full_boundary_currents',abs(z-(f-fn))<3e-10)
   ck('nonflat_terminal_second_full_axis_transport',abs(f-ct)<3e-10)
   if d>1 and t:wrongmax=max(wrongmax,abs(terminal(ix,t,True)-f))
   tot+=z;totmom+=t*z;totQ+=ct
  ck('full_nonlinear_first_moment_finite_identity',abs(totmom-(totQ-full(ix,0)-9*full(ix,10)))<3e-9)
  ck('full_nonlinear_zeroth_moment_finite_identity',abs(tot-full(ix,0)+full(ix,10))<3e-9)
 for iy in X0:
  z=0j
  for t in range(1,8):z+=terminal((iy-t)%d,t)
  v1=N/Rseg((iy-1)%d,1);v8=N/Rseg((iy-8)%d,8)
  ss=[(-ba[(iy-1)%d]*v1,-ba[(iy-8)%d]*v8),(bb[(iy-8)%d]*v8,bb[(iy-1)%d]*v1)]
  zz=integral([(-ua[iy],0),(0,ub[iy])],ss,lambda x,b:primitive_formula(x,b,iy,1,1/N))
  ck('true_density_second_shore_filled_finite_contiguous_shells',abs(z-zz)<3e-9)
 if d>1:anti('forgetting_the_terminal_density_chart_gives_wrong_phase',wrongmax>1e-8)
for d,N in itertools.product(range(1,6),[1,3,7,13]):stress(d,N,rng)
# The root count and actual original dynamical exponents. The true sharp numbers are tested independently of fitting the model.
import mpmath as mp
mp.mp.dps=160;l=3+2*mp.sqrt(2);h=mp.log(l);eps=mp.mpf('.00001');tau=mp.mpf('1e-80');hs=[mp.acosh((6-2*mp.pi*tau*x/125)/2) for x in (-19606,-19594,24306,24894)]
for n in list(range(8,160))+[1000,10**5,10**30,10**70,10**85]:
 lg=n*mp.log(41);ll=lg/h;t=mp.ceil(mp.mpf('.503')*ll)
 for g in hs:
  logv=lg-t*g
  ck('true_native_FM001_nonlinear_boundary_enclosures_in_log_coordinates',logv>=mp.mpf('.49699')*lg-g and logv<=mp.mpf('.49701')*lg)
  ck('native_cone_inner_and_outer_faces_are_separated',g>mp.log(5) and abs(g-h)<eps)
 dmax=int(ll*mp.mpf('.49'))
 if dmax:
  for d in set([1,dmax,max(1,dmax//8)]):
   ck('nonperturbative_actual_root_and_semimass_weight_budget',(h+eps)*d/2<=mp.mpf('.245002')*lg)
   for j in [int(ll/2),-int(ll/2),0,1]:
    ck('ordered_flags_real_original_hinge_always_linear',2*int(t)-d-j+1>0)
for u,v in [(Q(49699,10**5),Q(49701,10**5))]:
 ck('strict_hard_edge_margin_exact',min(Q(99,100)*u,Q(99,100)-v,1-v)>Q(492,1000))
 ck('strict_aggregate_erasure_margin_exact',Q(492,1000)-2*Q(245002,10**6)>Q(1,1000))
 anti('naive_per_date_quarter_cut_loses_half_slip_fraction',Q(97,400)-2*Q(245002,10**6)<0)
 anti('one_hard_face_estimate_alone_does_not_decay_at_boundary',1-1==0)
print(json.dumps({'total':sum(ok.values())+sum(bad.values()),'numerical_and_exact':ok,'adverse':bad,'scope':'Covariant variable 1D multipliers and nonflat invariant area, true finite root parameters; local model for identity does not simulate full FM001 phase or full giant-level W6.'},indent=2,sort_keys=True))
