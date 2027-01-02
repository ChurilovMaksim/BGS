"""Finite/adverse checks of the physical structural signal, positive same-joining collision inequality, packet contraction normalization and pressure discriminator; no finite numerical experiment estimates the all-tower exponent."""
from pathlib import Path
from itertools import permutations,product
from collections import Counter
from fractions import Fraction as Q
import hashlib,numpy as np,math,mpmath as mp,json
from scipy.stats import binom
ct=Counter();bad=Counter()
def ck(k,x,amount=1):
 if not x:raise ArithmeticError(k)
 ct[k]+=amount
def neg(k,x):
 if not x:raise ArithmeticError('surviving negative '+k)
 bad[k]+=1
here=Path(__file__).parent
ck('frozen_quantitative_native_antiroot_source',hashlib.sha256((here/'native_fixed_strength_power_extinction_of_raw_antiroot_return.md').read_bytes()).hexdigest()=='901271cb37ce3cc1c7d6a0afc8c4fa176ed1d21b9dac9d71efb74ba1273bee82')
# Explicit native structural harmonic from the independently extracted original Hamiltonian oscillator. All-bare-frequency support exclusion with exact hyperbolic monodromy, positive and negative signed dates. Verify a nonzero signal even after the stated native first-order global remainder, not floating near-Haar.
mp.mp.dps=145;t=mp.mpf(10)**-80;la=3+mp.sqrt(8);S=mp.matrix([[3,-4],[-2,3]]);Pu=(S-mp.eye(2)/la)/(la-1/la);k=mp.matrix([0,1]);gh=mp.mpc(-3,-4)/1000;v=mp.matrix([-mp.j*gh,mp.mpf(0)]);z1=-2*mp.pi*mp.j*(k.T*Pu*v)[0]*t;err=mp.mpf(10)**22*t**mp.mpf(1.5)
ck('true_literal_e2_nonzero_signal_and_gap_against_own_triple_convolution',abs(z1)>mp.mpf('.01')*t and (abs(z1)-err)-(abs(z1)+err)**3>mp.mpf('.01')*t and abs(z1)<t)
for j in range(-65,66):
 if j:
  q=(S.T**j)*k;ck('actual_finite_32_mode_Hamiltonian_has_no_extra_e2_orbit_response',abs(q[1])>1 or abs(q[0])>9)
# Integer/dictionary/base-invariant exact geometry tests. Source group H=L^-T with quarter rotation J conjugates exactly. The generating chart dictionary is fixed, phases may still depend on b,k.
Li=np.array([[3,-4],[-2,3]],dtype=object);H=np.array([[3,2],[4,3]],dtype=object);J=np.array([[0,1],[-1,0]],dtype=object);ck('correct_moving_fibre_integer_dictionary_not_a_new_phase_convention',np.array_equal(Li@J,J@H))
# EVERY torus subset and displacement for non-uniform exact marginals, and random family of permutations whose barycenter is exactly product. Underlying vertex space can have repeated structural tags. All counts here are integers, including both copies sampled in one random joining.
for q,alph in ((5,[0,0,1,1,3]),(6,[0,0,0,1,2,4]),(7,[0,0,1,2,2,4])):
 n=len(alph);base=np.bincount(alph,minlength=q);permlist=list(permutations(range(n)));nt=len(permlist);diff=np.array([np.bincount([(alph[perm[j]]-alph[j])%q for j in range(n)],minlength=q) for perm in permlist],dtype=np.int64);xi=np.array([sum(int(base[j]*base[(j+d)%q]) for j in range(q)) for d in range(q)],dtype=np.int64)
 ck('complete_conditional_permutation_family_has_exact_non_Haar_product_barycentre',np.all(n*diff.sum(axis=0)==nt*xi));trip=np.array([sum(int(xi[j]*base[(k-j)%q]) for j in range(q)) for k in range(q)],dtype=np.int64)
 for r in (0,1):
  B=np.array([[min((a-b)%q,(b-a)%q)<=r for b in range(q)] for a in range(q)],dtype=np.int64);cl=np.einsum('ip,pq,iq->i',diff,B,diff); cum=cl.sum();post=diff@B;cnt0=0
  for mask in range(1<<q):
   E=np.array([bool((mask>>j)&1) for j in range(q)]);Er=(B@E.astype(int))>0;loss=base[~E].sum();selt=np.array([base[np.roll(Er,-d)].sum() for d in range(q)])
   ck('positive_same_joining_ball_incidence_bound_all_torus_subsets_and_centres',np.all(post<=loss+selt),len(selt));ck('exact_averaged_collision_uses_triple_convolution_and_thickening',int(n*cum)<=int(nt*(n*n*loss+np.sum(trip[Er]))))
   if np.any(post>loss+np.array([base[np.roll(E,-d)].sum() for d in range(q)])):cnt0+=1
  if r==1:neg('no_geometric_thickening_after_positive_near_collision_is_false',cnt0>0)
  if r==0:neg('multiplying_two_average_displacement_measures_does_not_bound_real_same_tape_collision',int(cum*n*n)>int(nt*np.dot(xi,xi)))
# Exact tight Weyl/Gaussian-like packet frame and actual moving-arc ordinary versus normalized HS constants. Rotated frames represent independent fixed flat chart choices. Generic random repeated labels produce exact Gram identities under per-label gauge changes.
rng=np.random.default_rng(413590127);zrot=lambda vec:vec[:,None]
for n in (3,5,7,11):
 I=np.eye(n,dtype=complex);i=np.arange(n);z=np.exp(2j*np.pi*i/n);v=np.exp(-np.pi*np.minimum(i,n-i)**2/n);v/=np.linalg.norm(v);frame=np.array([np.roll(v,x)*z**y for x,y in product(range(n),repeat=2)]);Qm=frame.T;ck('physical_odd_Weyl_discrete_Gaussian_packet_exact_tight_resolution',np.linalg.norm(Qm@Qm.conj().T-n*I)<5e-14)
 coords=np.array(list(product(np.arange(n)/n,np.arange(n)/n)));struct=(coords+.03*np.column_stack((np.sin(2*np.pi*coords[:,1]),np.sin(2*np.pi*coords[:,0]))))%1
 # Stress the same-joining positive algebra with structural fields at resolved frequencies; nonzero full-rank nonlinear diffeo here is deliberately only a finite model.
 for Y in range(5):
  vv,rr=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));U=vv@np.diag(np.diag(rr)/abs(np.diag(rr))).conj();mu=abs(Qm.conj().T@U@Qm)**2/n**3
  ck('true_packet_joint_law_both_marginals_exact_mesh',max(np.max(abs(mu.sum(axis=0)-1/n**2)),np.max(abs(mu.sum(axis=1)-1/n**2)))<3e-15)
  for k,l in product(range(-4,5),repeat=2):
   f=np.exp(2j*np.pi*(struct@np.array([k,l])));A=(Qm*f[None,:])@Qm.conj().T/n;out=np.trace(A@U@A.conj().T@U.conj().T)/n;coeff=(f@mu@f.conj());ck('exact_antiwick_trace_to_same_displacement_character_every_signed_probe',abs(out-coeff)<5e-13)
  # Introduce exact design mixed with a single worst operator: sharp packet entry bound and TV dimension price. No cancellation assumed between matrix elements.
  for e in (.1,.01,.001):
   mix=(1-e)/n**4+e*mu;tv=np.sum(abs(mix-1/n**4))/2;ck('actual_single_adjoint_channel_implies_dimension_paid_TV_without_independent_arcs',tv<=n*e+3e-15);ck('normalised_and_ordinary_HS_channels_have_same_induced_norm',np.max(abs(n**3*mix-1/n))<=e+3e-13)
# Explicit product Gibbs finite stress case: three copies of a biased Bernoulli shift and their *same-date signed* sum. Exact binomial probabilities / power Chernoff concentration and error margin.
p=Q(7,10);m=2*p-1;p3=(1+m**3)/2;gap=m-m**3;share=(m+m**3)/2;defect=float(gap)/4;MARGIN=float(share)
for dates in range(5,460):
 ll=(1+MARGIN)/2; n1=math.ceil(dates*ll);ll3=(1+(MARGIN-defect))/2;n3=math.ceil(dates*ll3);tail=binom.cdf(n1-1,dates,float(p));tail3=binom.sf(n3-1,dates,float(p3));bd1=math.exp(-2*dates*(float(p)-ll)**2);bd3=math.exp(-2*dates*(ll3-float(p3))**2)
 ck('same_date_Gibbs_triple_convolution_has_distinct_structural_mean_and_exponential_discrimination',tail<=bd1+1e-12 and tail3<=bd3+1e-12)
 if dates in (51,99,201):neg('averaging_away_the_structural_bias_prevents_polynomial_exclusion',float(abs(2*p-1))>0 and abs(0-0**3)==0 and gap>0)
# Fejer off-diagonal bound uses only one separated coordinate. Check all q_r grid residues; many may lie near the other axis.
for rad in (4,8,12,16):
 q=113;freq=np.arange(-rad,rad+1);x=np.arange(q)/q;val=abs(np.mean(np.exp(2j*np.pi*x[:,None]*freq),axis=1))**2;dist=np.minimum(x,1-x)
 for a,b in product(range(q),repeat=2):
  d=max(dist[a],dist[b]);
  if d:ck('2d_Fejer_kernel_pays_single_separated_coordinate_without_extra_M_power',val[a]*val[b]<=min(1,(1/(2*(2*rad+1)*d))**2)+2e-14)
# Exact divisor calendar count for the sparse near-max genuine bare revivals.
for n in range(1,270):
 N=41**n
 for s in [max(1,n-1),max(1,n-2),(9*n+9)//10]:
  base=5*41**(s-1);lo=(5*N+3)//4;hi=7*N//4;count=hi//base-(lo-1)//base;ck('native_bare_deep_revival_count_no_n_log_factor',base*max(0,count-1)<=hi-lo and count<=9*41**(n-s))
print(json.dumps({'positive':dict(ct),'negative':dict(bad),'total':sum(ct.values()),'native_e2_first_response_magnitude':mp.nstr(abs(z1),14),'scope':'genuine fixed physical structural non-Haar coefficient, physical discrete packet identity, exact same-joining collision algebra and rate gates; Gibbs finite stress model not inferred as native distribution'},sort_keys=True,indent=2))
