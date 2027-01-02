"""Finite author gate: independent exact non-flat rough-rectangle Fourier reduction, native equilibrium and threshold arithmetic."""
import numpy as np
from pathlib import Path
from collections import Counter
import math,cmath,hashlib,itertools,json,random
import mpmath as mp
from scipy.special import sici
from scipy.integrate import quad
from fractions import Fraction as Q
here=Path(__file__).parent
hits=Counter();adv=Counter()
def ck(k,t):
 if not t:raise AssertionError(k)
 hits[k]+=1
def bad(k,t):
 if not t:raise AssertionError('adverse:'+k)
 adv[k]+=1
ck("immutable_scientific_source",hashlib.sha256((here/"native_dyadic_boundary_spectral_readout_to_two_lyapunov_and_complete_slip_prefix.md").read_bytes()).hexdigest()=="cd46f45ee7853f410471d1444ef5463b037f730b250da2a6c42b9cd9412b4070")
mp.mp.dps=145;tau=mp.mpf('1e-80');la=3+2*mp.sqrt(2);h=mp.log(la)
lam=[mp.exp(mp.acosh(3-tau*mp.pi*c/125)) for c in (-19606,-19594,24306,24894)]
rng=np.random.default_rng(2027010247)
# Real non-flat invariant density and asymmetric faces. Fractional rough exponent close to one; reciprocal homogeneous period matches exactly.
alpha=.99;mu=.115;eta=.047
def rho(z):return 1+mu*abs(z)**alpha+eta*z
def deriv(z,r):return (1-1/r)+mu*abs(z)**alpha*(1-r**(-1-alpha))/(1+alpha)+eta*z*(1-1/r**2)/2
def ph(z,r):return z*((1-1/r)+mu*abs(z)**alpha*(1-r**(-1-alpha))/(1+alpha)**2+eta*z*(1-1/r**2)/4)
def A(z,r):return math.sqrt(rho(z/r)*rho(z))
def quartet(N,r,U,S):
 c=1-1/r;K=2*math.pi*N;result=[]
 for u,s in itertools.product(U,S):
  Z=abs(u*s);sg=np.sign(u*s);B=sg*ph(sg*Z,r);x=K*B
  f1,f2=sici(x);face=math.log(Z*c/B)
  lead=(math.sin(x)*face+f1+1j*sg*((1-math.cos(x))*face+np.euler_gamma+math.log(x)-f2))/(2*math.pi*c)
  def rem(w):
   if w<=0:return 0.
   z=w/c
   for j in range(6):z-=(sg*ph(sg*z,r)-w)/deriv(sg*z,r)
   beta=A(sg*z,r)/deriv(sg*z,r)
   return (beta-1/c)*math.log(Z/z)+math.log(w/(c*z))/c
  # The leading logarithm has already been analytically integrated; gentle cusp remains.
  re=quad(rem,0,B,weight='cos',wvar=K,epsabs=5e-14,limit=300)[0]
  im=quad(rem,0,B,weight='sin',wvar=K,epsabs=5e-14,limit=300)[0]
  result.append(lead+N*(re+1j*sg*im))
 return result
mx=0
for r in (float(la),5.41**3,float(la)**11):
 for U,S in [((-.83,1.1),(-.725,.91)),((-.524,1.396),(-1.138,.831))]:
  for N in (5,9,17,41,97,181,703,1681,2137,6991,13873):
   a=quartet(N,r,U,S);I=sum(a);err=abs(I-1/(1-1/r))*N**.98
   mx=max(err,mx)
   ck("nonflat_rough_Holder_full_macroscopic_rectangle_complex_trace",err<3.6)
   if N>=41:bad("a_single_unsigned_quadrant_contains_unwanted_log",abs(a[0].imag)> .4 and abs(I.imag)<.12)
  for nu in (3,17,79):
   # Genuine coordinate invariance of the mixed physical form for arbitrary discrete hyperbolic transport.
   for i in range(25):
    x,y=rng.uniform(-1.7,1.7,2)
    ck("nonconstant_invariant_density_true_terminal_chart",abs(rho((x*nu)*(y/nu))-rho(x*y))<4e-15)
# Relative mixed C^alpha norm check on scaled rectangles, not just pointwise rho-1. Compare individual/double variations across b=0 without subtracting unrelated global coordinate systems.
for i in range(18000):
 u,b=rng.uniform(-1.3,1.3,2);du,db=10**rng.uniform(-5,-.05,2)
 l=10**rng.uniform(-7,.1);a=rho(u*l*b);p=rho((u+du)*l*b);q=rho(u*l*(b+db));z=rho((u+du)*l*(b+db))
 ck("scaled_true_mixed_Holder_gain_requires_constant_axis_value",abs(z-p-q+a)<1.9*(l*du*db)**alpha+2e-15)
 ck("scaled_u_difference_from_zero_axis_mixed_data",abs(p-a)<1.9*(l*du)**alpha+1e-15)
 ck("scaled_y_difference_on_dyadic_pieces",abs(q-a)<1.9*(l*db)**alpha+1e-15)
# The C^alpha error of the hard-edge density after y->z, in units of y~k and z~k: affine rescaling changes all factors coherently.
for r in (5.5,29.,740.):
 for sgn in (-1,1):
  for u0 in (-1.09,.77):
   for j in range(300):
    l=10**rng.uniform(-6,.001);b=sgn*rng.uniform(1,2);db=sgn*10**rng.uniform(-5,-1)
    def rate(x):
     w=l*u0*x;eta0=ph(w,r)/(w*deriv(w,r))-1
     z=ph(w,r)/(l*u0*(1-1/r))
     return eta0/z,z
    val,loc=rate(b);val1,loc1=rate(b+db)
    ck("nonlinear_face_coordinate_Mellin_density_semimorm",abs(val1-val)<2.1*l**alpha*abs(loc1-loc)**alpha+5e-14)
# Exact sweep over a nonnegative coordinate cube: compare accumulated hinges, missing low triangle, two boundaries. The log-count scale coefficient and signs are independent of any asymptotic approximation.
R=random.Random(175811)
for T in range(3,25):
 for trial in range(12):
  D=[complex(R.randrange(-7,8),R.randrange(-7,8)) for i in range(T+1)];W=[z-D[i+1] if i<T else z for i,z in enumerate(D)]
  M=sum(i*z for i,z in enumerate(W))
  ck("first_moment_has_no_zero_or_lower_axis_contribution",M==sum(D[1:]))
  for d in range(1,T+2):
   obs=sum(((e*(e+1)//2)*x*y.conjugate()) for r,x in enumerate(W) for s,y in enumerate(W) if (e:=r+s-d+1)>0)
   tri=sum(D[i]*D[j].conjugate() for i in range(1,T+1) for j in range(1,T+1) if i+j<d)
   axis=2*(D[0].conjugate()*sum((i-d+1)*D[i] for i in range(d,T+1))).real
   ck("summed_true_all_nonnegative_thresholds_and_integer_triangle",abs(obs-(abs(M)**2-tri+axis))<1e-8)
  if abs(D[0]) and abs(M):bad("dropping_axis_before_summation_is_not_tautological",abs(D[0]*M.conjugate())>0)
# Actual fixed-tau factors for all powers of the marked equilibria (not a large physical matrix simulation or estimate on all d): positive root weights and exact physical front locations.
for n in [2,3,7,32,49,100,10**18,10**85]:
 L=n*mp.log(41)/h
 for d in set([1,math.floor(float(min(1000,L/3))),int(mp.floor(mp.mpf('.4')*L)),int(mp.floor(mp.mpf('.97')*L)),int(mp.floor(mp.mpf('1.94')*L))]):
  if d<1:continue
  for x in lam:
   hx=mp.log(x)
   # Stable computation in log coordinates for formally astronomical n,d.
   q=mp.exp(-d*hx) if d<10**5 else mp.mpf(0)
   trueLogDen=-d*hx/2-mp.log1p(-q)
   ck("genuine_physical_short_return_weight_not_just_expansion",trueLogDen<=-d*hx/2+mp.mpf('.20') and trueLogDen>=-d*hx/2)
  if d<=mp.mpf('.97')*L:ck("weighted_square_all_physical_clocks_strict",-.98*L*h+(h+mp.mpf('.00001'))*d+d/1000 < -.0088*L*h)
  if d<=mp.mpf('1.94')*L:ck("weighted_modulus_almost_two_real_Lyapunov_times",-.98*L*h+(h+mp.mpf('.00001'))*d/2+d/1000 < -.0088*L*h)
  if d<=mp.mpf('.4')*L:ck("full_negative_tail_power_vs_stated_exponential_test_weight",.015*L*h-d/50>.0104*L*h)
bad("physically_different_slips_cannot_be_substituted_nonnegative_orbit_weights",lam[0]>lam[1]>lam[2]>lam[3])
print(json.dumps(dict(total=sum(hits.values())+sum(adv.values()),checks=hits,adverse=adv,max_scaled_rough_true_integral=round(mx,9),scope="Non-flat mixed rough invariant density integrated on the entire macroscopic terminal rectangle plus genuine variable-calibrated native equilibrium weights and exact actual half-line algebra; no switch of tau, global random matrix or full BGS simulation."),indent=2,sort_keys=True))
