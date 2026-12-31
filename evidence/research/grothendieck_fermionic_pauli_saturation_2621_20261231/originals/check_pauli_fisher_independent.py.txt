from fractions import Fraction as F
from itertools import combinations, permutations
from collections import defaultdict
import random
rng=random.Random(2621)
count=0
for N in [1,3,5,7]:
 M=(N-1)//2; sea=set(range(-M,M+1)); e0=sum(k*k for k in sea); minima={}
 for occ in combinations(range(-N,N+1),N):
  r=len(set(occ)-sea); cost=sum(k*k for k in occ)-e0
  minima[r]=min(cost,minima.get(r,cost));count+=1
 assert len(minima)==N+1
 for r,cost in minima.items(): assert 2*cost==N*(r*r+(r%2))
mix=0
for N in [3,5,7,9,21,101,1001]:
 for rep in range(500):
  j=rng.randrange(N); a=F(rng.randrange(1001),1000); r=j+a
  c=(1-a)*F(N*(j*j+j%2),2)+a*F(N*((j+1)**2+(j+1)%2),2)
  assert 2*c>=N*r*r; mix+=1
cot_cases=0; invalid_sign_rejected=0
for N in range(3,14):
 for rep in range(100):
  ts=[F(x,rng.randint(1,20)) for x in rng.sample(range(-1000,1001),N)]
  if len(set(ts))<N:continue
  C=[[F(0) if i==j else (1+ts[i]*ts[j])/(ts[i]-ts[j]) for j in range(N)]for i in range(N)]
  L=sum(sum(row)**2 for row in C); I=sum(F(1)+C[i][j]**2 for i in range(N) for j in range(N) if i!=j); constant=F(N*(N*N-1),3)
  assert L==I-constant
  if L!=I+constant: invalid_sign_rejected+=1
  cot_cases+=1
fisher=0
for N in [3,5,7]:
 M=(N-1)//2; e0=sum(k*k for k in range(-M,M+1)); B={}
 for perm in permutations(range(-M,M+1)):
  parity=sum(perm[i]>perm[j] for i in range(N) for j in range(i+1,N))%2; B[perm]=(-1)**parity
 for freq in [1,2,N,N+2]:
  for t in (F(1,4*N),F(1,7*N),F(-1,5*N)):
   A=defaultdict(F,B); grads=[defaultdict(F) for _ in range(N)]
   for v,b in B.items():
    for j in range(N):
     for s in [-1,1]:
      w=list(v);w[j]+=s*freq;w=tuple(w);coef=F(b)*t/2
      A[w]+=coef; grads[j][w]+=s*freq*coef
   nn=sum(c*c for c in A.values());ee=sum(c*c*sum(k*k for k in v) for v,c in A.items());defect=sum(c*c for G in grads for c in G.values())
   assert ee-e0*nn==defect; fisher+=1
print({'integer_Slater_enumeration':count,'fractional_optimal_envelopes':mix,'exact_cotangent_identity':cot_cases,'wrong_sign_rejected':invalid_sign_rejected,'exact_Fourier_Fisher_identity':fisher})
