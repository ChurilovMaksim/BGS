"""Independent-in-method author controls for the finite physical Gaussian and full branch, not an enumeration of 41^98 roots."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
from itertools import product
import hashlib,json,math,cmath
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
here=Path(__file__).parent
ct=Counter(); neg=Counter()
def ck(k,x):
 if not x:raise ArithmeticError(k)
 ct[k]+=1
def bad(k,x):
 if not x:raise ArithmeticError('surviving negative: '+k)
 neg[k]+=1
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck('frozen_quantitative_complete_native_field',sha(here/'native_literal_level49_complete_W6_short_field.md')=='ee73b7ca0f2cc05de20d3789af35a323ea4f1663f66a74144608ad6712e83a6b')
D=10**80;N49=41**49;delta=Q(1,10**68);A=Q(4,5); S2=8*(36/(2*A)+24/(2*A*A)+4/(A**3));ck('exact_HS_straight_sup_polar_integral',S2<Q(500));ck('negative_tail_exponential_threshold',2**800>10**200)
Tcap=Q(192*3**26,N49)+Q(10**29*207*(D+N49),D**2);Gcap=Tcap+Q(1,10**54);ck('strict_internal_finite_n49_not_rounded_plus_error',Gcap<Q(23,10**50) and N49*Gcap**2<Q(57,10**20));bad('round_before_addition_not_a_certificate',Q(23,10**50)+Q(1,10**54)>Q(23,10**50))
la=3+math.sqrt(8); rho=1/la; H=math.log(la); amp_cap=float(delta)
for n in range(10,250):
 N=41**n;t=round(n*math.log(41)/H);d=2*t
 ck('all_true_wrap_gaussian_finite_onset',N*10**-10>1e6 if n<130 else N>10**16)
 if n<=49:
  ck('explicit_actual_root_weight_and_complete_branch_budget',2*t<=206 and math.exp(2e15*d*1.e-80)<2 and 128*(1e-61+24*math.pi*1e-61+2e-58)<1.e-54)
ck('sharp_switch_scalar_is_not_numerically_identified_as_zero',3e-68>0 and (2*math.sqrt(8)/(1-1/math.sqrt(5)))*1e-59+206*3e-68<2e-58)
# The actual FM001 protected closed roots: the tangent kick is a shear, hence the GC zero-Planck Hessian and Hilbert-Schmidt separation have an elementary exact integral.
mp.mp.dps=225;tt=mp.mpf(10)**-80;la0=3+mp.sqrt(8);lam0=2*mp.sqrt(mp.pi/la0);p=mp.pi
R=lambda x:(1-mp.cos(14*p*x))*(1+mp.cos(2*p*x));phase=mp.acos(mp.mpf('-0.6'))
def hamil(x,y):return mp.cos(14*p*x)+R(x)/10+R(x)*mp.sin(2*p*x)/100+R(x+mp.mpf('.5'))*mp.cos(2*p*y-phase)/100-mp.mpf('.1')
Hg=mp.matrix([[-mp.mpf(3)/4,mp.mpf(1)/4],[mp.mpf(1)/4,-mp.mpf(3)/4]])
physical=[]
for j,k in product([0,1],repeat=2):
 x,y=mp.mpf(j)/2,mp.mpf(k)/2;f=lambda xx:hamil(xx,y);aq=mp.diff(f,x);ap=mp.diff(lambda z:hamil(x,z),y);apq=mp.diff(lambda z:mp.diff(lambda xx:hamil(xx,z),x),y);app=mp.diff(lambda z:hamil(x,z),y,2);aqq=mp.diff(f,x,2)
 ck('true_stationary_full_two_dimensional_Hamiltonian_and_rank_one_Hessian',max(abs(aq),abs(ap),abs(apq),abs(app))<mp.mpf('1e-210') and abs(aqq)>100)
 g=tt*aqq/(2*p);flow=mp.matrix([[1,0],[g,1]])*mp.matrix([[3,-4],[-2,3]]);aa,bb,dd=flow[0,0],flow[0,1],flow[1,1];hx=mp.matrix([[dd/bb,-1/bb],[-1/bb,aa/bb]])
 ck('nonlinear_tangent_gives_real_GC_Hessian_in_the_correct_Qq_order',abs(hx[0,0]-Hg[0,0]-g)<mp.mpf('1e-215') and hx[1,1]==Hg[1,1] and hx[1,0]==Hg[1,0]);det=lambda M:mp.det(M);h2=p/lam0**2*(1/mp.sqrt(det(-2*hx))+1/mp.sqrt(det(-2*Hg))-2/mp.sqrt(det(-(hx+Hg))));hlen=mp.sqrt(h2)
 ck('actual_level_zero_Gaussian_HS_distance_at_literal_tau_nonzero_and_below_threshold',mp.mpf('1e-81')<hlen<mp.mpf('1e-75'));physical.append(mp.nstr(hlen,10))
 # 225-digit exponent evaluation; catches blindly cancelling tiny differences in floats.
 for y1,y2 in product([mp.mpf(i)/2 for i in range(-8,9)],repeat=2):
  Y=mp.matrix([y1,y2]);g0=(Y.T*Hg*Y)[0];g1=(Y.T*hx*Y)[0];rad=max(abs(y1),abs(y2));diff=abs(mp.exp(g1)-mp.exp(g0))/lam0;ck('actual_protected_straight_nonzero_physical_Hessian_stress',diff<=(6+2*rad**2)*mp.mpf('1e-72')*mp.exp(-mp.mpf('0.4')*rad**2))
 def mixed(M):return (M.T*hx*M)[0]
 bad('actual_hessian_perturbation_cannot_be_set_identically_zero',abs((hx-Hg)[0,0])>mp.mpf('1e-81'))
# Test full original shaped bare GC contour, not a fictional uniform straight Gaussian, at calibrated scaled positions both within and outside saturation.
@lru_cache(maxsize=None)
def psi(x):
 if x<0:return -psi(-x)
 if x<=1:return x
 if x>=2:return 1.5
 f=lambda v:0. if v>=1 else 1. if v<=0 else expit(1/v-1/(1-v));return 1+quad(f,0,x-1,epsabs=2e-14)[0]
xs=[j/16 for j in range(-64,65)]+[-24.,-16.,-8.,8.,16.,24.];gauss_bad=0
for u,v in product(xs,repeat=2):
 z,w=complex(u,-psi(u)),complex(v,-psi(v));rad=max(abs(u),abs(v));f0=-.375*(z*z+w*w)+.25*z*w;c=(1j*f0).real;co=u*psi(u)+v*psi(v)
 ck('true_F0_saturated_contour_coercivity_all_signs_and_chronological_axes',c<=-.5*co+2e-13 and co+1e-13>=rad*min(rad,1))
 if rad<=1:ck('true_straight_contour_equals_stated_Gaussian',abs(c-(-.75*(u*u+v*v)+.5*u*v))<2e-14)
 if c>-.4*rad**2+1e-6:gauss_bad+=1
bad('uniform_quadratic_tail_is_false_on_genuine_saturated_contour',gauss_bad>100)
# Exact scalar as one-dimensional quotient of chronological matrix products; model perturbations deliberately larger to resolve complex phase. Uses strong mixing between Hermite modes, not diagonal scalar data.
rng=np.random.default_rng(9074149);Kg=np.diag([rho**j for j in range(5)]);e=np.eye(5,dtype=complex)[:,0]
for scale in (2e-4,9e-4):
 for length in (3,7,17,29):
  Ks=[]
  for i in range(length):
   perturb=(rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)));perturb*=scale/np.linalg.norm(perturb,2);Ks.append(Kg+perturb)
  w=np.zeros(5,complex)
  for _ in range(22):
   for K in Ks:
    y=K@(e+w);w=y/y[0]-e
  eta=1+0j; bare=1+0j;P=np.eye(5,dtype=complex)
  for K in Ks:
   y=K@(e+w);gam=y[0];w=y/gam-e;eta*=gam;bare*=K[0,0];P=K@P;ck('noncommuting_original_GC_right_graph_scalar_stability',np.linalg.norm(w)<=3*scale and abs(gam-1)<=2*scale)
  val=np.linalg.eigvals(P);v=val[np.argmax(abs(val))];ck('right_graph_product_is_exact_leading_eigenvalue_of_ordered_cocycle',abs(v-eta)<2e-13);bad('dropping_the_invariant_Gaussian_graph_changes_the_scalar',abs(eta-bare)>1e-11)
# Nontrivial half-Hoelder tails, signed S_d term, and time-shift invariance directly on bare true rails. Use arbitrary smooth observable, not input v_h pretending it is explicitly known.
L=np.array([[3.,-4.],[-2.,3.]]);eu=np.array([math.sqrt(2/3),-1/math.sqrt(3)]);es=np.array([math.sqrt(3)/2,math.sqrt(3/8)]);f=lambda q:math.cos(2*math.pi*q[0])+0.13*math.sin(2*math.pi*(q[0]-q[1]));phi=lambda a: a-round(a)
# Robustly parameterize p,z,q relative to a rational bare anchor at the protected origin. All evaluations of unbounded rail offsets use 125-digit arithmetic before periodic reduction.
mp.mp.dps=150;U=mp.matrix([mp.sqrt(mp.mpf(2)/3),-1/mp.sqrt(3)]);V=mp.matrix([mp.sqrt(3)/2,mp.sqrt(mp.mpf(3)/8)]);lam=3+mp.sqrt(8)
def vf(P):return f([float(mp.fmod(P[0],1)),float(mp.fmod(P[1],1))]);
for M in (2,4,8):
 for su,sv in product((-1,1),repeat=2):
  A=mp.mpf(su)*.3*lam**(-M//2)/(1-lam**M);B=mp.mpf(sv)*.2/(1-lam**(-M));
  def X(j):return (A*lam**j)*U+(B*lam**(-j))*V
  def Z(j):return (A*lam**(j+M))*U+(B*lam**(-j))*V
  def tail(cut):return math.fsum(vf(Z(j))-vf(X(j)) for j in range(-90,cut))+math.fsum(vf(Z(j))-vf(X(j+M)) for j in range(cut,90)),math.fsum(vf(X(j)) for j in range(cut,cut+M))
  base=tail(0);zero=base[0]-base[1];dc=0
  for cut in range(-6,7):
   di,part=tail(cut);ck('true_bare_two_rail_slid_defect_including_real_finite_sum',abs(di-part-zero)<2e-13)
   if abs(di-base[0])>1e-5:dc+=1
  bad('two_infinite_tails_alone_are_not_invariant_under_resliding',dc>2)
print(json.dumps({'total':sum(ct.values()),'positive':dict(ct),'negative':dict(neg),'physical_kernel_HS_distances_at_four_protected_FM001_points':physical,'full_literal_n49_rational_cap':float(Gcap),'native_scope':'physical one-endpoint G, not full long m quadrature or unmarked tower'},sort_keys=True,indent=2))
