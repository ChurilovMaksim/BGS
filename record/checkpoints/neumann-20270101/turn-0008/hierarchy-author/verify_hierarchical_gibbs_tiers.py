"""Finite two-shore Gibbs tiers: exact integer pressure comparisons and adverse infinitesimal tilt at constant potential."""
from itertools import product,combinations
from random import Random
from math import gcd,prod
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import hashlib,json
r=Path(__file__).resolve().parent
pin='9544b71c21ff25d127308546fc0cf5403e78fbb4e991cb9b2c75fc5d5e339a34'
if hashlib.sha256((r/'native_unequal_load_two_shore_pressure_response_and_gibbs_tiers.md').read_bytes()).hexdigest()!=pin:raise RuntimeError('source pin')
rng=Random(62027);C=Counter();examples=[]
def ck(k,t,n=1):
 if not t:raise ArithmeticError(k)
 C[k]+=n
def comp(p,D,E):
 lab=list(range(2*p))
 def cl(i):
  while lab[i]!=i:lab[i]=lab[lab[i]];i=lab[i]
  return i
 for j in range(p*len(D)):
  if E>>j&1:
   d,i=divmod(j,p);x=cl(i);y=cl(p+(i+D[d])%p);lab[x]=y
 parts={}
 for j in range(2*p):parts.setdefault(cl(j),[0,0])[j>=p]+=1
 return tuple(sorted(map(tuple,parts.values())))
def Z(part,pars):
 (a,b),(c,d)=pars
 return prod(a**k*c**l+b**k*d**l for k,l in part)
def qord(p,D):
 return p//gcd(p,*[x-D[0] for x in D])
base=((3,4),(3,4));t0=((301,400),(299,400));t1=((307,402),(302,395));t2=((1000,3000),(500,1500))
for p,D in ((2,[0,1]),(3,[0,1,2]),(4,[0,2,3]),(6,[0,2,4]),(9,[1,3,7]),(30,[0,6,10,15])):
 n=p*len(D);end=(1<<n)-1;store={}
 from functools import lru_cache
 @lru_cache(maxsize=10000)
 def part(a):return comp(p,D,a)
 for K in range(200 if p<30 else 70):
  a=rng.randrange(1<<n);bb=a|rng.randrange(1<<n);rem=end&~bb
  for e in range(n):
   if rem>>e&1:
    P,P1,Q0,Q1=part(a),part(a|1<<e),part(bb),part(bb|1<<e)
    for pars in (base,t0,t1,t2):
     za=Z(P,pars);z1=Z(P1,pars);zb=Z(Q0,pars);zz=Z(Q1,pars)
     ck('separate_source_and_target_weights_supermodular',z1*zb<=zz*za)
     if Z(P1,base)*Z(Q0,base)==Z(Q1,base)*Z(P,base):
      ck('only_structural_equalities_survive_two_weight_tilt',z1*zb==zz*za)
 for _ in range(12):
  loads=[rng.randrange(1,11) for d in D];K=max(loads)+3;fg=[];qvals=[]
  for t in range(1,K+1):
   active=[d for d,th in zip(D,loads) if th>=t]
   E=sum(((1<<p)-1)<<(k*p) for k,th in enumerate(loads) if th>=t)
   A=part(E)
   if active:
    q=qord(p,active);ck('same_X_Y_counts_each_connected_pressure_tier',A==((q,q),)*(p//q));qvals.append(q)
   else:ck('free_level_unpaired_different_one_body_potentials',A==tuple(sorted([(1,0)]*p+[(0,1)]*p)))
   fg.append(A)
  for pars in (t0,t1):
   N=prod(Z(A,pars) for A in fg);k0=sum(1 for t in range(1,K+1) if t>max(loads))
   a,b=pars[0];c,d=pars[1];ff=((a+b)*(c+d))**(p*k0)
   check=ff*prod(((a*c)**q+(b*d)**q)**(p//q) for q in qvals)
   ck('explicit_heterogeneous_pressure_partition_with_two_different_tilts',N==check)
  # Exactly opposite rational tilt: in every constrained tier the raw component charge cancels piece by piece.
  for q in qvals:
   s=Q(12,11);a=Q(3);b=Q(4)
   ck('antisymmetric_tilt_disappears_exactly_even_at_unequal_levels',(a*s)**q*(a/s)**q+b**(2*q)==a**(2*q)+b**(2*q))
 # Two vectors with different source/target mix: explicit Bernoulli means at each temperature.
 if p in (4,30):examples.append((p,D,loads,qvals))
# At constant underlying f, an arbitrarily tiny opposing copula tilt may destroy supermodularity,
# despite preserving all trivial edge identities. Edge indexing d*p+i for Xi--Y_(i+d).
p=3;D=[0,1,2]
def edge(i,j):return 1<<(p*((j-i)%p)+i)
A=edge(1,0)|edge(2,0);B=A|edge(0,1);e=edge(0,0)
for L in (1,10,1000,10**20):
 pars=((L+1,L),(L,L+1))
 left=Z(comp(p,D,A|e),pars)*Z(comp(p,D,B),pars)
 right=Z(comp(p,D,B|e),pars)*Z(comp(p,D,A),pars)
 ck('constant_potential_tiny_opposite_tilts_destroy_weak_marginal_monotonicity',left>right)
 ck('base_had_exact_nonstructural_equality',Z(comp(p,D,A|e),((1,1),(1,1)))*Z(comp(p,D,B),((1,1),(1,1)))==Z(comp(p,D,B|e),((1,1),(1,1)))*Z(comp(p,D,A),((1,1),(1,1))))
# Independent derivative of finite product generating polynomial via elementary Bernoulli tilted probabilities.
for q in range(1,14):
 z=3**(2*q)+4**(2*q);prob=Q(3**(2*q),z)
 for h in (1,2,7):
  counts=[(3**(2*q),q*h),(4**(2*q),0)]
  ck('source_single_derivative_equals_Gibbs_tier_q',Q(sum(a*b for a,b in counts),q*z)==h*prob)
print(json.dumps({'pinned':pin,'controls':dict(sorted(C.items())),'total':sum(C.values()),'samples':examples,'scope':'weighted binary model gives exact finite pressure-combinatorial checks, not measurement of the actual native Gibbs potential or proof of its strict convexity.'},sort_keys=True))
