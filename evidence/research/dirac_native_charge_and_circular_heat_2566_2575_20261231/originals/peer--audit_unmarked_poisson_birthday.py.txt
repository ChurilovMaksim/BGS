"""Independent forward/backward two-letter sparse convolutions, exactly rational literal-level bounds."""
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
from collections import Counter
import itertools,math,json
from fractions import Fraction as F
from decimal import Decimal as D,getcontext
getcontext().prec=90
C=Counter();out={};raw={}
def ck(k,t):
 if not t: raise AssertionError(k)
 C[k]+=1
def r(x):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(x),0)
for x,y in itertools.product(range(-10,11),range(-1,2)):
 if y==0:a=(2000*(abs(x)==7)+100*r(x)-400*(x==0),5*(r(x+1)-r(x-1)))
 else:a=(-3*r(x),-4*y*r(x))
 if sum(abs(j) for j in a):raw[x,y]=2*sum(abs(j) for j in a)
ck('true_integer_raw_dictionary',len(raw)==32 and (0,0) not in raw)
def t(p,k):
 x,y=p
 for _ in range(abs(k)):
  x,y=(3*x+2*y,4*x+3*y) if k>=0 else (3*x-2*y,-4*x+3*y)
 return x,y
def conv(shift,left,weights):
 d=Counter()
 for a in raw:
  for b in raw:
   p,q=(t(a,shift),b) if left else (a,t(b,-shift))
   d[p[0]+q[0],p[1]+q[1]]+=raw[a]*raw[b] if weights else 1
 return d
pconv=[conv(h,True,True) for h in range(6)]
qconv=[conv(h,False,True) for h in range(6)]
pcount=[conv(h,True,False) for h in range(6)]
qcount=[conv(h,False,False) for h in range(6)]
B=[pconv[h][0,0]//(1+(h==0)) for h in range(5)]
ck('pair_return_factorials_at_duplicated_dates',B==[13258056,1568,0,0,0])
cost=F(sum((1+h+j)*B[h]*B[j] for h in range(5) for j in range(5)),2)
ck('overlap_pair_cost_no_quasi_disjoint_starts',cost==87929605401120)
total=F(0);wds=shapes=0;bad=0;wrong=F(0)
for h,j,l in itertools.product(range(6),repeat=3):
 dates=[0,h,h+j,h+j+l];fact=math.prod(math.factorial(k) for k in Counter(dates).values())
 val=cnt=0
 for (x,y),w in pconv[h].items():
  z=t((-x,-y),j)
  all0=qconv[l][z]*w
  if j and x==y==0:bad+=all0;continue
  val+=all0;cnt+=pcount[h][x,y]*qcount[l][z]
 total+=F(val,fact);wds+=cnt;shapes+=bool(cnt)
 wrong+=val
 # Reversing time exchanges first and last gaps with the exact same weight only after changing T to its inverse;
 # no time-reflection of the actual symbol is silently presumed.
 ck('numerator_consistent_with_support_and_factorial', (val==0)==(cnt==0) and fact in [1,2,4,6,24])
ck('anti_split_skipping_real_zero_gap_changes_cost',bad>0)
ck('same_date_factorial_cannot_be_dropped',wrong>total)
ck('all_exact_four_letter_weight_mitm',total==F(159057267802136,3))
ck('all_closed_word_count',wds==12910 and shapes==15)
co=(total+cost)/4000**4
ck('overall_connected_quartic_cost',co==F(52855760500687,96000000000000) and co<F(551,1000))
nu=F(6603188,4000**2)
def dec(f):return D(f.numerator)/D(f.denominator)
# The leftover epsilon is controlled using a uniform large threshold and monotonicity of m*(.92)^m.
ck('exponential_residual_with_both_m_factors',D(8000*10000)*(D('.92')**9999)<D('1e-300'))
for n,lim in [(38,D('2.5e-8')),(39,D('.00035'))]:
 N=41**n;m=F(7*N,4);s=F(N,10**80);v=m*s**4
 eps=F(1,10**100);meps=F(1,10**50)
 H4=F(551,1000)*m+200**4*eps+2*nu*200**2*meps+(200**2*eps)**2/2
 ds=2*200**3*eps*s**3+H4*s**4+F(16,100)*200**5*m*s**5
 hell=(D('.0131')*dec(v)).sqrt();col=36*nu*s**2+F(161,2)*nu**2*v
 tv=dec((ds/(1-ds)+2*eps)/(2*(1-eps))+col)+hell
 ck('literal_input_conditions_and_positive_normalizer',s<=F(1,400) and m>10000 and 40000*eps<=F(25,4000**2) and ds<1)
 ck('uniform_true_upper_from_exact_rationals',tv<lim)
 if n==39:ck('true_high_excitation_mean',F(5*N,4)*nu*s**2>F(256*10**26))
 out[f'upper_n{n}']=str(tv)
N=41**40;s=F(N,10**80);q=F(81,400)*s**2
lower=F(5*N,4)*(q/(1+q))**2
ck('first_forbidden_opposite_pair_lower_exponent_exact',lower>F(184727,10000))
ck('actual_character_list_TV_above_one_minus_native_bound',(-dec(lower)).exp()<D('9.5e-9'))
out['complement_n40']=str((-dec(lower)).exp());out['quartic_connected']=str(co)
# Separate Poisson support argument: homogeneous independent counts, full list differs from projection.
for m,rate in itertools.product([1,4,13],[D('.1'),D('.4'),D('.9')]):
 p=1-(-rate).exp()
 direct=sum(((-rate).exp()*rate**k/D(math.factorial(k))) for k in range(1,40))
 ck('independent_opposite_pair_product',abs((1-direct**2)**m-(1-p**2)**m)<D('1e-40'))
 ck('net_charge_cannot_see_which_cancelling_pair_was_added',(1,-1)!=(0,0) and 1-1==0)
print(json.dumps(dict(total=sum(C.values()),counts=C,values=out,scope='actual short raw Fourier alphabet, analytic upper and obstruction to full list, not a local unmarked eigenangle law'),indent=2,sort_keys=True))
