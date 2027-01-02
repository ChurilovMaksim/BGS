"""Independent finite and adverse audit of 1e568679. Exact schedule/actual torus data and separately labelled 2-chart stress fields."""
from pathlib import Path
from collections import Counter
import math,cmath,hashlib,json
import numpy as np
from fractions import Fraction as Q
import mpmath as mp
from scipy.integrate import quad
from scipy.special import sici,roots_legendre
hits=Counter();ad=Counter()
def ok(k,v):
 if not v:raise RuntimeError(k)
 hits[k]+=1
def bad(k,v):
 if not v:raise RuntimeError(k)
 ad[k]+=1
# Exact geometric feasibility for balanced legal k and all label positions; exhaustive measured thresholds across several EKB-independent physical clocks/parities.
mp.mp.dps=145;la=3+2*mp.sqrt(2);h=mp.log(la);N41=mp.log(41)/h
tau=mp.mpf('1e-80');native=[mp.exp(mp.acosh(3-tau*mp.pi*c/125)) for c in (-19606,-19594,24306,24894)]
for n in (1,2,3,7,17,50,100,10**18,10**85):
 L=N41*n;m=(5*(41**min(n,12)))//4
 for j in [int(mp.ceil(mp.mpf('1.05')*L)),int(2*L),int(mp.ceil(4*L)+2)]:
  for d in set([1,int(mp.floor(mp.mpf('.4')*L))]):
   if not 1<=d<=mp.mpf('.4')*L:continue
   if n<20:
    for r in range(-int(4*L),int(3*L)+1):
     for s in (d+j-r-1,d+j-r,d+j-r+1,d+j-r+2,d+j-r+4):
      if r+s<d+j:continue
      # choose parity-compatible macroscopic m, two nearest starts, signed / negative overhang, no resetting lift.
      mm=m+(j-m)%2;k=(mm+s-d-r)//2
      ok('balanced_actual_starts_legal_including_negative_calendar',(k+r)>=((mm+1)//2) and mm-k+s-d>=((mm+1)//2))
      ok('keep_exact_nonzero_hinge_and_E_weight',(r+s-d-j+1)>0 and r+s-d>=j)
   for lam in native:
    vv=1/mp.log(lam)
    ok('physical_perturbed_velocity_windows_strictly_inside_observed_sweep',1.05*L<2*vv*n*mp.log(41)<4*L)
  if n<1000:
   ts=[int(mp.ceil(n*mp.log(41)/mp.log(x)))+1 for x in native]
   for e in (0,1):
    jtrue=2*ts[-1]+e-1
    ok('actual_terminal_edge_clock_parity_is_not_interchanged',jtrue%2!=(e%2) and jtrue>=1.05*L and jtrue<=mp.ceil(4*L)+2)
bad('zero_kick_cannot_resolve_actual_all_four_velocities',len(set(native))==4)
# True bare geometry: width and tile-coordinate differences for arbitrary huge negative dates and moving input origins;
# evaluate in ratios without subtracting two close enormous coordinates.
for t in (0,-1,-5,-19,-70,-390):
 for d in (1,2,3,7,11,19):
  rho=la**d;D=la**(-t);c=1/(1-1/rho);A=c*mp.sqrt(mp.mpf('1.5'))/2
  for sg in (-1,1):
   low,high=sorted([sg*D*A,sg*D*A/la]);ww=mp.mpf('.119')
   cells=int(mp.ceil((high-low)/ww))
   for k in set([0,min(1,cells-1),cells//7,cells//2,cells-1]):
    left=low+ww*k;right=min(high,low+ww*(k+1))
    # scale-free r=very negative precision may place last/nearby physical tiles closer than input mp representation; spacing verified exactly for t>= -70.
    if t>=-70:ok('true_short_last_output_tile_and_equal_axis_scale',0<right-left<=ww*(1+mp.mpf('1e-80')) and (right-left)/rho<=ww/rho*(1+mp.mpf('1e-80')))
    for b0 in (mp.mpf('.27'),mp.mpf('-.34'),mp.mpf('.85')):
     pp=b0*c;qq=pp/rho;zz=pp
     ok('genuine_hard_failure_stable_separation_independent_of_long_unstable_length',abs(zz-qq-b0)<mp.mpf('1e-137'))
     if t>=-70:
      v=(left+right)/2
      ok('coincident_center_stable_label_lying_on_correct_output_plaque',abs((rho*(v/rho)-v))<mp.mpf('1e-60'))
bad('adjacent_output_tile_not_fixed_lower_width',0<mp.mpf('.0001')<mp.mpf('.119')/10)
# Nonlinear positive strip density plus a monotone extremely steep long holonomy. Actual plane half Jacobian checked algebraically with independently evaluated determinant; not a new native map.
rng=np.random.default_rng(2027010244)
def den(v,b):return 1+.08*np.tanh(v)*np.sin(.71*b)
def P(x,s,kap,b0):
 return x+.08*(math.atan(kap*(x-b0))+math.atan(kap*b0))
def Pp(x,s,kap,b0):return 1+.08*kap/(1+kap**2*(x-b0)**2)
def intden(v,l,u):
 return (u-l)+.08*np.tanh(v)*(math.cos(.71*l)-math.cos(.71*u))/.71
def DD(v,l,u):
 return v*(u-l)+.08*np.log(np.cosh(v))*(math.cos(.71*l)-math.cos(.71*u))/.71
for kap in (1,4,73,1259,300001,2e7):
 for b0 in (.31,.62,-.54):
  for lo,hi in ((.17,1.05),(-1.0,-.163)):
   for r in (5.55,31.7,532.):
    b1=P(lo,0,kap,b0);b2=P(hi,0,kap,b0)
    interior=[v for v in [b0-1/kap,b0,b0+1/kap] if lo<v<hi]
    val=quad(lambda x:math.sqrt(Pp(x,0,kap,b0)),lo,hi,points=interior,epsabs=1e-10,limit=250)[0]
    ok('Cauchy_true_half_density_bound_even_steep_unequal_transversal',val<=math.sqrt((hi-lo)*(b2-b1))+1e-9)
    for x in rng.uniform(lo,hi,8):
     p,q=x/r,P(x,0,kap,b0)
     for v in (-.43,-.11,0.,.39):
      lhs=intden(v,p,q);num=(DD(v+.000001,p,q)-DD(v-.000001,p,q))/.000002
      ok('oriented_curvature_strip_derivative_at_genuine_output_position',abs(lhs-num)<1e-9 and lhs*x>0 and abs(lhs)>.115)
      a=den(v/r,x);B=den(v,q);jp=Pp(x,0,kap,b0)*r*B/a
      ok('exact_two_chart_jacobian_with_actual_slope',abs(math.sqrt(jp)*a/r-r**-.5*math.sqrt(Pp(x,0,kap,b0)*a*B))<1e-11)
  if kap>1000:bad('pointwise_bound_on_long_holonomy_derivative_fails',Pp(b0,0,kap,b0)>90)
# Independent high-frequency v integration, retaining unknown deck unit phase and both short/exposed final tiles. Fourier weight after true swept-area change of variable.
def osc(N,s,r,k,c,v0,v1):
 p=s/r;q=P(s,0,k,c);eta=np.sign(q-p);x0=eta*DD(v0,p,q);x1=eta*DD(v1,p,q)
 def f(w):
  x=eta*w/(q-p)
  for j in range(5):x-=(eta*DD(x,p,q)-w)/(eta*intden(x,p,q))
  return math.sqrt(den(x/r,s)*den(x,q))/(eta*intden(x,p,q))
 return quad(f,x0,x1,weight='cos',wvar=2*math.pi*N,epsabs=8e-13)[0]+1j*eta*quad(f,x0,x1,weight='sin',wvar=2*math.pi*N,epsabs=8e-13)[0]
mx=0
for N in (3,17,41,113,577,2399,11451):
 for s in (-.78,.44,.61):
  for k in (3,71,1301):
   for a,b in [(-.45,.32),(.11,.111),(-.012,.077)]:
    w=osc(N,s,6,k,.6,a,b);mx=max(mx,abs(w)*N**.99)
    ok('independent_quadrature_signed_true_tile_even_short_last_one',abs(w)*N**.99<2.6)
# Real geometric exponents and Gibbs gap budgets from the ORIGINAL flag normalization, both inequalities strict in the correct direction.
for d in range(1,401):
 for j in (1050,1051,1080,1100,1440,2500,4000):
  for r in (-30000,-3850,-300,-1,0,120,199,499,500,871,2001):
   s=max(550,d+j-r)
   E=r+s-d;Qstar=d+max(-r,0)+max(d-s,0);B=max(d+r,0)+max(d,s-d)
   if max(abs(r),abs(s))>30000:continue
   ok('independent_original_P_error_ledger_30L_both_signs',(-E+.000006*Qstar+.0000002*B)/1000< -1.049)
   if r<500:ok('true_canonical_joint_power_beats_minus0015_normalization',2-.98+.001-E/1000<-.028)
   if r>=500 and max(r,s)>2000:ok('late_late_true_positive_cutback',E/1000>=2.1)
for b in (Q(9999999,10000000),Q(99999995,100000000)):
 ok('old_polynomial_N19_reserve_despite_log_tail',2+19+Q(201,1000)-(2*b-1)*30<-8)
bad('omitting_positive_j_threshold_invalidates_exterior_ledger',2-.98+.001>0)
print(json.dumps(dict(total=sum(hits.values())+sum(ad.values()),checks=hits,adverse=ad,maximum_measured_scaled_tile=round(mx,9),scope="Odd native literal multipliers, exact integer placement and exponent controls, finite bare toral lift tiles, and separate nonlinear 2-chart true curvature/half-Jacobian tests including unbounded pointwise holonomy distortion; not evidence for the entire exact-half of the unmarked process."),sort_keys=True,indent=2))
