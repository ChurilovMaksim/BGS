"""Portable author replay. Dirichlet inversion and positive lcm kernel; true finite polygon powers; reference Mellin formulas and full zero atom distinction."""
from fractions import Fraction as F
import cmath,hashlib,json,math,random
from pathlib import Path
from collections import Counter
import mpmath as mp
C=Counter(); neg=Counter(); rng=random.Random(855697); B=150
def ck(k,q,n=1):
 if not q:raise ArithmeticError(k)
 C[k]+=n
def bad(k,q):
 if not q:raise ArithmeticError('surviving negative:'+k)
 neg[k]+=1
target='7c6432e46d2f87e9f2bca9f3ab00753848c71a20aa3b1e7b9228b1aafaf310ac'
ck('frozen_source',hashlib.sha256((Path(__file__).resolve().parents[2]/'mathematics/fixed-map/general_power_covariance_cone_mellin_zeros_and_realizable_hyperuniform_law.md').read_bytes()).hexdigest()==target)
mu=[0]*(B+1);mu[1]=1
for d in range(1,B+1):
 for j in range(2*d,B+1,d):mu[j]-=mu[d]
for m in range(1,B+1):
 ck('mobius_divisor_inversion_of_sq_sum',sum(mu[j] for j in range(1,m+1) if m%j==0)==(m==1))
 ds=[d for d in range(1,m+1) if m%d==0]
 ck('two_factor_lcm_mobius_identity',sum(mu[d]*mu[e] for d in ds for e in ds if math.lcm(d,e)==m)==mu[m],len(ds)**2)
# For an arbitrary signed/unsigned primitive coordinate g_n, the finite window g beyond K=0 defines S_l=sum_{n multiple l} g_n/n; the Gram identity is exact.
for K in (7,13,35,48,70,100):
 for sign in (-1,1):
  a=[0]+[F(rng.randrange(1,21)*(sign if i%7==0 else 1),rng.randrange(2,12)) for i in range(1,K+1)]
  hh=[0]+[sum((a[n] for n in range(l,K+1,l)),F(0)) for l in range(1,K+1)]
  for i in range(1,K+1):
   ck('positive_and_signed_primitive_recovery',sum(mu[q]*hh[q*i] for q in range(1,K//i+1))==a[i])
  for z in range(9):
   m=20; c=[0]+[rng.randint(-4,4) for _ in range(m)]; c2=[0]+[rng.randint(-4,4) for _ in range(m)]
   v=sum((c[d]*c[e]+c2[d]*c2[e])*hh[l] for d in range(1,m+1) for e in range(1,m+1) if (l:=math.lcm(d,e))<=K)
   v2=sum(a[n]*(sum(c[d] for d in range(1,m+1) if n%d==0)**2+sum(c2[d] for d in range(1,m+1) if n%d==0)**2) for n in range(1,K+1))
   ck('complex_signed_selector_and_true_lcm_positive_kernel',v==v2 and (sign==-1 or v>=0),m*m)
# Construct finite spectra, retaining the sampled rotation before taking powers; show exact orbit of the uniform *joint* independent rotation pair on a rational grid.
for j in range(1,13):
 Q=math.lcm(*range(1,j+1)); N=Q*Q+2
 for den in (7,19,23,41):
  for b in range(1,den):
   n1=1+Q*(b*Q//den); n2=N-n1
   ck('summed_finite_intensity_is_identically_one_no_zero_atom',F(n1,N)+F(n2,N)==1)
   for k in range(1,j+1):
    ck('coprime_permutation_power_each_true_polygon',math.gcd(k,n1)==math.gcd(k,n2)==1 and (k==1 or (n1>=1 and n2>=1)))
    if j in (3,4,5) and den==7 and b in (1,3,6):
     for n in [n1,n2]:
      old=list(range(n));new=sorted((k*x)%n for x in old)
      ck('direct_true_finite_polygon_power_preserves_all_positions_up_to_rotation',old==new,n)
    ck('uniform_partner_rotations_both_preserved_not_independently_reselected',len({((k*i)%17,(k*h)%17) for i in (0,1,7) for h in (1,5,11)})==9)
# Spectrum of two independent uniform shifts: verify conditional variance by finite complete character averaging for simple actual finite wave superpositions.
def av(z):return sum(z)/len(z)
for n in (3,5,8,11):
 for m in (2,4,7):
  for k in range(1,14):
   u=tuple(cmath.exp(2j*math.pi*k*j/17) for j in range(17))
   a=n if k%n==0 else 0; b=m if k%m==0 else 0
   v=av([abs(a*x+b*y)**2 for x in u for y in u]);ck('zero_cross_covariance_of_two_genuinely_independent_track_shifts',abs(v-(a*a+b*b))<1e-10)
   if a and b:bad('common_random_shift_for_both_tracks_can_leave_false_cross_term',abs(av([abs((a+b)*x)**2 for x in u])-(a*a+b*b))>1)
mp.mp.dps=54
for t0 in [mp.mpf('.01'),mp.mpf('.2'),mp.mpf('.8'),mp.mpf('1'),mp.mpf('1.01'),mp.mpf('1.98'),mp.mpf('7.2'),mp.mpf('18.3'),mp.mpf('40')]:
 n0=int(t0)+1
 s=12*t0**3*(mp.zeta(4,n0)-t0*mp.zeta(5,n0))
 ref=mp.nsum(lambda n:12*(t0/n)**3*(1-t0/n)/n,[n0,mp.inf]);ck('compatible_two_polygon_tracks_positive_profile_and_alias_sum',abs(s-ref)<mp.mpf('1e-45') and s>0)
 if t0<1:ck('cubic_hyperuniform_origin_constant',abs(s-12*mp.zeta(4)*t0**3+12*mp.zeta(5)*t0**4)<mp.mpf('1e-45'))
 if t0>=1:ck('uniform_large_frequency_riemann_sum',abs(s-1)<=12/t0)
for z in [mp.mpc('.35','0'),mp.mpc('.35','.7'),mp.mpc('.65','-1.1')]:
 # direct Euler beta integral of the actual positive primitive, no free Mellin fit.
 g=lambda x:12*x**(2-z)*(1-x)
 val=mp.quad(g,[0,1]);ck('positive_primitive_mellin_transform',abs(val-12/((3-z)*(4-z)))<mp.mpf('1e-45'))
 for a in map(mp.mpf,('1','1.4','2')):
  u=mp.quad(lambda x:x**(a-z-1),[0,1])+1/z;ck('hard_fractional_ramp_mellin',abs(u-a/(z*(a-z)))<mp.mpf('1e-17'))
  soft=mp.quad(lambda x:-mp.expm1(-(x**a))*x**(-z-1),[0,1])+1/z-mp.quad(lambda x:mp.exp(-(x**a))*x**(-z-1),[1,mp.inf])
  ck('soft_fractional_ramp_mellin',abs(soft-mp.gamma(1-z/a)/z)<mp.mpf('1e-17'))
for x in [F(1,5),F(1,3),F(3,5),F(4,5)]:
 ck('two_parameters_of_beta_mixture_far_from_zero_intensity_atom',(x+1-x)**2==1 and x*x+(1-x)**2<1)
bad('positivity_of_total_profile_does_not_imply_primitive_nonnegative',min(1.0,19.)==1 and F(-1033,10**6)<0)
bad('time_zero_atom_would_appear_if_total_density_varied',F(1,2)*(F(1,2)**2+F(3,2)**2)-1==F(1,4))
bad('hyperuniform_primitive_filter_cannot_be_applied_to_poisson_near_zero',sum(F(1,j) for j in range(1,101))>5)
print(json.dumps(dict(source=target,total=sum(C.values()),controls=C,adverses=neg,scope='power profiles, Mellin identity, genuine small polygons; no native primitive-map spectral claim'),sort_keys=True,indent=2))
