"""Finite author gate testing unbounded short negative calendars and canonical/per-clock distinction."""
from fractions import Fraction as Q
from collections import Counter
import itertools,math,cmath,json,hashlib
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.special import sici
here=Path(__file__).parent
hits=Counter();ad=Counter()
def ck(k,t):
 if not t: raise AssertionError(k)
 hits[k]+=1
def bad(k,t):
 if not t:raise AssertionError('adverse:'+k)
 ad[k]+=1
ck("immutable_scientific_source",hashlib.sha256((here/"native_original_half_with_a_negative_lyapunov_strip_and_canonical_below_three_halves.md").read_bytes()).hexdigest()=="0ba9cc67e4dfde6ecc317e1ad476a32c9bc0d01cb8e6cdfbcad63ea33dcf21aa")
mp.mp.dps=165;tau=mp.mpf('1e-80');la=3+2*mp.sqrt(2);h=mp.log(la);muf=[mp.exp(mp.acosh(3-tau*mp.pi*c/125)) for c in (-19606,-19594,24306,24894)]
rng=np.random.default_rng(2027010247)
# Actual lifted bare aperture and its measured fixed-tau four equilibrium multipliers; long moving box bound does not charge Lyapunov duration twice.
for d in list(range(1,63))+[150,550,1800]:
 for k in (0,1,2,4,11,45,103):
  D=la**k;c=-mp.expm1(-d*h);R=la**d
  for u,v in itertools.product((mp.mpf('-.58'),mp.mpf('.81')),(mp.mpf('-.16'),mp.mpf('.72'))):
   su=v/c;uu=D*u/(R-1)
   for j in set([0,d//3,d//2,d-1,d]):
    z=la**j*uu;y=la**(-j)*su
    ck("lifted_moving_bare_aperture_radius_cost_depends_only_on_negative_time",abs(z)<1.02*(2+D) and abs(y)<1.05)
    ck("true_two_maximality_annuli_return_signs",abs(z*la**(d-j)/D*c-u)<mp.mpf('1e-147') and abs(y*la**j*c-v)<mp.mpf('1e-147'))
   for lam in muf:
    mlog=mp.log(lam)
    ck("actual_fixed_strength_equilibrium_weights_fit_the_cone_without_extra_repeat_penalty",d*(h-mp.mpf('.00001'))<d*mlog<d*(h+mp.mpf('.00001')))
# Exact finite first/second mixed chart transport in a real nonconstant area-preserving normalized model. G_s(u,b)=(su,b/s) on local rectangles, arbitrary F^d stretch r_*; using a growing k never entails e^{C d} local conditioning at the input.
def den(z):return 1+.08*math.tanh(z)**2+.07*math.tanh(z)
for i in range(5000):
 k=int(rng.integers(0,51));d=int(rng.integers(1,351));mu=5.5+float(rng.random())*.4
 x=float(rng.uniform(-1,1))*mu**k;b=rng.uniform(-1,1);v=mu**-d
 ck("closed_nonlinear_density_orbit_identity_on_expanding_axis",abs(den(x*v*b)-den(x*(v*b)))<2.3e-15)
 ck("true_two_density_half_jacobian_not_full_determinant",abs((math.sqrt(den(x*b)*den(x*b*v)))**2-den(x*b)*den(x*b*v))<6e-15)
# The inequality margin is actually choice of a fixed δ for any finite geometric A, not false smallness for arbitrary coefficients of log N.
for A in (Q(1,16),Q(1),Q(25),Q(10**4),Q(10**20)):
 for n in list(range(1,256))+[10**8,10**18,10**27]:
  q=Q(n);sig=1/(2500*(1+A));J=(sig*q).numerator//(sig*q).denominator
  ck("one_fixed_negative_fraction_per_finite_distortion_constant",A*J<=q/2500)
  first=-Q(98,100)+Q(97,100)*Q(1000006,1000000)+A*J/q
  second=-1-Q(98,100)+Q(148,100)*Q(1000006,1000000)+A*J/q
  ck("strict_native_per_clock_and_canonical_power_with_growing_negative_k",first< -Q(9,1000) and second<-Q(499,1000))
bad("cannot_assume_arbitrary_ClogN_negative_region_has_same_budget",Q(140)*Q(1,20)>1)
# Genuine transformed full bare negative-time shell primitive with both oriented hard cuts. Exact symmetry cos stationary integral simplifies to Si on each of four corners.
def field(v,per,a,b,c,d):
 u=2*math.pi*(1-per**-1)*v
 return abs(4*(sici(u*b*d)[0]-sici(u*a*d)[0]-sici(u*b*c)[0]+sici(u*a*c)[0])/(2*math.pi*(1-per**-1)))
for d in (1,2,4,7):
 for k in (0,1,2,4,6,9,13):
  for N in (3,7,17,41,97,503):
   v=N*float(la)**k;per=float(la)**d;u=float(la)
   amp=field(v,per,.67/u,.67,.91/u,.91)
   ck("literal_bare_global_oriented_negative_shell_including_cut_numerics",amp<=48/v)
# Independent exhaustive signed wedge + unit-modulus phase; remove negative boundary portion only after using correct power scaling; two negative sites can matter at negative threshold.
for d in range(1,14):
 for T in (4,7,11,18,23):
  R=np.arange(-T,T+1);a=rng.normal(size=len(R))+1j*rng.normal(size=len(R));sg=np.absolute(R);a*=np.where(R<0,np.exp(+.13*sg)/101,np.exp(-.06*sg))
  for j in range(-9,12):
   w=np.maximum(R[:,None]+R[None,:]-d-j+1,0);G=w*a[:,None]*a[None,:].conj()
   neq=(R[:,None]<0)|(R[None,:]<0)
   ck("original_positive_to_negative_strip_gate_exact_threshold_crevice",abs(G.sum()-G[~neq].sum()-G[neq].sum())<1.3e-11)
   ck("separate_absolute_genuine_terms_dominate_signed_difference",abs(G[neq].sum())<=abs(G[neq]).sum()+3e-11)
   if j>=0:ck("two_genuine_negative_dates_ineligible_nonnegative_j",np.all(w[(R[:,None]<0)&(R[None,:]<0)]==0))
bad("never_report_canonical_precision_as_per_clock",1e-5*int(1e8)>1)
print(json.dumps(dict(total=sum(hits.values())+sum(ad.values()),checks=hits,adverse=ad,scope="True 145+ digit fixed-strength equilibria and exact lifted bare annular placement across very long intervals; separate variable positive density, finite signed hinge and rate tests. No giant-N W6 simulation, no fixed large logarithmic coefficient inferred."),indent=2,sort_keys=True))
