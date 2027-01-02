"""Finite counterexample/conditioning checks for the causal whitening theorem. No native large-N conclusion from the fixtures."""
import math,json
from collections import Counter
import numpy as np
from scipy.signal import lfilter
C=Counter();M={}
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def peak(k,v):M[k]=max(float(abs(v)),M.get(k,0.))
rng=np.random.default_rng(10851)
for p,r,b0 in ((.33,.75,1.),(-.36,.61,.41),(.68,-.6,1.3),(-.49,-.27,.79)):
 # Per-frequency phase arbitrary (potentially nontrivial) on actual finite vectors; only temporal inner products are prescribed.
 imp=np.r_[1.,np.zeros(400)]
 a=lfilter([1,-r],[b0,p*b0],imp)
 b=lfilter([b0,b0*p],[1,-r],imp)
 delta=np.convolve(a,b)[:200];ck('absolute_inverse_filter_impulse',max(abs(delta[:100]-imp[:100]))<2e-14)
 n0=4096;xi=np.exp(2j*np.pi*np.arange(n0)/n0);B0=b0*(1+p*xi)/(1-r*xi);ss=abs(B0)**2
 ell=np.fft.fft(np.log(ss))/n0
 ck('geometric_mean_not_minimum_or_arithmetic_mean',abs(math.exp(ell[0].real)-b0*b0)<4e-15 and min(ss)<b0*b0<max(ss))
 xp=np.arange(1,121)
 for K in (8,27,83,115):
  recovered=np.exp(-ell[0]/2-(xi[:,None]**xp[:K])@ell[1:K+1])
  err=max(abs(recovered*B0-1));peak('long_frequency_factor_error',err if K>=83 else 0)
  ck('direct_analytic_outer_coeff_reconstruction',err<14*.81**K+9e-14)
 for q in (57,93,151):
  z=np.exp(1j*(2*np.pi*np.arange(q)/q+.097));B=b0*(1+p/z)/(1-r/z)
  reph=np.exp(2j*np.pi*rng.random(q)); e=1e-8
  # Nonstationary deterministic Gram perturbation of exactly known uniform returning orbit.
  kappa=np.exp(2j*np.pi*rng.uniform(size=q));aeta=np.exp(2j*np.pi*rng.uniform(size=q))
  def y(t,noisy):return reph*(B*z**t+noisy*e*aeta*kappa**t)/math.sqrt(q)
  def get(t,aa,hh):return sum(u*y(t-j,hh) for j,u in enumerate(aa))
  for t in (0,-13,28):
   for hh in (0,1):
    Z=np.array([get(t-j,a[:102],hh) for j in range(13)]);gram=Z.conj()@Z.T
    res=np.linalg.norm(gram-np.eye(13),2);peak('noisy_panel_operator',res)
    ck('all_moving_panels_whitened_even_nonstationary',res<1e-6 if hh else res<3e-13)
    for lag in (1,3,7,12):
     T=np.array([y(t-j,hh) for j in range(1,lag+1)]).T;cur=y(t,hh)
     gam=np.linalg.lstsq(T,cur,rcond=None)[0];root=cur-T@gam
     risk=np.vdot(root,root).real; diff=abs(risk-b0*b0)
     ck('geometric_innovation_uniform_finite_panel',diff<5*abs(p)**(2*lag)+2e-7)
     ck('actual_best_coefficients_close_to_fixed_truncation',np.linalg.norm(gam+a[1:lag+1]/a[0])<7*abs(p)**lag+1e-6)
     cand=cur-T@(-a[1:lag+1]/a[0]);step=cand-root
     ck('normal_projection_residual_identity',abs(np.vdot(cand,cand).real-risk-np.vdot(step,step).real)<4e-14)
    # Complete cyclic history can predict EXACTLY rather than having the asserted short-lag innovation.
   ck('infinite_past_predictor_counterexample',np.linalg.norm(y(t,0)-np.exp(1j*.097*q)*y(t-q,0))<9e-13)
  for j in range(40):
   l=rng.uniform(-np.pi,np.pi);h=rng.uniform(0,2*np.pi); ii=(np.mod(np.angle(z)-l,2*np.pi)<=h);Aw=np.polynomial.polynomial.polyval(1/z,a[:101])
   ck('exact_spectral_reweight_uniform_at_atomic_resolution',abs(sum(np.abs(Aw[ii]*B[ii])**2)/q-h/(2*np.pi))<1.001/q)
# Nonminimal all-pass choice gives identical boundary modulus but inverse pole inside the disk.
for r in (.19,.42,.71):
 z=np.exp(2j*np.pi*np.arange(91)/91);bad=(z-r)/(1-r*z)
 ck('boundary_flatness_alone_not_enough',max(abs(abs(bad)-1))<5e-14)
 inv=lfilter([1.,-r],[-r,1],np.r_[1.,np.zeros(37)])
 ck('nonminimum_phase_inverse_taps_diverge',abs(inv[-1])>100)
print(json.dumps({'total':sum(C.values()),'counters':dict(sorted(C.items())),'maxima':M,'scope':'finite deterministic Gram and minimum-phase tests and long-lag adverse examples, not unheated BGS'},sort_keys=True,indent=2))

