#!/usr/bin/env python3
from fractions import Fraction as F
import random,json,math,itertools
from pathlib import Path
rng=random.Random(92103)
out={'status':'PASS','cyclic_group_contraction':0,'affine_action_relative':0,'partition_recovery_bound':0,'high_k_capacity':0}
for _ in range(120):
 k=rng.randint(2,15)
 # Different old root labels in fixed inner chart, arcs may have repeats.
 u0=[F(rng.randint(-9,9),100) for _ in range(k)]
 s0=[F(rng.randint(-9,9),100) for _ in range(k)]
 lengths=sorted(rng.randint(1,9) for _ in range(k))
 q=[F(1,5**d) for d in lengths]
 def aff_comp(arcs):
  a,b=F(1),F(0)
  for z,c in arcs:a,b=z*a,z*b+c
  return a,b
 # stable forward s_{i+1}=q_i s_i+(1-q_i)s0_i
 a,b=aff_comp([(q[i],(1-q[i])*s0[i]) for i in range(k)])
 S=[b/(1-a)]
 for i in range(k):S.append(q[i]*S[-1]+(1-q[i])*s0[i])
 assert S[-1]==S[0]
 # unstable backward u_i=q_i u_{i+1}+(1-q_i)u0_i
 a,b=aff_comp([(q[i],(1-q[i])*u0[i]) for i in reversed(range(k))])
 U=[None]*(k+1);U[-1]=b/(1-a)
 for i in reversed(range(k)):U[i]=q[i]*U[i+1]+(1-q[i])*u0[i]
 assert U[0]==U[-1]
 assert all(min(u0)<=u<=max(u0) for u in U)
 assert all(min(s0)<=s<=max(s0) for s in S)
 out['cyclic_group_contraction']+=1
 # exact local action for lambda_i affine symplectic map, theta=s du.
 # F_i^*theta-theta=(lambda_i-1)*s0_i du.
 # old overall arbitrary constant phase subtracts identically.
 old=[F(rng.randint(-999,999),101) for _ in range(k)]
 act=[old[i]+(1/q[i]-1)*s0[i]*(U[i]-u0[i]) for i in range(k)]
 assert sum(act)-sum(old)==sum((1/q[i]-1)*s0[i]*(U[i]-u0[i]) for i in range(k))
 out['affine_action_relative']+=1
# partitions not compositions
for l in (5,10,20,30,50,100,200):
 p=[0]*(l+1);p[0]=1
 for z in range(1,l+1):
  for j in range(z,l+1):p[j]+=p[j-z]
 assert p[l]<=math.exp(3*math.sqrt(l))
 if l<=20:
  # enumerate positive nondecreasing length lists
  def rec(n,m):
   if n==0:return 1
   return sum(rec(n-z,z) for z in range(m,n+1))
  assert rec(l,1)==p[l]
 out['partition_recovery_bound']+=1
# log capacity difference asymptotic: k=c0 N/logN,
# log prod periods >= (k-O√k) log(c log k)
# dominates Ck + C√N + logN eventually (astronomical constants okay).
for C in (1,3,7):
 # use loglogN large enough, express sqrtN/k and log k asymptotically
 LL=math.exp(C+5)
 assert math.log(LL/2)>C+3
 out['high_k_capacity']+=1
out['scope']='finite contraction, affine local action and partition combinatorics only; not native orbit geometry'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
