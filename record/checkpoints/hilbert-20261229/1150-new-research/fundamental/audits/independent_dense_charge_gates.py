from itertools import permutations, product, combinations
from collections import Counter
from math import factorial
from random import Random
import json
from sympy import Matrix, Rational as R
rng=Random(17029102);cases=perms=gates=maxassign=confluent=adaptive=0
for n in range(2,9):
 cset={tuple([0]*(n-1)+[1]),tuple(i%2 for i in range(n)),tuple([0,2]+[1]*(n-2))}
 for _ in range(10): cset.add(tuple(rng.randint(-2,3) for _ in range(n)))
 for c in cset:
  if len(set(c))==1:continue
  for a in [tuple(range(n)),tuple(i*i+i for i in range(n))]:
   dist=Counter(sum(x*y for x,y in zip(a,p)) for p in permutations(c));perms+=factorial(n)
   cap=n-min(c.count(min(c)),c.count(max(c)))+1
   assert max(dist.values())*cap<=factorial(n); cases+=1
   if len(set(c))==2 and 1 in [c.count(min(c)),c.count(max(c))]:assert max(dist.values())*n==factorial(n)
# Conditional insertion test on N=7 gives single simultaneous permutation, not one per pair.
for _ in range(13):
 n=7; d=3; aa=[list(range(n)),[i*i for i in range(n)]]
 rows=[[[rng.randint(-2,2) for _ in range(n)] for _ in range(2)] for _ in range(d)]
 p2=list(range(n));rng.shuffle(p2)
 for p in permutations(range(n)):
  slope=[sum(row[0][i]*aa[0][p[i]]+row[1][i]*aa[1][p2[i]] for i in range(n)) for row in rows]
  if len(set(slope))==d:break
 else:raise AssertionError('no joint assignment')
 adaptive+=1
# Exact leading allocation/deformed rational generalized confluent minors for signed nonconsecutive clocks.
for lens in [(1,1),(2,1),(1,3),(2,2),(2,1,2),(1,2,2)]:
 d=sum(lens); qq=len(lens);blocks=sum(([h]*z for h,z in enumerate(lens)),[])
 for _ in range(11):
  clocks=sorted(rng.sample(range(-9,11),d));slopes=sorted(rng.sample(range(-6,8),qq));beta=[R(rng.choice([-3,-2,1,2,3])) for _ in lens]
  scores=Counter(sum(slopes[b]*m for b,m in zip(alloc,clocks)) for alloc in set(permutations(blocks)))
  assert scores[max(scores)]==1 and max(scores)==sum(slopes[b]*m for b,m in zip(blocks,clocks));maxassign+=1
  # compare coefficient of largest Laurent power to determinant of each actual gate block, clocks signed.
  gatesM=[[[R(m)**j+int(j>0)*R(j+1)*R(m)**max(0,j-1) for m in clocks] for j in range(q)] for q in lens]
  for h,hh in enumerate(lens):
   for idx in combinations(range(d),hh):assert Matrix([[line[i] for i in idx] for line in gatesM[h]]).det()!=0;gates+=1
  pro=R(1);pos=0
  for h,hh in enumerate(lens):
   pro*=Matrix([line[pos:pos+hh] for line in gatesM[h]]).det()*beta[h]**sum(clocks[pos:pos+hh]);pos+=hh
  expr=R(0);ind=[(h,i) for h,k in enumerate(lens) for i in range(k)]
  for perm in permutations(range(d)):
   if sum(slopes[h]*clocks[perm[j]] for j,(h,i) in enumerate(ind))!=max(scores):continue
   inv=sum(perm[j]>perm[k] for j in range(d) for k in range(j+1,d));coef=R((-1)**inv)
   for j,(h,i) in enumerate(ind):coef*=gatesM[h][i][perm[j]]*beta[h]**clocks[perm[j]]
   expr+=coef
  assert expr==pro!=0;confluent+=1
print(json.dumps(dict(exhaustive_distribution_margins=cases,individual_permutation_evaluations=perms,simultaneous_multiblock_assignments=adaptive,exact_unique_top_allocations=maxassign,exact_full_spark_gate_minors=gates,full_Laurent_determinant_top_coefficients=confluent),sort_keys=True,indent=2))
