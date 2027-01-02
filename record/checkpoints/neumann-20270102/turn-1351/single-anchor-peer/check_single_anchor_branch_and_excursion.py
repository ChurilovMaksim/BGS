"""Independent native multiplier/finite kick, exact displayed endpoint, and signed-front stress; no direct gigantic-N W6 simulation."""
import hashlib, json, math, cmath, random
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import mpmath as mp
C=Counter(); ng=Counter()
def ck(k,v,nn=1):
 if not v:raise ArithmeticError(k)
 C[k]+=nn
def bad(k,v):
 if not v:raise ArithmeticError('surviving negative:'+k)
 ng[k]+=1
root=Path(__file__).parent.parent.parent
files={'jan2-signed-residual/native_fixed_coupling_single_anchor_planck_front_and_unmarked_excursion.md':'cad0fb98e0447e322bcc190f7fd95576d1fc9b39ceb1e0b13b5359001f47de2f','jan2-signed-residual/native_fixed_coupling_single_anchor_planck_front_and_unmarked_excursion_quantified.md':'bdfc585e619d27e21cb57fbc163a28e9bd2414e3da63d94f5ee17cfbaac851cd','jan2-native-seam/root_fixed_point_multipliers.md':'09fac7ff35e3732b7d4ca592d505123d8690ff4d17c7c5164506137d1b62ba5f'}
for n,sha in files.items():
 path=root/n
 if path.exists():ck('unchanged_physical_inputs',hashlib.sha256(path.read_bytes()).hexdigest()==sha)
p1,p2=(root/n for n in list(files)[:2])
if p1.exists() and p2.exists():ck('additive_version_preserves_entire_main_proof',p2.read_bytes().startswith(p1.read_bytes()))
mp.mp.dps=165;tau=mp.mpf('1e-80');p=mp.pi;la=3+mp.sqrt(8)
r=lambda x:(1-mp.cos(14*p*x))*(1+mp.cos(2*p*x))
g=lambda q,v:mp.cos(14*p*q)+r(q)/10+r(q)*mp.sin(2*p*q)/100+r(q+mp.mpf('.5'))*(-3*mp.cos(2*p*v)+4*mp.sin(2*p*v))/500-mp.mpf('.1')
LL=[]
for q in (mp.mpf(0),mp.mpf('.5')):
 for y in (mp.mpf(0),mp.mpf('.5')):
  gqq=mp.diff(lambda z:g(z,y),q,2); gpq=mp.diff(lambda z:mp.diff(lambda zz:g(z,zz),y),q);gpp=mp.diff(lambda z:g(q,z),y,2)
  ck('true_equilibrium_nilpotent_hessian',abs(gpq)<1e-145 and abs(gpp)<1e-145)
  L=mp.matrix([[3,-4],[-2,3]]); h=mp.matrix([[1,0],[tau*gqq/(2*p),1]]); M=h*L
  ev,_=mp.eig(M);Lam=max(ev);LL.append(Lam)
  c=round(125*gqq/p**2);ck('native_hessian_from_fm001_then_physical_two_by_two_eigenvalue',abs(c-125*gqq/p**2)<1e-140 and abs(Lam+1/Lam-(6-(2*p*tau/125)*c))<1e-150)
ck('unique_native_minimum_for_actual_strength',LL[3]<LL[2]<LL[1] and LL[3]<LL[0])
la0=LL[3];H=mp.log(la0); rr=mp.log(41)/H
for n in list(range(1,151))+[10**22,10**70,10**78,10**80,10**84]:
 for shift in (-2,0,1,4):
  t=int(mp.ceil(n*rr))+shift;v=mp.exp(n*mp.log(41)-t*H)
  ck('native_log_schedule_bounds_from_two_independent_log_expressions',la0**(-shift-1)<=v<=la0**(-shift) and abs(v/la0**(mp.frac(n*rr)-1-shift)-1)<1e-71)
  if t>0:
   for l in LL[:3]:
    ratio=mp.exp((H-mp.log(l))*t)
    ck('true_single_physical_multiplier_survival_for_positive_t',0<ratio<1)
    if n==10**84:ck('practical_onset_must_not_be_confused_with_small_n',ratio<mp.mpf('1e-1000'))
    if n==41:ck('separation_not_already_macroscopic_at_small_level',ratio>mp.mpf('.9999999'))
c=1/(1-1/la);a=c*mp.sqrt(mp.mpf(3)/2)/2;b=c/mp.sqrt(3); al=a/la; bl=b/la
area=4*(a-al)*(b-bl);ck('four_true_bare_sign_boxes_area_not_one_quadrant',abs(area-mp.sqrt(2))<mp.mpf('1e-160'))
def jsi(v):
 K=2*p*(1-1/la0)*v
 return 4*(mp.si(K*a*b)-mp.si(K*al*b)-mp.si(K*a*bl)+mp.si(K*al*bl))/K
nodes,weights=mp.gauss_quadrature(10,'legendre')
def quadrature(v):
 K=2*p*(1-1/la0)*v;res=mp.mpf(0)
 for i in range(len(nodes)):
  x=(a+al+(a-al)*nodes[i])/2
  for j in range(len(nodes)):
   y=(b+bl+(b-bl)*nodes[j])/2;res+=weights[i]*weights[j]*mp.cos(K*x*y)
 return (a-al)*(b-bl)*res
v0=la0**-2;v1=1/la0
for h in range(31):
 v=v0+(v1-v0)*h/30;l=jsi(v);rrq=quadrature(v);ck('sine_integral_difference_vs_direct_two_dimensional_nodes',abs(l-rrq)<mp.mpf('1e-32'),100)
 der=mp.diff(jsi,v);ck('native_phase_monotone_endpoint_profile',abs(l)>v*abs(der))
lo=v0**2*jsi(v0)**2/la0;hi=v1**2*jsi(v1)**2/la0
ck('independent_full_endpoint_floors_and_canonical_placements',mp.mpf('.0002970567426437')<lo<mp.mpf('.0002970567426439') and mp.mpf('.0097636495189237')<hi<mp.mpf('.0097636495189239') and lo*25/16>mp.mpf('.00045'))
bad('bare_multiplier_substitution_fails_at_true_late_levels',mp.exp((mp.log(la0)-mp.log(la))*10**84)<mp.mpf('1e-1000'))
bad('discarding_period_one_factor_changes_endpoints',abs(jsi(v1)-jsi(v1/(1-1/la0)))>.002)
bad('single_quadrant_wrong_by_four',abs(jsi(v1)/4-jsi(v1))>1)
# A true signed once-counted *model* front with any complex profile: exact rational transforms at real e^t>1 by summing exact hinges, then Fourier inversion with odd d. No assumption of exact same signs in the native raw coefficients is made.
for d in range(1,6):
 for ker in [(2,-1,0),(-2,3,-1),(1,3,-2),(0,1,0)]:
  rv=(-1,0,1)
  def u(n):return -sum(max(r+s-d-n+1,0)*b*c0 for r,b in zip(rv,ker) for s,c0 in zip(rv,ker))
  for tbase in (Q(6,5),Q(5,3),Q(9,7),Q(7,3)):
   sm=sum(Q(-u(n))*tbase**n for n in range(-400,20))*(1-1/tbase)**2
   ex=tbase**(-d)*sum(tbase**r*b for r,b in zip(rv,ker))**2
   ck('positive_real_detector_all_parities_with_signed_thresholds',abs(sm-ex)<Q(1,10**26))
   D=31
   for r in rv:
    # undo anti-periodic half-carrier for every individual component
    nt=int(rv.index(r)); val=sum(cmath.exp(2j*math.pi*(d/2-r)*j/D)*sum(b*float(tbase)**(s-d/2)*cmath.exp(2j*math.pi*(s-d/2)*j/D) for s,b in zip(rv,ker)) for j in range(D))/D
    ck('per_component_shift_including_odd_d_anti_periodic_sign',abs(val-ker[nt]*float(tbase)**(r-d/2))<1e-13)
bon=lambda n:-sum(max(r+s-1-n+1,0)*b*c0 for r,b in [(0,2),(1,-1)] for s,c0 in [(0,2),(1,-1)])
bad('unmarked_exact_half_threshold_can_have_opposite_sign',bon(0)>0 and min(bon(i) for i in range(-7,7))<0)
print(json.dumps(dict(total=sum(C.values()),controls=C,adverses=ng,lo=mp.nstr(lo,28),hi=mp.nstr(hi,28),source=list(files.values())[:2],scope='quantified constrained W6 response and separate unmarked moving-threshold excursion; no exact-half/cold-Sine claim'),sort_keys=True,indent=2))
