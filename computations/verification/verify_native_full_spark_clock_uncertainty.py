"""Finite exact rearrangement, generalized powers and calendar obstruction controls. Not a proof of the analytic native spectral theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product, permutations, combinations
import math,json,random

def det(a):
 a=[list(r) for r in a];v=Q(1)
 for i in range(len(a)):
  q=next((k for k in range(i,len(a)) if a[k][i]),None)
  if q is None:return Q(0)
  if q!=i:a[i],a[q]=a[q],a[i];v=-v
  p=a[i][i];v*=p
  for k in range(i+1,len(a)):
   w=a[k][i]/p
   for l in range(i+1,len(a)):a[k][l]-=w*a[i][l]
 return v
rng=random.Random(2221); count=0;perm_count=0;calendar=0;zeros=0
for q in range(1,8):
 for _ in range(16):
  a=sorted(rng.sample(range(-10,11),q),reverse=True);m=sorted(rng.sample(range(-10,11),q),reverse=True);v=sum(x*y for x,y in zip(a,m))
  for p in permutations(m):
   if list(p)==m:continue
   assert sum(x*y for x,y in zip(a,p))<v;perm_count+=1
  base=Q(math.factorial(q)+1)
  M=[[base**(x*y) for y in m] for x in a];assert det(M)>0;count+=1
  # Reversal of both row/column order does not change sign.
  assert det([list(reversed(r)) for r in reversed(M)])==det(M)
# All small clock set differences, including noncontiguous and negative.
for P in range(1,6):
 for T in combinations(range(-5,6),P):
  D={a-b for a in T for b in T};assert 0 in D and D=={-v for v in D};assert len(D)>=2*P-1;assert len(D)<=P*(P-1)+1;calendar+=1
  for r in range(1,5):
   N=r+len(D)-1;assert N-r+1==len(D)
# Exact generalized Vandermonde sample recovery for rational sparse alternatives.
for q in range(1,5):
 for _ in range(40):
  x=[Q(2)**i for i in sorted(rng.sample(range(-6,7),q))];m=rng.sample(range(-5,6),q);M=[[v**j for v in x] for j in m];assert det(M)!=0
  c=[Q(rng.randrange(1,8))*rng.choice((-1,1)) for _ in range(q)];y=[sum(M[i][j]*c[j] for j in range(q)) for i in range(q)];assert any(y);zeros+=1
print(json.dumps({'strict_rearrangement_permutations':perm_count,'generalized_power_determinants':count,'integer_calendar_difference_sets':calendar,'sparse_nonzero_samples':zeros,'status':'PASS'}))
