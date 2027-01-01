from pathlib import Path
from fractions import Fraction as Q
import hashlib,math,random,itertools,json
from collections import Counter
ROOT=Path(__file__).resolve().parents[2];C=Counter();r=random.Random(137674)
def ck(k,v,n=1):
 if not v:raise ArithmeticError(k)
 C[k]+=n
for nm,sha in [('native_partial_permutation_free_gap_phase_law.md','d78ee9adbcd9f61451e729e24870f05ebebd66fab20f5000705e89fa1d22c8df'),('native_mesoscopic_full_record_wiener_budget_and_phase_columns.md','fe16e2a2039af0bd7a53f8515ca6a768a60367e5b80c83858c7f6ae19cdf55c2'),('native_thermodynamic_macro_column_and_near_thirds_overbooking.md','dffe53ed4e5e8290731dba4efba5489b53a2b8c7692b41ba80decc52c6a7ae61')]:ck('exact_source_gate',hashlib.sha256((ROOT/'neumann_20270101/native_noncommon/hard'/nm).read_bytes()).hexdigest()==sha)
for K in (2,3,4,5,8,24,41,82,123,164,1681,3362):
 neg=0
 phase=lambda a,b,j:a*(2*j+b)%(2*K)
 for t in range(1500):
  a,b,c,d,rr,ss=(r.randrange(-8,9) for _ in range(6));j=r.randrange(K)
  ck('true_Zak_ordinary_half_composition',(phase(a,b,j)+phase(c,d,(j+b)%K)-phase(a+c,b+d,j)-c*b+a*d)%(2*K)==0)
  ck('comb_integer_relift_parity',(phase(a+K*rr,b+K*ss,j)-phase(a,b,j)-K*(a*ss+b*rr+K*rr*ss))%(2*K)==0)
  A=3*rr-4*ss;B=-2*rr+3*ss
  ck('literal_L_preserves_level_K_deck_quadratic',(-1)**((K*A*B)%2)==(-1)**((K*rr*ss)%2))
  if not K%2 and a*b%2: ck('even_ordinary_reduced_residue_cannot_replace_half',phase(a,b,j)%2==1);neg+=1
 if K%2==0:ck('even_physical_cases_nontrivial',neg>100)
W=(3,4)
for m in range(5,11):
 bits=list(itertools.product((0,1),repeat=m))
 def wt(x):return math.prod(W[j] for j in x)
 for ii in range(3):
  S=sorted(r.sample(range(m),2+ii));Y=r.sample(range(m),len(S));g=m-len(S)
  grouped=Counter()
  for x in bits:grouped[tuple(x[i] for i in S)]+=wt(x)
  Z=0
  for y in bits:
   val=grouped[tuple(y[j] for j in Y)]
   ck('free_word_conditional_mass_on_every_actual_target',val==7**g*math.prod(W[y[j]] for j in Y))
   Z+=wt(y)*val
  ck('genuine_two_temperature_not_independent_uniform',Z==7**(2*g)*25**len(S))
  length=m//3
  for d in range(1,m//2+1):
   for j in range(m):
    bad=0;tot=0
    for y in bits:
     ww=wt(y)*math.prod(W[y[i]] for i in Y);tot+=ww
     if all(y[(j+q)%m]==y[(j+d+q)%m] for q in range(length)):bad+=ww
    ck('true_selected_marginal_selftrack_relative_decay',bad*25**length<=tot*16**length)
for m in (8,10,12,15,16,20,24):
 for d in range(1,m):
  if m%d:continue
  for _ in range(30):
   x=[r.randrange(3) for _ in range(d)]*(m//d);y=[r.randrange(3) for _ in range(m)]
   for a in range(m):
    b=[x[j]==y[(j+a)%m] for j in range(m)]
    for j in range(m):
     if b[j] and not b[j-1]:
      st=(j+d)%m;na=(a-d)%m
      ck('imprimitive_flag_forces_same_target_start_and_same_full_record', (j+a)%m==(st+na)%m and all(b[(j+i)%m]==(x[(st+i)%m]==y[(st+i+na)%m]) for i in range(m)))
# Algebraic exponents discount vs renewal: every input strictly positive epsilon, strict .4 upper.
for i in range(882,915):
 b=i/1000
 for n in range(1,24):
  eps=n/500
  B=b-eps;rho=B/(2*B+eps)
  ck('two_discrete_guiding_radii_below_sqrtK',2*rho<1 and .4*math.exp(b)<1)
  for K in (41,1681,68921,10**11,10**35):
   t=math.log(K)/(2*B+eps)
   ck('actual_discount_split_scale',abs(B*t-(.5*math.log(K)-eps*t/2))<2e-14)
# Fine--Wilf nontrivial exact template equality with arbitrary periods and cyclic phases
for d in range(1,6):
 for e in range(1,6):
  for a in itertools.product((0,1),repeat=d):
   for b in itertools.product((0,1),repeat=e):
    if all(a[i%d]==b[i%e] for i in range(d+e-math.gcd(d,e))):
     ck('threshold_template_with_nonminimal_period_globally_agrees',all(a[i%d]==b[i%e] for i in range(math.lcm(d,e))))
for m in (10**5,10**7,10**9,10**12,10**20):
 for z in (.65,.72,.83,.95):
  u=int(m**z);w=math.ceil((m*u*math.log(2*m))**(1/3))
  if w>u/100:continue
  K=2+math.ceil(2*m/u);B=math.ceil(m/w)**2
  ck('sparse_dictionary_not_per_cell_money',K<5*(m/u+1) and K<=B and u-7*w>u*.92)
  cost=(m/w)**2*math.log(2*m)+(1+m/u)*w
  ck('balanced_Jackson_complexity_bound',cost<4.2*m**(4/3)*u**(-2/3)*math.log(2*m)**(1/3))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted(C.items())),'scope':'independent parity/conditional/Gibbs/combinatorial finite checks, not a spectral proof'},sort_keys=True,indent=2))
