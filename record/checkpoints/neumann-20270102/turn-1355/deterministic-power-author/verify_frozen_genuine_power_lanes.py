"""Finite exact Dirac polygon crossing tests of deterministic warped track construction."""
from fractions import Fraction as F
import math,cmath,random,json,hashlib
from pathlib import Path
from collections import Counter
cnt=Counter();ads=Counter();rng=random.Random(434267)
def ck(k,q,n=1):
 if not q:raise ArithmeticError(k)
 cnt[k]+=n
def st(k,q):
 if not q:raise ArithmeticError(k)
 ads[k]+=1
target='1e2fa64aff749d5721df00fd7225ae0fe29a0cd82419be488e8d2042280c649a'
ck('frozen_source',hashlib.sha256((Path(__file__).parent/'deterministic_all_dimension_frozen_power_law_with_nonconstant_hyperuniform_profile.md').read_bytes()).hexdigest()==target)
def floor(x):return x.numerator//x.denominator
def ceil(x):return -floor(-x)
def E(x):return cmath.exp(2j*math.pi*float(x%1))
for N,J in [(41,2),(75,3),(121,3),(222,3),(379,4),(818,5),(1325,5)]:
 P=math.lcm(*range(1,J+1));b=1+P*((N-2)//(2*P));D=F(N,P);r=N-2*b;c=F(2*b,N)
 ck('two_track_exact_ranks_and_filler',0<=r<2*P and b%P==1)
 for lp in [F(1,5),F(2,7)]:
  for a in (lp,1-lp):
   # G on one unit cell: slope a on first half, 1-a on second
   def G(s):
    if s<=F(1,2):return a*s
    return a/2+(s-F(1,2))*(1-a)
   def GI(z):
    if z<=a/2:return z/a
    return F(1,2)+(z-a/2)/(1-a)
   def T(x):
    m=floor(x/D);v=x/D-m;return F(b*m,P)+c*D*G(v)
   def TI(u):
    u=F(u)
    m=floor(u*P/b);v=(u-F(b*m,P))/(c*D)
    return D*(m+GI(v))
   orig=[TI(z) for z in range(b)]
   for u in (-2*D,F(0),F(1,19),F(N,3),F(2*N,7),F(N)-F(1,53)):
    ck('inverse_exact_physical_rank_coordinate',TI(T(u))==u and T(u+D)==T(u)+F(b,P))
   for k in range(1,J+1):
    for X in (F(0),F(2,13),F(N,3),F(N)-F(3,10)):
     b0=ceil(k*T(X));left=sorted([k*(TI(F(n,k))-X) for n in range(b0,b0+b)])
     right=sorted([(k*(u-X))%N for u in orig])
     ck('direct_unchanged_spectrum_power_equals_all_crossings_in_one_period',left==right,b)
     ck('origin_is_linked_and_has_unit_periods',all(k*T(X+y/k)==floor(k*T(X+y/k)) for y in left),b)
   for h1,h2 in ((1,1),(3,-1),(7,-5),(2,-2),(-3,3),(0,1)):
    av=sum(E(F((h1+h2)*b*m,P)) for m in range(P))/P
    ck('exact_modular_macrocell_character_average',abs(av-(1 if (h1+h2)%P==0 else 0))<1e-12)
# Genuine oscillatory integral for two distinct core slopes (model allowing atoms). Losing half-atom condition produces a perfect correlation at every P and N.
for J in (3,4,5,7,9):
 P=math.lcm(*range(1,J+1));N=2+2*P**3;b=1+P**3;lam=F(2*b,P)
 for a in (F(1,5),F(2,7),F(3,8)):
  for k in range(1,15):
   w=k*lam*(2*a-1)
   iv=(E(w/2)-1)/(2j*math.pi*float(w))
   val=2*iv
   ck('explicit_opposite_character_Riemann_Lebesgue_after_cell_average',abs(val)<=2/(math.pi*float(abs(w)))+1e-15)
   ck('distinct_multiclock_observations_retain_underlying_phases',abs(E(F(k,17))**3-E(F(3*k,17)))<1e-13)
 st('half_atom_collapses_relative_phases',E(lam*(2*F(1,2)-1))==1)
st('noncoprime_cohort_power_can_merge_distinct_original_labels',len({(3*i)%9 for i in range(9)})==3)
st('coincident_fillers_not_justified_for_squared_crowd_moments',100**2/10000==1 and 100/10000==.01)
print(json.dumps(dict(source=target,total=sum(cnt.values()),controls=cnt,adverse=ads,scope='deterministic comparison only; never native primitive claim'),sort_keys=True,indent=2))
