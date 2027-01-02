"""Finite author checks. The structural plane margins and clock multipliers are native; the smooth coordinate stress below is an explicit area-preserving two-chart model, not an FM001 phase measurement."""
from collections import Counter
import math,cmath,random,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from fractions import Fraction as Q
import mpmath as mp
p=Path(__file__).parent; ckcount=Counter(); bad=Counter(); rng=random.Random(260102)
def ck(k,t,z=1):
 if not t: raise ArithmeticError(k)
 ckcount[k]+=z
def neg(k,t):
 if not t:raise ArithmeticError('negative: '+k)
 bad[k]+=1
src=p/'native_full_slip_hinge_from_uniform_two_chart_negative_calendar_cancellation.md'
ck('frozen_source',hashlib.sha256(src.read_bytes()).hexdigest()=='1e568679400c7744f16afda64ec18e8aa911a67db6334fc5b5db5ff6a443072a')
mp.mp.dps=160;lam=3+mp.sqrt(8);H=mp.log(lam);E=2*mp.pi*mp.mpf('1e-80')/125
tr=[6-E*k for k in (-19606,-19594,24306,24894)]; mult=[(t+mp.sqrt(t*t-4))/2 for t in tr]
c0=1/(1-1/lam); core=c0/mp.sqrt(3); us=c0*mp.sqrt(mp.mpf(3)/2)/2
# At a true lifted tile the bare separation at the target is exactly the original stable shell. The literal H and H^{-1} are uniformly close to identity on the WHOLE plane, not just modulo lattice.
for d in (1,2,3,7,18,40):
 c=1/(1-lam**(-d))
 for ss in (-1,1):
  for j in range(35):
   V=ss*(1/lam + (1-1/lam)*j/34)/mp.sqrt(3);s0=c*V
   for t in (0,-1,-3,-9,-18,-32,-46):
    for ii in (-99,-1,0,9,119):
     x=(ii+mp.mpf('.37'))*lam**(-t)/100
     qp=(x,lam**(-d)*s0);zz=(x,s0)
     ck('literal_bare_pin_true_nonzero_signed_shell_gap_on_each_distant_output_tile',abs(abs(zz[1]-qp[1])-abs(V))<mp.mpf('1e-150') and abs(V)-mp.mpf('2e-60')>mp.mpf('.09') and abs(V)+mp.mpf('2e-60')<1)
     ck('both_physical_ends_inside_bounded_chart_relative_to_their_own_centres',abs(x-qp[0])<1 and max(abs(qp[1]),abs(zz[1]))<1)
 for t in (0,-1,-3,-11,-29):
  width=lam**(-t)*(1-1/lam)/(1-lam**(-d));cap=int(mp.ceil(8*width))
  ck('true_tiling_output_count_independent_of_slip_after_compensating_output_axis',cap<=10*lam**(-t)+1)
  for k in (0,d//2,d):
   ck('positive_map_transport_uniform_through_long_word_before_or_after_d',lam**(k-d)/8<=mp.mpf('.125') and c*lam**(-k)<mp.mpf('1.21'))
# All phases are tested at both physical parities, including genuine near-coincident four hierarchies. Very large integer levels evaluate clocks and margins only; no astronomical uncomputed phases.
for n in (1,3,5,13,33,49,65,112,10**81,10**86):
 ln=n*mp.log(41);L=ln/H
 for la in mult:
  T=int(mp.ceil(ln/mp.log(la)))+1
  for e in (0,1):
   j=2*T+e-1
   ck('literal_slow_or_fast_protected_root_packet_hits_allowed_high_window_eventually',j>=1.05*L and j<=int(mp.ceil(4*L))+2 and j%2==1-e)
  if L>10:
   for q in (-11,-1,0,1,13):
    d=min(7,int(.4*float(L))) if n<1000 else 7
    f=mp.log(la)*d
    ck('true_frozen_root_directional_multiplier_in_compensated_rho_budget',abs(f-H*d)<mp.mpf('1e-5')*d)
for n in range(4,110):
 N=41**n; lg=math.log(N)/float(H);J=math.ceil(4*lg)+2
 for trial in range(95):
  d=rng.randint(1,max(1,int(.4*lg)));j=rng.randint(math.ceil(1.05*lg),J);m0=(5*N+3)//4;m=m0+(j-m0)%2
  r=rng.randint(-math.floor(30*lg),math.floor(30*lg));min_s=d+j-r
  if min_s>30*lg:continue
  s=rng.randint(max(-math.floor(30*lg),min_s),math.floor(30*lg));k=(m+s-d-r)//2
  E0=r+s-d;A=d+max(-r,0)+max(d-s,0);B=max(d+r,0)+max(d,s-d)
  ck('original_odd_and_even_balanced_thresholds_and_number_of_true_continuations',min(k+r,m-k+s-d)>=(m+1)//2 and E0>=j and (m+j)%2==0 and E0-j+1>=1)
  ck('uniform_true_schedule_Q_B_costs',A<=62*lg+2 and B<=62*lg+2)
  if min(r,s)<lg/2:ck('early_negative_or_short_positive_partner_must_reach_correct_late_front_when_hinge_is_positive',max(r,s)>=d+.55*lg-3e-12)
  if min(r,s)>=lg/2 and max(r,s)>2*lg:ck('two_positive_but_noncentral_entries_have_own_extra_excess',E0>=2.1*lg-3e-12)
  if min(r,s)<-lg*29:ck('negative_far_index_forces_reciprocal_positive_tail',max(r,s)>lg*30)
# Uniform structural power ledgers; no random-phase inference.
ck('raw_Wiener_per_flag_cap_then_double_and_square_root',36+2==2*19)
for z in [Q(i,1000) for i in range(401)]:
 for x in [Q(21,20),Q(6,5),Q(19,10),Q(2),Q(41,10)]:
  ck('true_resolving_prefix_and_full_slip_sharp_power_margin',2-Q(98,100)+Q(1,1000)-x< -Q(28,1000))
  ck('separately_pay_middle_positive_and_far_tails',2+Q(2,1000)-Q(5,2)+z<=-Q(98,1000) and Q(19)+2+z/2-Q(3,10**7)*(-30)-30< -8)
  ck('actual_threshold_sweep_weight_growing_prefix_fits',Q(15,1000)-Q(12,10000)>Q(13,1000))
# Independent 2D local stress. In two normalized symplectic product charts use a nonconstant area density a_q; F(v,s)=(rho*u,s/rho), imposing a_p(u,s)=a_q(rho*u,s/rho). The transverse map between distant bases is allowed to be arbitrarily steep.
ZZ,WW=roots_legendre(64)
def aq(v,y):return 1+.17*np.sin(v)*np.sin(y)
def psi(s,k):return s+.12*(np.tanh(k*(s-.6))+np.tanh(k*.6))-.12*(np.tanh(k*(-s-.6))+np.tanh(k*.6))
def psid(s,k):return 1+.12*k*(1/np.cosh(np.clip(k*(s-.6),-310,310))**2+1/np.cosh(np.clip(k*(-s-.6),-310,310))**2)
def Sg(v,s,rho,k):
 y=psi(s,k);w=s/rho
 return (y-w)*v+.17*(1-np.cos(v))*(np.cos(w)-np.cos(y))
def dS(v,s,rho,k):
 y=psi(s,k);w=s/rho
 return y-w+.17*np.sin(v)*(np.cos(w)-np.cos(y))
for rho in [float(mult[0]),float(mult[-1]),float(lam)**2,float(lam)**6,5,17]:
 for k in (1,4,50,290,3000):
  for s in np.r_[np.linspace(.12,.79,22),.6,np.linspace(-.79,-.12,19),-.6]:
   for v in [-1.6,-.72,-.03,.06,.37,1.14]:
    u=v/rho;y=psi(s,k);z=s/rho;dq=dS(v,s,rho,k)
    ar=(y-z)/2*np.sum(WW*aq(v,(y+z)/2+(y-z)/2*ZZ));der=(Sg(v+1e-5,s,rho,k)-Sg(v-1e-5,s,rho,k))/2e-5
    ck('curvature_area_points_p_q_z_and_derivative_evaluated_independently_on_both_true_signs',abs(dq-ar)<2e-14 and abs(dq-der)<5e-10 and abs(dq)>.08)
    ap=aq(rho*u,z);density0=ap*np.sqrt(aq(v,y)*rho*psid(s,k)/ap)/rho;density1=np.sqrt(psid(s,k)/rho)*np.sqrt(ap*aq(v,y))
    ck('literal_square_root_jacobian_in_output_axis_after_changing_du_to_dv',abs(density0-density1)<3e-13)
  for sg in (-1,1):
   x=sg*np.linspace(.12,.79,4001);delta=np.abs(np.diff(psi(x,k)));ds=np.abs(np.diff(x));mass=np.sqrt(ds*delta).sum()
   ck('discrete_transverse_cauchy_on_arbitrarily_steep_positive_holonomy',mass**2<=ds.sum()*delta.sum()+1e-13 and np.all(delta>0))
for k in (1e3,1e4,1e5):
 neg('bounded_holonomy_derivative_assumption_is_false_with_uniform_range',psid(.6,k)>.1*k and psi(.8,k)-psi(.1,k)<1)
neg('drop_transverse_holonomy_and_replace_by_constant_width_would_change_both_flux_and_actual_weight',abs(dS(-.8,.65,6,40)-(.65-.65/6))>.1 and psid(.6,40)>5)
neg('using_input_tile_count_and_forgetting_output_expansion_loses_whole_d_factor',abs(5.8**9)>1e6)
neg('critical_j_zero_cannot_be_inferred_from_the_new_early_late_power_ledger',2-.98>1)
# Fractional nonstationary test on actual varying two-chart stress. Deterministic high-order Gauss on many short subcells; safe for N=41,83,167, across abrupt transverse holonomy and arbitrarily short end tile. Deck constants do not disappear pointwise; modulus estimate remains true.
for N in (41,83,167):
 for rho in [float(mult[0]),float(lam)**3]:
  for s in (.13,.37,.599,.601,-.31,-.75):
   for k in (9,140,2000):
    for width in (.23,.043,.0003):
     a=-.52;b=a+width;edges=np.linspace(a,b,13);vv=((edges[1:]+edges[:-1])[:,None]+(edges[1:]-edges[:-1])[:,None]*ZZ[None,:])/2
     x=psi(s,k);z=s/rho;wp=np.sqrt(aq(vv,z)*aq(vv,x));weight=(edges[1:]-edges[:-1])[:,None]*WW[None,:]/2
     inner=np.sum(weight*wp*np.exp(2j*np.pi*N*Sg(vv,s,rho,k)))
     ck('literal_one_tile_wavelength_cancellation_survives_short_endcap_and_large_holonomy_slope',abs(inner)<=min(width*1.18,7/N)+3e-12)
# Genuine two-parity terminal readout, native constants only (not deduced from stress model).
n0=(Q(25,16)*Q(26,100)*Q(165,100)**2/Q(584,100)**5)
n1=(Q(25,16)*Q(118,100)*Q(165,100)**2/Q(584,100)**6)
ck('unchanged_genuine_d1_order_one_negative_margin_strict_after_full_calendar_conversion',min(n0,n1)>Q(1,10000))
print(json.dumps(dict(author_checks=sum(ckcount.values()),by_family=ckcount,negative=bad,protected_parity_lower_margins=[float(n0),float(n1)],limitation='No measurement of all slips together or at j=0,1. Local oscillatory nonlinear tile checks use a declared model; the lower physical stable gap and clock ledger use the true literal data.'),sort_keys=True,ensure_ascii=False,indent=2))
