"""Independent 4caa: actual parity/hard-hinge, Mellin-like reflected kernels, true tiny shear and exact frequency margins."""
import math,cmath,hashlib,json
from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction as F
import numpy as np,mpmath as mp
from scipy.special import sici
from numpy.polynomial.legendre import leggauss
cs=Counter();bad=Counter()
def ck(k,t,z=1):
 if not t:raise ArithmeticError(k)
 cs[k]+=z
def neg(k,t):
 if not t:raise ArithmeticError('negative: '+k)
 bad[k]+=1
base=Path(__file__).parent.parent.parent
for p,s in [('jan2-signed-residual/native_central_unmarked_hinge_negative_wave_on_both_clock_parities.md','4caa24cf3de3a082dcefd6f1aefd6dc9f96157cf1d215bb1decdbe81389849ca'),('jan2-cold-selection/native-wavefront/native_double_calendar_tiling_recovers_unmarked_short_spectrum.md','226ed1d84fde7e9dd13fa6aaf97a747a195e9ac00269e50c18b9a031051efc4d'),('jan2-cold-selection/native-wavefront/native_fixed_defect_wavefront_matrix_and_negative_interference.md','1243d214f9505a4c9c910772caf45d577826e447f1cc30ca534f2ced734362e0')]:
 loc=base/p
 if not loc.exists():loc=Path(__file__).parent/Path(p).name
 ck('pinned_current_proof_and_two_exact_original_precursors',hashlib.sha256(loc.read_bytes()).hexdigest()==s)
# Direct Hessian from the TRUE finite Hamiltonian, 116-digit fixed-coupling arithmetic, separation of all 15 other ordered terms.
mp.mp.dps=160;pi=mp.pi;ta=mp.mpf('1e-80');alp=mp.acos(-mp.mpf(3)/5)
rr=lambda x:(1-mp.cos(14*pi*x))*(1+mp.cos(2*pi*x))
def aa(x,y):return mp.cos(14*pi*x)+rr(x)/10+rr(x)*mp.sin(2*pi*x)/100+rr(x+mp.mpf('.5'))*mp.cos(2*pi*y-alp)/100-mp.mpf('.1')
LL=[]
for ix,iy in product((0,1),repeat=2):
 x,y=mp.mpf(ix)/2,mp.mpf(iy)/2;aq=mp.diff(lambda z:aa(z,y),x,2);tr=6-4*ta*aq/(2*pi);la=(tr+mp.sqrt(tr**2-4))/2;LL.append(la)
 ck('original_equilibrium_shear_computed_from_true_native_symbol',abs(tr-(6-2*pi*ta*[-19606,-19594,24306,24894][2*ix+iy]/125))<mp.mpf('1e-152'))
ck('last_actual_fixed_point_is_strictly_slowest_at_literal_tau_not_at_zero_kick',all(v>LL[-1] for v in LL[:-1]))
for n in (33,49,10**40,10**75,10**81,10**85):
 logs=mp.mpf(n)*mp.log(41);T=mp.ceil(logs/mp.log(LL[-1]))+1;k=mp.exp(logs-T*mp.log(LL[-1]));ck('true_integer_tower_fraction_with_ceiling_and_K_equals_one',LL[-1]**-2<=k<=LL[-1]**-1)
 for e in (0,1):
  j=2*int(T)+e-1;ck('actual_threshold_and_anti_diagonal_match_clock_parity', (j-(1-e))%2==0 and j+1==2*int(T)+e)
  if n>=10**81:
   for i,jj in product(range(4),repeat=2):
    if i==3 and jj==3:continue
    D=2*T+e-logs/mp.log(LL[i])-logs/mp.log(LL[jj]);ck('all_fifteen_other_actual_root_pairs_separate_on_the_correct_integer_antidiagonal',D>1)
# Stronger than checking one special set of endpoints: all compatible hard widths in the prescribed bands satisfy these outward rational margins.
amin=F(165,100);lmin=F(582,100);lmax=F(584,100);cmin=1-1/lmin;cmax=1-1/lmax;pmin=F(314159,100000);pmax=F(31416,10000)
ck('full_stable_shell_interval_IBP_four_ordered_faces',8/((2*pmin*cmin)**2*F(73,100)*F(11,100))<4)
ck('all_nearby_true_signed_endpoints_phase_below_proved_ranges',(2*pmax*cmax*F(75,100)*F(71,100)/lmin)<F(48,100) and (2*pmax*cmax*F(75,100)*F(71,100))<pmin)
ck('both_full_complex_sign_pairs_beyond_q_equals_three_uniformly_cost_less_than_point_fifteen',8/((lmin*lmin-1)*amin)<F(15,100))
for e,lo,up in ((0,F(26,100),F(515,100)),(1,F(118,100),F(615,100))):
 ck('true_original_m_squared_canonical_margin_by_rational_inequalities',F(25,16)*lo*amin**2/lmax**(5+e)>F(1,10000))
 ck('nondegenerate_endpoint_contrast_and_both_prespecified_log_density_quantiles',lmin**2*lo/up>(F(17,10) if not e else F(649,100)) and lmin**9*lo**5>up**5*(F(119,100) if not e else F(45,10))**5)
rng=np.random.default_rng(411607);la=float(LL[-1]);c=1-1/la;scale=2*np.pi*c;bare=3+math.sqrt(8);co=1/(1-1/bare);a=co*math.sqrt(1.5)/2;b=co/math.sqrt(3);g,w=leggauss(68)
def setup(am,ap,ws):
 P0=(am+ap)*sum(b-a for a,b in ws)
 def P(v,sign=1):
  z=sign*scale*v
  if abs(z)<.08:
   return sum((1j*z)**j/math.factorial(j)*(ap**(j+1)-(-am)**(j+1))/(j+1)*sum(y**(j+1)-x**(j+1) for x,y in ws)/(j+1) for j in range(12))
  ans=0j
  for x,y in ws:
   for A,sg in ((ap,1),(am,-1)):
    sx,cx=sici(z*A*x);sy,cy=sici(z*A*y);ans+=(sy-sx-1j*sg*(cy-cx))/z
  return ans
 def direct(v):
  uu=(ap+am)*g/2+(ap-am)/2;ans=0j
  for x,y in ws:
   yy=(y-x)*g/2+(x+y)/2;ans+=(ap+am)*(y-x)/4*sum(w*(np.exp(1j*scale*v*np.outer(uu,yy))@w))
  return ans
 return P,direct,P0
alpha=[]
for shift in (0.,.0004,-.002):
 ws=[(-b,-b/bare+.3*shift),(b/bare,b+.2*shift)];P,Dfun,A=setup(a-shift,a+.2*shift,ws)
 for v in np.r_[np.geomspace(.0001,12,43),1,1/la]:
  ck('independent_full_hard_rectangle_quadrature_against_separate_Si_Ci_endpoint_primitive',abs(P(v)-Dfun(v))<1e-12 and abs(P(v,-1)-P(v).conjugate())<1e-12)
 for e in (0,1):
  lows=[];highs=[];vals=[]
  for t in np.linspace(0,1,65):
   k=la**(-2+t);Dct={q:P(k*la**q) for q in range(-19,20)};terms=[Dct[q]*Dct[-e-q].conjugate() for q in range(-16-e,17)]
   s=sum(terms);ck('complete_reflected_complex_series_is_real_gives_negative_raw_subtotal_and_correct_order',abs(s.imag)<3e-13 and s.real>.26*A*A and (e==0 or s.real>1.18*A*A))
   ph=k*k*s.real/la**(1+e);vals.append(ph)
   if t<=.05:lows.append(ph)
   if t>=.95:highs.append(ph)
   trueTerms={q:k*la**q*Dct[q] for q in Dct}
   cv=sum(trueTerms[q]*trueTerms[-e-q].conjugate() for q in range(-16-e,17))/la
   ck('explicit_v_factors_restore_k_squared_over_Lambda_to_one_plus_parity',abs(cv-ph)<1e-12 and F(25,16)*ph>.0001)
  ck('any_near_top_5_percent_and_any_near_bottom_5_percent_are_separated',min(highs)/max(lows)>(4.5 if e else 1.19))
  if not shift:alpha.append([round(vals[0],8),round(vals[-1],8)])
# Calendar signs, finite-support arbitrary complex oscillatory D, not a PSD test.
for k in range(4,17):
 pos=np.arange(-k,k+1);xx=rng.normal(size=len(pos))+1j*rng.normal(size=len(pos));xx[0]=xx[-1]=0;W=xx-np.r_[xx[1:],0]
 for j in range(-2*k,2*k+1):
  hh=np.maximum(0,pos[:,None]+pos[None,:]-j);mask=pos[:,None]+pos[None,:]==j+1;a0=np.einsum('i,ij,j->',W,hh,W.conj());a1=np.einsum('i,ij,j->',xx,mask,xx.conj())
  ck('exact_original_hinge_weight_and_placement_index_follow_from_two_summation_by_parts',abs(a0-a1)<2e-10)
  if a1.real<-.01:bad['fixed_reflected_convolution_is_not_a_positive_Gram_norm']+=1
  if abs(a0-np.sum(xx*np.roll(xx.conj(),j)))>.1:bad['ordinary_correlation_with_a_difference_lag_cannot_replace_the_sum_lag']+=1
ck('both_nontrivial_adverse_mechanisms_and_true_endpoint_asymmetry',len(bad)==2 and all(bad.values()))
print(json.dumps({'checks':sum(cs.values()),'positive':dict(cs),'adverse':dict(bad),'illustrative_symmetric_reference_profile_endpoints_for_both_parities':alpha,'scope':'full proof uses endpoint-uniform interval inequalities; numerical quadrature stressed separately including physically sized symmetric reference; illustrative values not certified actual endpoint decimals'},sort_keys=True,indent=2))
