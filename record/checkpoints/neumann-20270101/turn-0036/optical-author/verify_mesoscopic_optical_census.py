#!/usr/bin/env python3
"""Frozen checks: exact covariance identities, measured Haar-port simulation, all-layer arithmetic and sharp exact-prefix comparator."""
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
P=Path(__file__).resolve().parent
c=Counter(); mut=sys.argv[1] if len(sys.argv)>1 else ''
def ck(k,v):
 if not bool(v):raise RuntimeError(k)
 c[k]+=1
for fn,dig in [('mesoscopic_single_transmission_density_census_and_joint_native_hard_aperture.md','0c71d37bb578f962ba07a55b7158d59b2264ef33a2c10a50c3ed8ed409672e3f'),('exact_native_trace_prefix_optical_transition_scope.md','de68e07391b7faf55fa1e8af477459e0a9ce2c750022a9c9a473fb1ebe83a522')]:
 ck('frozen_source',hashlib.sha256((P/fn).read_bytes()).hexdigest()==dig)
R=np.random.default_rng(202701024773);tw=2*np.pi
def L(w):return abs(1-w)**2*(1-abs(w)**2)
def S(s):return (s-1)**2/((1+s)*(1+2*s))
def psi(x):return .5-4*np.exp(-x)+4.5*np.exp(-2*x)
def Ftrans(r):
 A=1-r**4;B=2*r*(1-r*r)
 return .5-4/np.sqrt((1+A)**2-B**2)+4.5/np.sqrt((1+2*A)**2-4*B**2)
for z in R.uniform(-.95,.95,400)+1j*R.uniform(-.95,.95,400):
 if abs(z)>=1:continue
 g=1/(1-z);s=L(z)
 ck('exponential_mixture_mean_equals_true_closed_Cauchy_data',abs(s-(2*g.real-1)/abs(g)**4)<3e-13)
 ck('degree_four_positive_holomorphic_mean_closure',abs(1-s-2*(1-abs(z)**2)*z.real-abs(z)**4)<2e-15)
 ck('exact_bounded_exponential_two_Laplace_kernel',abs((quad(lambda u:np.exp(-u)*psi((2 if mut=='scale' else 1)*u*s),0,100,epsabs=1e-12)[0])-S(s))<1e-11)
ck('true_single_spectral_point_is_not_unit_density',psi(0)==1 and S(0)==1)
bad=brentq(lambda r:r**3+2*r*r-2,0.,1.);ck('zero_spectral_defect_needs_analytic_mean',abs(L(-bad)-1)<1e-13 and bad>.8)
for _ in range(220):
 N=int(R.integers(8,44));theta=R.normal();h=R.uniform(.04,.44);t=R.uniform(-3.1,3.1,N);weight=R.uniform(.2,2,N);weight/=weight.sum()
 z=R.uniform(-2,2)+1j*R.uniform(.33,2);v=R.uniform(-1,1)+1j*R.uniform(.2,3)
 q,p=np.exp(1j*theta+1j*h*z),np.exp(1j*theta+1j*h*v);f=1/(1-q*np.exp(-1j*t));ff=1/(1-p*np.exp(-1j*t));g=weight@f;gg=weight@ff
 ck('balanced_Cauchy_product',abs(weight@(f*ff.conj())-(g+gg.conj()-1)/(1-q*p.conjugate()))<1e-11)
 ck('unbalanced_Cauchy_product',abs(weight@(f*ff)-(q*g-p*gg)/(q-p))<1e-10)
 U=np.diag(np.exp(1j*t));B,_=np.linalg.qr(R.normal(size=(N,N))+1j*R.normal(size=(N,N)));d=2;E=B[:,:d];C=B[:,d:].conj().T@U@B[:,d:];G=E.conj().T@(f[:,None]*E);sm=np.eye(d)-np.linalg.inv(G)
 rhs=q**d*np.linalg.det(U.conj().T)*np.linalg.det(C-q*np.eye(N-d))/np.linalg.det(np.eye(N-d)-q*C.conj().T)
 ck('physical_hard_compression_schur_roots_correct_orientation',abs(np.linalg.det(sm)-rhs)<1e-10)
 # Infinity-normalization and several roots for true finite Schur unweighted analytic moment.
 ang=tw*np.arange(2048)/2048;gd=(1/(1-np.exp(1j*ang-h)[:,None]*np.exp(-1j*t))).dot(weight);w=1-1/gd;s=L(w).real;b=S(s).mean()
 ck('zero_angular_mean_not_phase_invariance_assumption',abs(w.mean())<2e-13)
 ck('finite_quantitative_unit_density_witness',np.mean(abs(w)**4)<=8*np.sqrt(45*b)+540*b+1e-12)
# Genuine two-port Haar measurements, without using asymptotic Gaussian conditional exponential to prepare the readout.
def real_pulse(y,t,frames=96,ng=178):
 n=len(t); h=y/n;ring=tw*(np.arange(ng)+.231)/ng
 M=1/(1-np.exp(1j*ring-h)[:,None]*np.exp(-1j*t));g=M.mean(1);B=S(L(1-1/g)).mean()
 W=np.empty((n,4*frames),complex)
 for j in range(frames):
  z=R.normal(size=(n,2))+1j*R.normal(size=(n,2));E=np.linalg.qr(z)[0]
  W[:,4*j:4*j+4]=np.einsum('ia,ib->iab',E.conj(),E).reshape(n,4)
 G=(M@W).reshape(ng,frames,2,2);det=G[...,0,0]*G[...,1,1]-G[...,0,1]*G[...,1,0];s12=G[...,0,1]/det
 V=2*y*abs(s12)**2;r=psi(V).mean(0)
 return float(B),float(r.mean()),float(r.std()),float(V.mean()),np.mean(L(1-1/g))
sims=[]
for name,arr in [('regular',tw*(np.arange(1800)+.13)/1800),('cosine',None),('cluster',None),('vacuum',np.zeros(1800))]:
 if name=='cosine':
  q=tw*(np.arange(1800)+.14)/1800;x=q.copy()
  for _ in range(12):x-=(x+.72*np.sin(x)-q)/(1+.72*np.cos(x))
  arr=x
 if name=='cluster':arr=tw*(np.arange(1800)%19)/19+R.uniform(-1e-9,1e-9,1800)
 b,r,s,v,lv=real_pulse(2 if name=='vacuum' else 48,arr)
 ck('genuine_one_frame_angular_readout_bounded_approximation',abs(r-b)<.075)
 ck('actual_offdiagonal_variance_not_model_substitution',abs(v-lv)<.16)
 if name=='vacuum':ck('matrix_measured_offdiagonal_is_exactly_dark',abs(r-1)<1e-10 and b>.75)
 sims.append([name,b,r,s,v,lv])
# The all-equal unitary has exactly dark transmission at every finite dimension.
# At h=48/1800 its asymptotic optical prediction is only .649, not a finite identity.
b,r,sd,v,lv=real_pulse(48,np.zeros(1800),frames=5)
ck('retain_resolved_finite_h_vacuum_bias_instead_of_falsely_declaring_uniform_accuracy',abs(r-1)<1e-10 and .64<b<.66 and .09<lv<.11)
for n in [1000000,4000000,16000000]:
 y=np.sqrt(float(n));h=y/n
 ck('genuine_all_equal_unitary_joint_schedule_closure',abs(Ftrans(np.exp(-h))-1)<25*h)
# Explicit closed transition function; no positivity assumed from the closed algebra alone.
phase=tw*(np.arange(16384)+.125)/16384
for a in [0,.001,.04,.2,.6,1,1.3,1.8,2.4,3.8,7.]:
 r=np.exp(-a);ex=Ftrans(r);direct=S(L(r*np.exp(1j*phase))).mean()
 ck('critical_transition_measured_phase_integral',abs(ex-direct)<2e-14)
 ck('strict_positive_every_finite_scale_sample',ex>0)
# Test exact physical-prefix interpolation mechanism on finite simple syntheses, not assert a proof of infinite arrays.
for J,N in [(4,507),(6,799),(9,1327),(11,1511)]:
 K=2*J+1;ar=tw*np.arange(K)/K;cnt=np.full(K,N//K);cnt[:N%K]+=1
 th=np.repeat(ar,cnt);gid=np.repeat(np.arange(K),cnt)
 jitt=np.concatenate([np.linspace(-1,1,k)*2e-7 for k in cnt]);th+=jitt
 f=np.vstack([np.ones(K)]+[p(j*ar)*np.sqrt(2) for j in range(1,J+1) for p in (np.cos,np.sin)]).T
 planted=R.normal(size=K)*.0004;sh=f@planted;sh-=cnt@sh/N
 tgt=th+sh[gid]
 def vec(x):
  xi=f@x;ang=th+xi[gid]
  comp=[np.mean(xi[gid])]
  for j in range(1,J+1):
   r0=np.sqrt(2)*np.mean(np.exp(1j*j*ang)-np.exp(1j*j*tgt))/(1j*j);comp.extend((r0.real,r0.imag))
  return np.array(comp)
 x=np.zeros(K)
 for j in range(20):x-=vec(x)
 new=th+(f@x)[gid];rec=[abs(np.mean(np.exp(1j*j*new))-np.mean(np.exp(1j*j*tgt))) for j in range(1,J+1)]
 ck('finite_real_complex_prefix_and_determinant_fit_roundoff',max(rec)<7e-15 and abs(np.sum(new-th))<1e-12)
 ck('fitted_true_fine_labels_remain_simple',np.min(np.diff(np.sort(new)))>1e-10)
 for h in [1e-10,.001/K,.2/K,1/K,3/K]:
  root=tw*(np.arange(220)+.0231)/220
  dist=np.min(abs(np.angle(np.exp(1j*(root[:,None]-ar)))),1);keep=dist>.15/K
  gd=(1/(1-np.exp(1j*root-h)[:,None]*np.exp(-1j*new))).mean(1);ww=1-1/gd
  fals=np.exp(1j*K*root-h*K)
  ck('source_jitters_may_exceed_h_good_origins_still_stable',np.max(abs(ww[keep]-fals[keep]))<.22)
# Native log transport modulus directly quadrature measured near and far, even for displacements much bigger than h.
for h in [.001,.0035,.016,.06,.19]:
 tt=tw*(np.arange(65536)+.41)/65536
 for u in [0.00001,.001,.015,.11,.5,1.33,3.05]:
  a=1/(1-np.exp(1j*tt-h));b=1/(1-np.exp(1j*(tt-u)-h));v=np.mean(abs(a-b))
  ck('Cauchy_angular_log_cost_not_global_linear_W1',v<3.0*np.log1p(u/h) and v>.05*np.log1p(u/h))
# Verify signed periodic true geometric-layer resolvent vs every point in small finite array; plus all-scale deterministic bound.
D=41/5
for nn in [1,2,3]:
 N=41**nn;T=5*41**(nn-1);j=np.arange(T);m=np.zeros(T,int)
 for k0 in range(nn):m+=8*(j%41**k0==0)
 m[0]+=1
 ck('nonflat_arithmetic_multiplicities_and_extra_label',m.sum()==N)
 for y in [2.,5.,12.5,35.,73.,209.]:
  for theta in [0.151,.714,1.414]:
   f=1/(1-np.exp(1j*(theta-tw*j/T)-y/N));g=m@f/N;pred=1+0j
   for k0 in range(nn):
    a=T//41**k0;v=np.exp(1j*((a*theta)%tw)-a*y/N);pred+=8*a/N*v/(1-v)
   v=np.exp(1j*theta-y/N);pred+=v/(N*(1-v))
   ck('complete_arithmetic_resolvent_layer_sum',abs(g-pred)<1e-10)
for n in [2,3,7,15,28]:
 N=41**n
 for l in np.geomspace(2,1e7,60):
  if l>=N:continue
  t=l/(D*41.**np.arange(n));z=t[t<320];part=np.sum(z/np.sqrt(np.expm1(2*z)))
  cw=8/np.sqrt(l)*part+np.sqrt(l/np.expm1(2*l/N))/N
  ck('uniform_joint_schedule_geometric_scale_estimate',cw<(8/np.sqrt(l)+1/np.sqrt(float(N)))*1.6)
# Integrate the exact weak tail envelope, not raw global W cost.
for Y in [3.,80.,370.,1.2e4,4e6]:
 for B in [.001,.3,1.,2.,3.]:
  for Z in [.02,.9,11.,84.]:
   # rational split for the union, with exact partial fractions for the A term.
   J=np.log1p(B/Y)+B/Y*np.log1p(Y/B)
   expected=(1+Z+B*np.log1p(Y/B))/Y
   ck('uncapped_log_integral_restores_beta_quarter',J+2*Z/Y+1/Y<=3*expected+1e-16)
# Cross-scale balanced kernels -> independent if scales separate even at same origin; equal scales cannot be called independent.
for p in np.geomspace(.0001,.02,11):
 for fac in [3.,10.,51.]:
  a=p;b=fac*a
  q=np.sqrt(a*b)/(1-np.exp(-a-b));ck('different_scales_covariance_exact_denominator',q<(1+2*b)/np.sqrt(fac))
ck('same_scale_covariance_is_not_zero',(1e-5/(1-np.exp(-2e-5)))>.49)
# explicit wrong-reasoning mutation checks
ck('ordinary_single_height_measurement_not_retrospective_heat',Ftrans(1.)==1.)
ck('bounded_criterion_direction_and_scale',S(0)==1 if mut!='direction' else S(0)==0)
ck('trace_and_determinant_comparator_not_actual_matrix',abs(Ftrans(.6)-Ftrans(0))>.012 if mut!='extrapolate' else Ftrans(.6)==Ftrans(0))
print(json.dumps({'checks':sum(c.values()),'sections':dict(sorted(c.items())),'actual_Haar_frame_finite_measurements_columns_name_prediction_measured_frame_sd_Tmean_Lmean':sims,'false_nonzero_constant_without_analytic_anchor':-bad,'scope':'finite tests only; no claim to evaluate the full fixed physical coupling tail and no use of heat'},sort_keys=True))
