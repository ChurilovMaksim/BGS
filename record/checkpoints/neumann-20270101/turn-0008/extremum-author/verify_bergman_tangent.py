#!/usr/bin/env python3
"""Finite author checks, distinct from the limiting functional CLT, UI and frozen transfer proofs."""
from pathlib import Path
from collections import Counter
import sys,hashlib,json
import numpy as np
from scipy.linalg import null_space
from scipy.integrate import quad
from scipy.special import gammaln,exp1
p=Path(__file__).resolve().parent
ct=Counter()
def ck(key,value):
    if not bool(value):raise RuntimeError(key)
    ct[key]+=1
ck("frozen",hashlib.sha256((p/'quenched_resonance_depth_extremum_and_bergman_tangent.md').read_bytes()).hexdigest()=="8bd70a541afe49fef44ae630b8afaa57a68aa490e4271a33e42c40c37761f447")
R=np.random.default_rng(20270101629);tw=2*np.pi
for N,m in [(9,1),(14,2),(21,3),(30,1)]:
 for trial in range(3):
  ang=tw*R.random(N//m);la=np.repeat(np.exp(1j*ang),m);v=R.normal(size=N)+1j*R.normal(size=N);v/=np.linalg.norm(v);w=abs(v)**2;e=N*w;O=null_space(v.conj()[None,:]);C=O.conj().T@(la[:,None]*O);ev0=np.linalg.eigvals(C);ev=np.r_[0,np.conj(ev0[abs(ev0)<1-1e-8])];rad=abs(ev);dp=-N*np.log(np.maximum(rad,1e-290));th=tw*(np.arange(1536)+.271)/1536;u=np.exp(1j*th)
  for y in (1,2.4,5.3,9):
   r=np.exp(-y/N);z=r*u;q=1/(1-z[:,None]*la);H=(2*q-1)@w;Sf=(H-1)/(H+1);H0=np.mean(2*q-1,axis=1).real;deep=dp>=y
   if sum(deep)==0:raise ValueError("the genuine inner has a center zero")
   P=((1-rad[deep]**2)/abs(1-u[:,None]*np.conj(ev[deep]))**2).sum(axis=1)/N
   D4=((1-(r*rad[deep])**2)/abs(1-r*u[:,None]*np.conj(ev[deep]))**2).sum(axis=1)/N
   for j in np.linspace(0,len(u)-1,28).astype(int):
    ck("true_nonnormal_deep_green",P[j]<=11*(-np.log(abs(Sf[j])))/y+1e-11)
    ck("true_poisson_semigroup_majorant",P[j]<=4*D4[j]+1e-11)
    ck("true_unweighted_flux_comparison",P[j]<=4*(H0[j]+5/y)+1e-11)
   ck("angular_deep_sum_exact",abs(P.mean()-sum(deep)/N)<3e-8)
   ck("log_denominator_mean",abs(np.log(abs(H+1)).mean()-np.log(2))<5e-10)
   # Arbitrary deterministic bins, centered in radians with true dark/multiple labels retained.
   B=int(np.ceil(tw*N/y));idx=(np.angle(la)%(tw)/(tw)*B).astype(int);count=np.bincount(idx,minlength=B);mass=np.bincount(idx,weights=e,minlength=B);bad=mass<count/2;hit=count>0;Z=sum(((mass[hit]-count[hit])**2/count[hit]))/N
   ck("bad_bin_quadratic_certificate",sum(count[bad])/N<=4*Z+1e-14)
   for j in range(0,len(u),97):
    po=(1-r*r)/abs(1-z[j]*la)**2
    ck("positive_coarse_log_kernel_distortion",sum(po[~bad[idx]])/N<=2*np.e*sum(po*e)/N+1e-12)
# Independent line integration of the exact proper Gaussian covariance and opposite-sign pseudocovariance.
qcx=lambda f: quad(lambda x:np.real(f(x)),-np.inf,np.inf,epsabs=2e-10)[0]+1j*quad(lambda x:np.imag(f(x)),-np.inf,np.inf,epsabs=2e-10)[0]
for z in [.3j,.4+1.3j,-.9+2.7j,2+.4j]:
 for w in [.3j,.2+2.1j,1+.9j,-2+.8j]:
  cv=qcx(lambda u:4/tw/((z-u)*(np.conj(w)-u)));pv=qcx(lambda u:-4/tw/((z-u)*(w-u)))
  ck("physical_mark_cauchy_covariance",abs(cv-4j/(z-np.conj(w)))<2e-8);ck("zero_analytic_pseudocovariance",abs(pv)<2e-8)
  K=-1/(np.pi*(z-np.conj(w))**2);Dz=(z-1j)/(z+1j);Dw=(w-1j)/(w+1j);K2=(2j/(z+1j)**2)*np.conj(2j/(w+1j)**2)/(np.pi*(1-Dz*np.conj(Dw))**2);ck("Bergman_conformal_jacobian",abs(K-K2)<4e-13)
for y in [1,3,7,17,45.,150.]:
 for eps in np.geomspace(1e-5,.25,19):
  t=eps**(2/7);M=1/t;ck("balanced_near_count_far_density",abs(M*M*eps/np.sqrt(t)-t)<3e-15)
  for k in (1,2,3,7,26,93):
   # Real characteristic majorant; unequal exponential scales (at least one scale equals a).
   a=1/(M*M*y);aa=a*np.exp(R.uniform(0,2,k));aa[0]=a;s=.73/a
   ck("actual_exp_characteristic_product",np.prod(1/np.sqrt(1+(s*aa)**2))<=(1+a*a*s*s)**(-k/2)*(1+1e-12))
   if k>=2:
    I=np.sqrt(np.pi)*np.exp(gammaln((k-1)/2)-gammaln(k/2))
    ck("density_integral_sqrt_count",I*np.sqrt(k)<=4.45)
# Sine exact depth integral and proper complex Gaussian log-potential: nonzero shifts are STRICT.
eg=np.euler_gamma;d=(np.log(2)-eg)/2
for y in np.geomspace(.04,160,29):
 J=.5*quad(lambda s:-np.expm1(-s)/s,0,2*y)[0]
 ck("sine_budget_exact_constant",abs(J-.5*(eg+np.log(2*y)+exp1(2*y)))<4e-12)
for shift in (.2,.62,1,1.9,3.8):
 val=quad(lambda u:np.exp(-u)*np.log(max(shift,np.sqrt(2*u))),0,shift*shift/2)[0]+quad(lambda u:np.exp(-u)*np.log(np.sqrt(2*u)),shift*shift/2,np.inf)[0]
 ck("strict_shifted_gaussian_potential",val>d and abs(val-d-(np.log(shift)+.5*exp1(shift**2/2)-d))<4e-12)
# Physical 41-adic Fourier layers with their true shared shift and extra single deepest tooth.
D=41/5
for n in (1,2,3):
 T=5*41**(n-1);N=41**n;l=np.arange(T);m=np.full(T,8)
 for k in range(1,n):m+=8*(l%41**k==0)
 m[0]+=1
 for y in (2,11,45,95,300):
  for th in [0.019,.31,.89,2.03]:
   z=np.exp(-y/N+1j*th);lam=np.exp(tw*1j*l/T);H=sum(m*(1+z*lam)/(1-z*lam))/N
   pred=(1+z)/((1-z)*N)
   for k in range(n):
    w=z**(T//41**k);rho=8/(D*41**k);pred+=rho*(1+w)/(1-w)
   ck("literal_bare_layer_coherent_sum",abs(H-pred)<1.9e-9)
for y in [1,11,64,1000,1e4,1e6]:
 A=0.;B=0.
 for k in range(13):
  aa=D*41**k;rho=8/aa;u=2*y/aa
  V=0 if u>710 else 2*rho*np.sqrt(y/np.expm1(u));bound=2*rho*np.sqrt(aa/2);A+=V;B+=bound
  ck("arithmetic_origin_shared_layer_bound",V<=bound*(1+2e-15))
 ck("arithmetic_domination",A<=B)
if '--bad-variance' in sys.argv:ck("false_one_instead_of_two_variance",abs(4j/(1j-(-1j))-1)<1e-10)
if '--bad-anchor' in sys.argv:ck("false_shift_minimizer",d>np.log(3))
print(json.dumps({"status":"PASS","checks":sum(ct.values()),"categories":ct,"scope":"finite kernels, true diagnostic compressions, exact 41-adic layers; analytic theorems not inferred from numerics"},sort_keys=True))
