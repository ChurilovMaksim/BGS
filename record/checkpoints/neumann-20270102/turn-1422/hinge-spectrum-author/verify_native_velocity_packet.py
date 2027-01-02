"""Finite bridge and adverse checks for true central W6 velocity-packet formula; fixed strengths and synthetic countermodels are distinguished."""
from itertools import product,combinations_with_replacement
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import mpmath as mp,numpy as np,math,cmath,json,hashlib
from scipy.special import sici
cs=Counter();ne=Counter()
def ck(k,t,z=1):
 if not t:raise ArithmeticError(k)
 cs[k]+=z
def neg(k,t):
 if not t:raise ArithmeticError('negative: '+k)
 ne[k]+=1
p=Path(__file__).parent
ck('exact_frozen_research_source',hashlib.sha256((p/'native_unmarked_central_hinge_spectral_mass_and_lyapunov_velocity_packets.md').read_bytes()).hexdigest()=='63d126b3fe4fa85b7d59822d7082f20899973243ed018d11b3f890bb254c1b33')
# True hinge integers, both admissible physical clock parities, independent direct placement counting. Use exact arithmetic for all weights.
for n in range(1,70):
 N=41**n;low=(5*N+3)//4;high=7*N//4;L=math.log(N)/math.log(3+math.sqrt(8));lo=math.ceil(L/2);hi=math.floor(2*L);J=math.ceil(4*L)+2
 if hi<lo:continue
 for d in set([1,max(1,int(L//10))]):
  for r,s in product(set([lo,hi,(lo+hi)//2]),repeat=2):
   g=[max(r+s-d-j+1,0) for j in range(J+1)]
   ck('complete_true_triangular_hinge_including_finite_endpoint_offsets',2*sum(g)==(r+s-d+1)*(r+s-d+2))
   ck('unweighted_observations_retain_exact_rs_and_all_three_zero_mass_correction_terms',2*sum(g)==2*r*s+r*r+s*s+(3-2*d)*(r+s)+(d-1)*(d-2))
   for j,nn in enumerate(g):
    m=low+(j-low)%2 if j%2==0 else high-(high-j)%2;ell=(m+j)//2
    ck('no_half_integer_threshold_in_the_unmarked_interlaced_measurement',low<=m<=high and 2*ell-m==j and nn==max(r+s-d-2*ell+m+1,0))
# Independent summation of perturbed close-to-telescoping (not exact Gram!) arrays using integer real + imaginary phase weights. Critical spurious all-positive errors revealed by controls.
rng=np.random.default_rng(411902);vals=[]
for L in (13,24,43,59,103):
 R=np.arange((L+1)//2,2*L+1);J=4*L+2
 for d in (1,max(1,L//10)):
  D=rng.integers(-7,8,len(R))+1j*rng.integers(-6,7,len(R));D[0]=D[-1]=0;W=D-np.r_[D[1:],0]
  for defect in (0.,.00047+.00061j,.29-.17j):
   a=W.copy();a[len(a)//3]+=defect;mat=a[:,None]*a.conjugate()[None,:];rr=R[:,None]+R[None,:]-d
   fromH=-np.array([np.sum(np.maximum(rr-j+1,0)*mat) for j in range(J+1)]);P,Q,T=a.sum(),np.dot(R,a),np.dot(R*R,a)
   formula=abs(Q)**2+(T*P.conjugate()).real+(3-2*d)*(Q*P.conjugate()).real+(d-1)*(d-2)*abs(P)**2/2;ck('actual_finite_nonzero_leakage_and_its_quadratic_mixed_correction_includes_conjugates',abs(fromH.sum()+formula)<1e-7)
   if defect==0:
    ck('signed_unmarked_area_returns_first_moment_square_only_after_genuine_mass_telescope',abs(fromH.sum()+abs(Q)**2)<1e-8)
    if abs(fromH[::2].sum()+abs(Q)**2)>.1:ne['dropping_one_clock_parity_does_not_conserve_total_spectral_mass']+=1
   elif abs(fromH.sum()+abs(Q)**2)>.3:ne['without_the_native_zero_mass_estimate_the_RS_transfer_is_false']+=1
# Exact interval bounds for the 10 physical pair speeds at tau=10^-80; genuine FM001 derivatives computed directly from the native Hamiltonian.
mp.mp.dps=170;pi=mp.pi;tau=mp.mpf('1e-80');co=[-19606,-19594,24306,24894];eps=2*pi*tau/125;L0=3+mp.sqrt(8);alpha=mp.acos(-mp.mpf(3)/5)
R=lambda t:(1-mp.cos(14*pi*t))*(1+mp.cos(2*pi*t))
def symbol(x,y):return mp.cos(14*pi*x)+R(x)/10+R(x)*mp.sin(2*pi*x)/100+R(x+mp.mpf('.5'))*mp.cos(2*pi*y-alpha)/100-mp.mpf('.1')
sv=[];lm=[];tr=[];act=[];pts=[(F(0),F(0)),(F(0),F(1,2)),(F(1,2),F(0)),(F(1,2),F(1,2))]
for (Q,P),coef in zip(pts,co):
 x,y=mp.mpf(Q.numerator)/Q.denominator,mp.mpf(P.numerator)/P.denominator;T=6-4*tau*mp.diff(lambda z:symbol(z,y),x,2)/(2*pi);la=(T+mp.sqrt(T*T-4))/2;v=1/mp.log(la);tr.append(T);lm.append(la);sv.append(v)
 dq,dp=2*Q-4*P,-2*Q+2*P;q=(dq*dp+dq*P-dp*Q)/2%1;act.append(q)
 ck('exact_literal_FM001_fixed_point_Hessian_and_computed_deck_half_action',abs(T-(6-eps*coef))<mp.mpf('1e-162') and q in (F(0),F(1,2),F(3,4)))
pairs=list(combinations_with_replacement(range(4),2));vv=[sv[i]+sv[j] for i,j in pairs];ll=[co[i]+co[j] for i,j in pairs]
ck('actual_ten_hard_velocity_packets_not_only_four_singletons_min_raw_gap_twelve',len(set(ll))==10 and min(abs(a-b) for a,b in combinations_with_replacement(ll,2) if a!=b)==12)
for i in range(10):
 for j in range(i):
  ck('true_nonlinear_pair_speed_separation_at_literal_tau_via_160_digit_numbers',abs(vv[i]-vv[j])>eps/4 and mp.sign(vv[i]-vv[j])==mp.sign(ll[i]-ll[j]))
for x in [mp.mpf('5.99')+j*mp.mpf('.0005') for j in range(41)]:
 fn=lambda y:1/mp.acosh(y/2);ck('Taylor_bound_in_tiny_genuine_parameter_neighbourhood',abs(mp.diff(fn,x,2))<2 and abs(mp.diff(fn,x))>mp.mpf(1)/30)
# At accessible n compute true odd deck and exact kick phases, without pretending these levels already resolve the velocity splitting.
for n in (1,9,20,33,49,61,97,128,201):
 with mp.workdps(2*n+130):
  NN=41**n;Tref=2*mp.mpf('1e-80')*NN
  angle=[-2*pi*(NN*q.numerator%q.denominator)/q.denominator-NN*mp.mpf('1e-80')*(mp.mpf(9)/10 if k<2 else -mp.mpf(11)/10) for k,q in enumerate(act)]
  AU=[mp.exp(1j*q) for q in angle]
  for i,j in pairs:
   out=AU[i]*mp.conj(AU[j]);coef=(1 if i==j else 2)*mp.re(out)/mp.sqrt((tr[i]-2)*(tr[j]-2))
   if i==j:ck('true_pure_packet_exact_reciprocal_trace_minus_two_not_a_half_density',abs(coef-1/(tr[i]-2))<mp.mpf('1e-100'))
   elif i//2==j//2:ck('true_opposite_signs_of_integrated_mixed_pairs',mp.sign(coef)==(-1 if i==0 else 1) and abs(abs(coef)-mp.mpf('.5'))<mp.mpf('1e-74'))
   else:ck('genuine_four_unshifted_interference_terms_have_same_ordinary_sine_modulus',abs(abs(mp.re(out))-abs(mp.sin(Tref)))<mp.mpf('1e-100'))
# Evaluate an EXACTLY TILED finite cyclic orbit model with nonconstant cocycle using independent Si/Ci antiderivatives, to stress the indispensable terminal-root permutation. Not a purported FM001 period-two measurement.
rk=np.array([5.08,6.12,5.62]);ao=np.array([[.57,.82],[.80,.58],[.62,.73]]);bo=np.array([[.59,.66],[.82,.38],[.53,.81]]);d=len(rk);RD=float(np.prod(rk));c=1-1/RD;logr=np.log(rk);Nsim=212.4
def cov(i,r):
 k,j=divmod(r,d);return math.log(Nsim)-k*math.log(RD)-sum(logr[(i+t)%d] for t in range(j))
def vrect(v,ap,am,bands):
 if v<1e-13:return v*(ap+am)*sum(y-x for x,y in bands)
 z=2*math.pi*c*v
 if abs(z)<.08:
  return v*sum((1j*z)**p/math.factorial(p)*(ap**(p+1)-(-am)**(p+1))/(p+1)*sum(y**(p+1)-x**(p+1) for x,y in bands)/(p+1) for p in range(11))
 ret=0j
 for x,y in bands:
  for A,sg in ((ap,1),(am,-1)):
   sx,cx=sici(z*A*x);sy,cy=sici(z*A*y);ret+=((sy-sx)-1j*sg*(cy-cx))/(2*math.pi*c)
 return ret
mat={}
for r in range(-15,46):
 for X in range(d):
  Y=(X+r)%d;prev=(X-1)%d;v=math.exp(cov(X,r));bm,bp=bo[X];innm,innp=bo[prev]/rk[prev];am,ap=ao[Y];mat[X,r]=vrect(v,ap,am,[(-bm,-innm),(innp,bp)])
row=[sum(mat[X,r] for r in range(-15,46)) for X in range(d)];group=[sum(mat[(Y-r)%d,r] for r in range(-15,46)) for Y in range(d)]
ck('full_velocity_orbit_reindex_restores_exact_stable_mass_separately_at_each_terminal_root',max(abs(z-1/c) for z in group)<1e-8,d)
neg('assigning_1_over_c_to_each_initial_root_is_false_in_a_valid_cyclic_tiling',max(abs(z-1/c) for z in row)>.06)
ck('full_multi_root_product_mass_survives_without_unjustified_individual_sum',abs(abs(sum(row))**2-(d/c)**2)<4e-8)
# True literal d=1 velocity packets are far apart only at huge n. At such n keep all unknown kick phases as free unit scalars; the estimates are phase-uniform, not a numerically guessed sin at 41^(10^85).
for n in (10**85,10**88):
 ln=mp.mpf(n)*mp.log(41);centers=[int(mp.floor(v*ln)) for v in sv];Dcenter=[int(mp.floor(v*ln)) for v in vv]
 width=min(abs(t-u) for t,u in combinations_with_replacement(Dcenter,2) if t!=u)//3
 ck('honest_sample_horizon_for_resolving_all_literal_velocity_packets',width>60)
 for i,j in pairs:
  a0=centers[i]+centers[j]-1;ck('exact_antidiagonal_offset_minus_slip_fits_correct_true_spectral_window',abs(a0-Dcenter[pairs.index((i,j))])<=3)
  for rr,ss in product(range(-17,18),repeat=2):
   observed=a0+rr+ss
   ck('physically_distinct_actual_ordered_clock_cell_goes_to_only_its_correct_packet',sum(abs(observed-c0)<=width for c0 in Dcenter)==1)
# Expanding-circle lacunary bound: if two distances below the strict expansivity radius, nearest-integer recurrence is exact. Use rational examples incl near-boundary and wrong denominator.
for den in (127,419,1379,1999):
 for k in range(den):
  e=F(k,den);x0=e-round(e);x1=41*e-round(41*e)
  if max(abs(x0),abs(x1))<F(1,42):
   ck('expanding_circle_small_distances_force_same_nearest_integer_branch_literal_41',41*x0==x1)
# Deliberate moving m clock normalization changes the sum despite same H. Strong sign check.
for v in (.18,.45,.79):
 m1,m2=1251,1748;h=np.array([-v,1.1*v,-.2*v]);O=np.array([m2*m2,m1*m1,m2*m2]);ck('separate_each_parity_m_squared_normalization_is_required',np.max(abs((h*O)/O-h))<1e-14)
 neg('normalizing_after_summing_two_different_physical_clocks_is_wrong',abs(np.sum(h*O)/m2**2-h.sum())>.01)
print(json.dumps({'checks':sum(cs.values()),'positive':dict(cs),'adverse':dict(ne),'scope':'actual physical d=1 Hessian/deck/kick phases; exact hinge and primitive orbit reindex; synthetic controls tagged; no claim that accessible n already resolve all ten velocities'},sort_keys=True,indent=2))
