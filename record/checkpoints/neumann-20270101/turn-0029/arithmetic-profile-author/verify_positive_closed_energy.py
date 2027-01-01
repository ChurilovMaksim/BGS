#!/usr/bin/env python3
"""Actual cotangent trace, duplicate labels, true DPP pair integral, transport and rational scope tests."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import pi,exp,cos,sin,tanh,sqrt,factorial
import hashlib,json,sys
import numpy as np
from scipy.special import roots_legendre
P=Path(__file__).resolve().parent; c=Counter(); mut=sys.argv[1] if len(sys.argv)>1 else ''
def ck(k,ok):
 if not bool(ok):raise RuntimeError(k)
 c[k]+=1
dig='72a5eb48fb2350d8bed944bc735040052764f76181a1c2397d0a236defcca286'
ck('exact_frozen_proof',hashlib.sha256((P/'explicit_bounded_closed_pair_energy_sine_and_true_arithmetic_gap.md').read_bytes()).hexdigest()==dig)
R=np.random.default_rng(2027010247); tw=2*pi;D=41/5;rho=1/tw
def k(u):return 1/((u*u+.75)**2+1)
def b(u):return 1/(u*u+.75-1j)
def deficit(m1,m0):return .2-abs((m1-m0)/(m1-m0.conjugate()))**2
def wedge(u,wt):
 w=wt*k(u);q0=sum(w);q1=sum(w*u);q2=sum(w*u*u);A=q0*q2-q1*q1
 return .8*A/abs(sum(wt*b(u)))**2
# Distinct and repeated inputs, translation and arbitrary affine normalization.
for nn in [2,3,7,13,22,44]:
 for _ in range(19):
  x=np.round(R.normal(0,4,nn),1);wt=R.integers(1,7,nn);u=x-.5
  def m(z):return 2*sum(wt/(x-z))
  m0,m1=m(1j),m(1+1j);G=wedge(u,wt)
  ck('true_unweighted_Cauchy_trace_vs_pair_sum',abs(G-deficit(m1,m0))<9e-14)
  A=sum(wt[j]*wt[l]*(u[j]-u[l])**2*k(u[j])*k(u[l]) for j in range(nn) for l in range(j))
  ck('sum_over_all_distinct_labels_including_coincident_sites',abs(.8*A/abs(sum(wt*b(u)))**2-G)<8e-13)
  A1=(np.sqrt(wt)/(x-1-1j));A0=np.sqrt(wt)/(x-1j)
  ck('two_site_determinant_wedge',abs(A-(np.vdot(A1,A1)*np.vdot(A0,A0)-abs(np.vdot(A0,A1))**2).real)<1e-10)
  a=exp(R.uniform(-1,1));d=R.uniform(-2,3)
  ck('ordinary_trace_affine_immunity',abs(G-deficit(a*m1+d,a*m0+d))<9e-14)
  ck('profile_deficit_bounded',-2e-15<=G<=.2+2e-15)
# True periodic cotangent vs truncated positive full-period lift; prove a posteriori bound for tails.
for N in [2,3,7,11,17,29]:
 for i in range(11):
  y=R.uniform(-pi*N,pi*N,N);y[1]=y[0] if i%2 else y[1];x=y+.5
  def mh(z):return sum(1/np.tan((x-z)/(2*N)))/N
  d=deficit(mh(1+1j),mh(1j));K=320
  u=(y[:,None]+tw*N*np.arange(-K,K+1)).reshape(-1);w=k(u);q0=w.sum();q1=w@u;q2=w@(u*u);B=b(u).sum()
  tail2=2/(tw**2*N*(K-.5));tail1=1/(tw**3*N*N*(K-.5)**2);tail0=2/(3*tw**4*N**3*(K-.5)**3)
  # For |v| >= 2 pi N(H-1/2), k(v) <= |v|^-4 and |b| <= |v|^-2.
  lo=max(0,(q0*q2-(abs(q1)+tail1)**2))/(abs(B)+tail2)**2
  hi=((q0+tail0)*(q2+tail2)-max(0,abs(q1)-tail1)**2)/max(1e-30,abs(B)-tail2)**2
  ck('true_periodic_cotangent_bracketed_by_positive_label_lifts',.8*lo-4e-13<=d<=.8*hi+4e-13)
  ck('full_lift_resolution',.8*(hi-lo)<.0025)
# Direct genuine periodic geometric layers and cell average. Exact arith ring count arithmetic from TRACE2278.
arb=.8*(41/40)/(6*D**2);cD=8/D*tanh(.5/D);fun=lambda n:5*41**(n-1)
def layers(z,N,theta,sz):
 # i*(1+u)/(1-u) from complex expm1, avoids direct summation for 41^4.
 v=1j*np.asarray(z)/N + 1j*theta
 return sum(1j*(8 if a>1 else 1)*a/N*(-1-2/np.expm1(v*a)) for a in sz)
for n in [1,2,3,4,7,15]:
 N=41**n; T=fun(n); sizes=[1]+[fun(j) for j in range(1,n+1)];ck('genuine_sheet_multiplicity_sum',1+8*sum(sizes[1:])==N)
 idx=R.integers(0,T,min(1400,T)) if n<=7 else R.integers(0,10000000,400)
 if n>=7:continue # below machine-resolved origins otherwise; no floating evaluation near 41^15
 gl,gw=roots_legendre(64); values=[]
 for j in idx:
  # Hierarchical phase reduction before taking exponential maintains tooth precision.
  def m(z):
   zz=np.asarray(z);res=0.
   for a in sizes:
    w0=1 if a==1 else 8
    phase=tw*((int(j)*a)%T)/T+tw*(gl/2)*a/T
    v=1j*((zz-.5)*(a/N)+phase)
    res+=1j*w0*a/N*(-1-2/np.expm1(v))
   return res
  m0,m1=m(1j),m(1+1j);de=deficit(m1,m0)
  ck('true_base_poisson_lower_bound',min(m0.imag.min(),m1.imag.min())>cD-1e-12)
  values.append(float(gw@de/2))
  ck('numeric_pair_profile_cell_mean',0<=values[-1]<arb)
 if n<=2:
  j=np.arange(T);w=np.ones(T,dtype=int)*int(8 if mut!='flat' else 1)
  for a in range(1,n):w+=8*(j%41**a==0)
  w[0]+=1
  ck('do_not_delete_the_true_eight_and_valuation_multiplicities',w.sum()==N)
  for h in range(-13,15):ck('no_fake_independence_in_multiplicity_ratio',np.mean(np.roll(w,h)/w)<=41/40+1e-13)
 ck('arithmetic_not_sine_limit_scalar',.2-np.mean(values)>.1979674)
for B0 in [2,7,22,70,201,999]:
 js=np.arange(1,B0+1,dtype=float);tr=2/3*np.sum(js*js*((js-.5)**(-3)-(js+.5)**(-3)))
 closed=4/3*np.sum((js-.5)**(-2))-(2/3)*B0**2/(B0+.5)**3
 ck('telescoping_with_finite_boundary_flux',abs(tr-closed)<5e-14)
 ck('uniform_convergent_positive_lattice_integral',0<2*pi*pi/3-tr<3.0/B0)
# Separate direct 2D determinantal integration (no Fourier replacement in this calculation).
x,w=roots_legendre(506);ang=pi*x/2;u=np.tan(ang);qw=(pi/2)*w*(1+u*u);t=u[:,None]-u[None,:]
f=(rho**2/2)*(t*t)*(1-np.sinc(t/(2*pi))**2);kw=qw*k(u)
raw=float(kw@f@kw);EA=.01+exp(-2)/25*(cos(.5)+2*sin(.5))**2
ck('direct_Sine_two_point_integral_in_both_real_coordinates',abs(raw-EA)<1.9e-8)
ck('both_residue_moments',max(abs(sum(kw)-tw/5),abs(sum(kw*u*u)-pi/2))<5e-12)
for s in [.15,.3,1.,2.,3.]:
 q1=(tw/5)*exp(-s)*(cos(s/2)+2*sin(s/2));q2=sum(kw*np.cos(s*u));ck('Fourier_residue_crosscheck',abs(q1-q2)<2e-5)
for _ in range(510):
 u=R.normal(size=3)*R.uniform(.008,22);g=np.sinc((u[:,None]-u[None,:])/tw)
 ck('three_point_positive_Gram_bound',-9e-15<=np.linalg.det(g)<=np.linalg.det(g[:2,:2])+9e-15)
 # Arbitrary heterogeneous M and A, used with positive tilted Jensen, not a division of means.
 u=R.uniform(.01,2.7,7);v=R.uniform(.02,5.,7);a=rho*np.sum(u/v**2);lower=rho*sum(u)**3/sum(u*v)**2
 ck('weighted_positive_denominator_Jensen',a>=lower-1e-12)
r=F;Q=10**7
# Independent rational constant enclosure using factorial series, positive exp tail.
ex=sum(F(2**j,factorial(j)) for j in range(24))+F(2**24,factorial(24))/(1-F(2,25))
co=sum(F((-1)**j,2**(2*j)*factorial(2*j)) for j in range(8))
si=sum(F((-1)**j,2**(2*j+1)*factorial(2*j+1)) for j in range(8))
ck('outward_exp_sin_cos',1/ex>F(1353352,Q) and co>F(8775825,Q) and si>F(4794255,Q))
ck('outward_sqrt3_inverse',3*F(5773503,Q)**2>1)
early=F(4,5)*F(41,40)/(6*F(41,5)**2)
Elo=F(1,100)+F(1353352,Q)/25*(F(8775825,Q)+2*F(4794255,Q))**2
slo=F(4,5)*Elo/(F(8,5)+F(5773503,Q))**2
ck('strict_positive_arithmetic_to_sine_gap',slo-early>F(2735,10**6) if mut!='direction' else early-slo>F(2735,10**6))
xx=F(5,82);cinf=F(40,41)*(xx-xx**3/3);lup=2*F(447214,10**6)*(1+F(447214,10**6))/cinf
ck('outward_true_transport_constant',5*F(447214,10**6)**2>1 and lup<F(21787,1000))
d=lambda hh:2*F(355,113)*F(41,5)*hh*(F(41,5) if mut=='units' else 1)
for n in range(1,32):
 hh=F(1,10**20) if n<=24 else F(6,10**12) if n<=29 else F(1345,10**12) if n==30 else F(353,10**9)
 ck('literal_level_radian_units_and_positive_residual',slo-early-lup*d(hh)>F(233,10**5))
# Physical distance sensitivity integrated directly on a concrete small ring.
for N in [7,11,19,41]:
 gap=tw/N;ori=tw*R.uniform(size=N);new=ori+gap*.03*R.uniform(-1,1,N);ang=np.linspace(0,tw,4500,endpoint=False);dist=N*np.mean(abs(ori-new))
 for tt in [0.,1.]:
  def readout(xs):
   v=1j*((ang[:,None]-xs)+tt/N)-1/N
   return 1j*np.mean(-1-2/np.expm1(v),axis=1)
  ck('common_observation_angle_kernel_L1_W1',np.mean(abs(readout(ori)-readout(new)))<=dist+1e-12)
print(json.dumps({'checks':sum(c.values()),'sections':dict(sorted(c.items())),'sine_pair_numerator_direct_2d':raw,'sine_pair_numerator_exact':EA,'arith_deficit_upper':float(early),'sine_deficit_certified_lower':float(slo),'literal_n31_gap_certified_lower':float(slo-early-lup*d(F(353,10**9))),'scope':'finite calibration and analytic kernels; not a full fixed-coupling tail or formalization'},sort_keys=True))
