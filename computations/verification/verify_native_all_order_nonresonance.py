"""Finite exact adjacent-minor and exponent-vector controls; independent numerical asymptotic witness is separate. Not a proof of LW."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product,combinations,permutations
import json, random

def det(M):
 A=[list(r) for r in M];d=Q(1)
 for i in range(len(A)):
  q=next((k for k in range(i,len(A)) if A[k][i]),None)
  if q is None:return Q(0)
  if i!=q:A[i],A[q]=A[q],A[i];d=-d
  p=A[i][i];d*=p
  for k in range(i+1,len(A)):
   v=A[k][i]/p
   for l in range(i+1,len(A)):A[k][l]-=v*A[i][l]
 return d

def minor(M,I,J):return det([[M[i][j] for j in J] for i in I])
mins=0;runner=0;vecs=0;occupations=0
rng=random.Random(2188)
for n in range(2,9):
 for _ in range(12):
  x=sorted(rng.sample(range(1,100),n));y=sorted(rng.sample(range(1,100),n));M=[[Q(1,x[i]+y[j]) for j in range(n)] for i in range(n)]
  gaps=rng.sample(range(1,60),n-1);a=[sum(gaps[i:]) for i in range(n)];
  for j in range(1,n):
   I=list(range(j));J=list(range(j-1))+[j];E=list(range(j-1));K=list(range(j+1));b=minor(M,I,I);bp=minor(M,J,J)
   left=b*bp-minor(M,E,E)*minor(M,K,K);right=minor(M,I,J)*minor(M,J,I);assert b and left==right and right;mins+=1
   subsets=sorted((sum(a[k] for k in S),S) for S in combinations(range(n),j));assert subsets[-1][1]==tuple(I) and subsets[-2][1]==tuple(J);assert subsets[-1][0]-subsets[-2][0]==gaps[j-1];assert len(subsets)==2 or subsets[-2][0]>subsets[-3][0];runner+=1
  for _ in range(200):
   k=[rng.randrange(-7,8) for i in range(n)];diff=[k[i]-k[i+1] for i in range(n-1)];active=[i for i in range(n-1) if diff[i]]
   if not active:continue
   j=min(active,key=lambda i:gaps[i]);assert sum(gaps[i]==gaps[j] for i in active)==1
   assert sum(k[i]*a[i] for i in range(n))==k[-1]*sum(a)+sum(diff[i]*sum(a[:i+1]) for i in range(n-1));vecs+=1
# The leading-scale argument alone fails here even though generator has B2.
a=(5,2,0);k=(2,-5,3);assert sum(k)==0 and sum(x*y for x,y in zip(a,k))==0
pp=[sum(v) for v in combinations([*a,*a],2)] # use direct unordered list with repetition
pair_sums=[a[i]+a[j] for i in range(3) for j in range(i,3)];assert len(pair_sums)==len(set(pair_sums))
for n in range(2,6):
 for r in range(1,5):
  from collections import Counter
  c=Counter(tuple(sorted(v)) for v in product(range(n),repeat=r));assert sum(c.values())==n**r
  exact=sum(v*v for v in c.values());actual=sum(1 for u,v in product(product(range(n),repeat=r),repeat=2) if sorted(u)==sorted(v));assert exact==actual;occupations+=1
print(json.dumps({'crossed_minor_controls':mins,'unique_runner_up':runner,'signed_exponent_controls':vecs,'occupation_arrays':occupations,'equal_leading_nonuniform_vector':k,'status':'PASS'}))
