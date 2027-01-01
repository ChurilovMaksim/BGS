"""Source bound finite obligations: exact graph partitions, heterogeneous nested extremum and relative periodic cuts."""
from collections import Counter
from itertools import product,combinations,permutations
from fractions import Fraction as Q
from math import gcd,prod,comb,log
from random import Random
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
pins={'exact_native_folded_component_pressure_and_sharp_heavy_overlap_rate.md':'2c2d74dc9a36c503c0aec0f818a9b587bd9d08f3cff72971ce6e6d6e64ff83b6','arbitrary_unequal_native_flight_loads_exact_subgroup_pressure_law.md':'c0f2c46ca6670c114b0ae2cef2307d1b6f561537eb6a6a5641907aa3f41861bb'}
if any(hashlib.sha256((root/k).read_bytes()).hexdigest()!=v for k,v in pins.items()):raise RuntimeError('source pin')
C=Counter();examples=[];rng=Random(62027)
def ck(k,t,n=1):
 if not t:raise ArithmeticError(k)
 C[k]+=n
def Z(j):return 3**j+4**j
def den(p):return 5**(2*p)
def graph(p,ds,bits,part=False):
 labels=list(range(2*p))
 def cls(i):
  while labels[i]!=i:labels[i]=labels[labels[i]];i=labels[i]
  return i
 for b in range(len(ds)*p):
  if bits>>b&1:
   d,i=divmod(b,p);x=cls(i);y=cls(p+(i+ds[d])%p);labels[x]=y
 sizes=tuple(sorted(Counter(cls(i) for i in range(2*p)).values()));return sizes if part else prod(Z(s) for s in sizes)
def qo(p,ds):
 h=p
 for d in ds[1:]:h=gcd(h,(d-ds[0])%p)
 return p//h
def prefix_order(p,ds,ii):
 n=p*len(ds);order=list(ii);ps=[0]
 for x in order:ps.append(ps[-1]|1<<x)
 vs=[graph(p,ds,k) for k in ps]
 return order,vs
negcycle=0;supneg=0
for p,ds in ((2,[0,1]),(3,[0,1]),(3,[0,1,2]),(4,[0,1]),(4,[0,2,3]),(5,[0,2]),(6,[1,2]),(6,[0,2,4]),(8,[0,2,5]),(30,[0,6,10,15])):
 n=p*len(ds);allbits=(1<<n)-1
 masks=list(range(1<<n)) if n<=12 else [rng.randrange(1<<n) for _ in range(1400)]+[0,allbits]
 vals={a:graph(p,ds,a) for a in masks}
 full=graph(p,ds,allbits);q=qo(p,ds)
 ck('full_matching_subgroup_components',graph(p,ds,allbits,True)==(2*q,)*(p//q))
 for r in range(1,len(ds)+1):
  for ids in combinations(range(len(ds)),r):
   V=sum(((1<<p)-1)<<(s*p) for s in ids);t=qo(p,[ds[s] for s in ids])
   ck('every_active_subgroup_level',graph(p,ds,V,True)==(2*t,)*(p//t))
 if len(ds)==2 and q==p:
  for a in masks:
   e=a.bit_count()
   ck('single_cycle_exact_pressure_contraction',vals[a]**(2*p)<=Z(1)**(2*p*(2*p-e))*Z(2*p)**e)
   if e==2*p:
    # Charging a dependent last edge at proper-forest strength is strictly false.
    negcycle+=vals[a]**(2*p-1)>Z(1)**(2*p*(2*p-1-e))*Z(2*p)**e
 for _ in range(4):
  order=list(range(n));rng.shuffle(order);order,vs=prefix_order(p,ds,order)
  for a in masks:
   cap=Q(vs[0],1)
   for i in range(n):
    if (a>>order[i])&1:cap*=Q(vs[i+1],vs[i])
   ck('nested_modular_majorant_exact_integers',vals[a]<=cap)
 for a in masks if n<=9 else masks[:300]:
  big=a|rng.randrange(1<<n)
  for edge in range(n):
   if (big>>edge)&1:continue
   sa=graph(p,ds,a|(1<<edge));sb=graph(p,ds,big|(1<<edge));vb=graph(p,ds,big);va=vals[a]
   ck('component_pressure_increment_supermodular',sa*vb<=sb*va and sb<=vb)
   supneg+=sa*vb<sb*va
 if p in (4,30):examples.append((p,ds,q,graph(p,ds,allbits,True)))
ck('cycle_last_edge_is_not_an_independent_loss',negcycle>=4)
ck('supermodularity_reverse_has_real_obstructions',supneg>100)
ck('no_generator_pair_example',qo(30,[0,6,10,15])==30 and all(qo(30,[a,b])<30 for a,b in combinations([0,6,10,15],2)))
# Direct binary full-shift weighted pressure catalog at each folded time, without using connected components.
for p,ds in ((2,[0,1]),(3,[0,1,2]),(4,[0,2,3])):
 n=p*len(ds);maskset=list(range(1<<n)) if n<=9 else [rng.randrange(1<<n) for _ in range(210)]
 cfg=[]
 for z in range(1<<(2*p)):
  ok=sum((1<<(a*p+i)) for a,d in enumerate(ds) for i in range(p) if ((z>>i)&1)==((z>>(p+(i+d)%p))&1))
  cfg.append((ok,3**z.bit_count()*4**(2*p-z.bit_count())))
 for a in maskset:
  raw=sum(w for ok,w in cfg if ok&a==a)
  ck('direct_full_shift_sum_equals_component_partition',raw==graph(p,ds,a),len(cfg))
# All 2-fold schedules at two time positions, take actual marginals and compare comonotone shape.
p=2;ds=[0,1];n=4;Vs=[graph(p,ds,m) for m in range(16)]
for a,b in product(range(16),repeat=2):
 A=[(a&3).bit_count()+(b&3).bit_count(),(a>>2).bit_count()+(b>>2).bit_count()]
 nested=[sum(((1<<p)-1)<<(i*p) for i,lev in enumerate(A) if lev>=h) for h in range(1,5)]
 # physical average is half of log V(a)V(b); nested weights are quarters.
 ck('two_real_schedules_heterogeneous_symmetrization',(Vs[a]*Vs[b])**2<=prod(Vs[x] for x in nested))
# Relative recovery of a failure in exponentially rare catalog: fixed p-1 small-symbol prefix per physical divisor.
for m in range(2,17):
 ds=[d for d in range(1,m) if m%d==0]
 for d in ds:
  seen={}
  for z in range(1<<d):
   long=sum(((z>>(i%d))&1)<<i for i in range(m))
   pref=long% (1<<(m//2))
   ck('prefix_determines_each_physical_proper_divisor',pref not in seen or seen[pref]==long)
   seen[pref]=long
 # count even cyclic change boundaries; complete maximal-run descriptions cheaper than m^(2k).
 tab=Counter()
 for z in range(1<<m):
  z1=((z<<1)&((1<<m)-1))|(z>>(m-1));a=(z^z1).bit_count();tab[a]+=1
 for i in range(m+1):ck('cyclic_boundary_schedule_entropy_exact',tab[i]==(0 if i%2 else 2*comb(m,i)))
# True tower arithmetic 5N/4..7N/4 provides both arbitrary parities, tests actual FM001 gap reserves.
for i in range(1,23):
 N=41**i;m=64*41**(i-1)
 ck('real_even_canonical_subsequence',5*N<=4*m<=7*N and m%2==0 and m%5!=0)
for i in range(121):
 th=Q(3,5)+Q(i,300);ck('true_large_order_uniform_gap',Q(17,10)*(th/2-Q(1,4))-Q(6,10**8)>0)
for p in range(2,18):
 for t in (Q(1,5),Q(3,5),Q(2,3),Q(9,10)):
  # P_j/j nonincreasing: exact positive vector p-norm comparison.
  ck('true_variational_order_analogue',Z(2*p)**2<=Z(4)**p)
P=log(7/5);P4=log(Z(4)/5**4);s=4*P/(4*P-P4)
ck('nonflat_potential_front_not_two_thirds',s>2/3+.015)
examples.append(('nonuniform_Bernoulli_weighted_front',round(s,10)))
print(json.dumps({'pinned':list(pins.values()),'controls':dict(sorted(C.items())),'total':sum(C.values()),'examples':examples,'scope':'weighted graph partitions exact at 3/5,4/5 full shift. No identification of this test potential with the literal map; native finite G and actual signed restrictions independently in a349f91e; asymptotic transfer analytical.'},sort_keys=True))
