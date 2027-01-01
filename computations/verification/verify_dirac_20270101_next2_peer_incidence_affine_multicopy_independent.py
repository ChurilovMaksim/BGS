if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations,permutations
from collections import Counter
from fractions import Fraction as Q
import random,json
r=random.Random(2027010159);C=Counter()
# Every repeated ordered tuple, including k>n, has unique nonzero binary charge
# if not stationary; decode explicitly, not just compare cardinalities.
for n in range(2,6):
 for k in range(2,8):
  seen=set();stationary=0;ws=[1<<j for j in range(k-1)];tot=sum(ws)
  for x in product(range(n),repeat=k):
   u=[0]*n
   for a,w in zip(x[:-1],ws):u[a]+=w
   u[x[-1]]-=tot
   assert sum(u)==0
   if not any(u):assert len(set(x))==1;stationary+=1;continue
   neg=[a for a in range(n) if u[a]<0];assert neg==[x[-1]];anchor=neg[0]
   dec=[anchor]*(k-1)
   for a,c in enumerate(u):
    if c>0:
     for j in range(k-1):
      if c>>j&1:assert dec[j]==anchor;dec[j]=a
   assert tuple(dec)+(anchor,)==x and tuple(u) not in seen;seen.add(tuple(u));C['exact_binary_charge_decode']+=1
  assert len(seen)==n**k-n and stationary==n;C['degree_identity']+=1
# Oblique rational projector valuation witness over finite prime field: a common
# gauged eigenvector matrix congruent I modulo p has projectors congruent to exact units.
# Direct tensor product coordinate components, arbitrary selected support and transpose masks.
p=41
for n in range(2,5):
 for k in range(2,5):
  tuples=list(product(range(n),repeat=k));d=len(tuples)
  for _ in range(15):
   X=r.sample(tuples,r.randint(1,min(d,20)));trans=[r.randrange(2) for _ in range(k)]
   # Compose algebraic onehot coordinates with arbitrary p-divisible offdiagonal
   # factors, including transpose, reduction independent of that choice.
   P=[[[int(a==j==b)+p*r.randrange(-5,6) for b in range(n)] for a in range(n)] for j in range(n)]
   for x in X:
    for y in X:
     val=0
     for z in X:
      q=1
      for i,j in enumerate(z):q=q*P[j][y[i] if trans[i] else x[i]][x[i] if trans[i] else y[i]]%p
      val=(val+q)%p
     assert val==int(x==y);C['arbitrary_tensor_support_reduction']+=1
# Simple adverse: perfectly invertible totally nonsingular 2x2 A, yet tensor
# incompatible incidence minor rank one (columns same under swapping equal rows).
A=[[2,3],[5,7]];assert A[0][0]*A[1][1]-A[0][1]*A[1][0]!=0
rows=[(0,0),(1,1)];cols=[(0,1),(1,0)];M=[[A[x[0]][y[0]]*A[x[1]][y[1]] for y in cols] for x in rows]
assert M[0][0]*M[1][1]-M[0][1]*M[1][0]==0;C['incompatible_incidence_adverse']+=1
# Exact rational Gauss rank of column differences for explicit invertible
# doubly stochastic matrices P=(1-lambda) permutation + lambda allones/n.
def rank(A):
 A=[list(map(Q,x)) for x in A];m=len(A);n=len(A[0]);i=0
 for j in range(n):
  p=next((k for k in range(i,m) if A[k][j]),None)
  if p is None:continue
  A[i],A[p]=A[p],A[i];v=A[i][j];A[i]=[x/v for x in A[i]]
  for k in range(m):
   if k==i:continue
   v=A[k][j];A[k]=[x-v*y for x,y in zip(A[k],A[i])]
  i+=1
  if i==m:break
 return i
for n in range(2,12):
 for _ in range(16):
  pi=list(range(n));r.shuffle(pi);l=Q(r.randrange(1,9),10)
  P=[[l/n+(1-l)*int(pi[j]==i) for j in range(n)] for i in range(n)]
  assert all(sum(x)==1 for x in P) and all(sum(P[i][j] for i in range(n))==1 for j in range(n));assert rank(P)==n
  D=[[P[i][j]-P[i][0] for j in range(1,n)] for i in range(n)];assert rank(D)==n-1 and all(sum(D[i][j] for i in range(n))==0 for j in range(n-1));C['full_column_difference_span']+=1
  u=[r.randrange(-5,6) for _ in range(n)];v=[r.randrange(-5,6) for _ in range(n)];T=[[u[i]+v[j] for j in range(n)] for i in range(n)]
  assert sum(T[i][j]*P[i][j] for i in range(n) for j in range(n))==sum(u)+sum(v);C['additive_mask_converse']+=1
  ia,ib=r.sample(range(n),2);ja,jb=r.sample(range(n),2);T2=[x[:] for x in T];T2[ia][ja]+=1
  ca=[T2[i][ja]-T2[i][jb] for i in range(n)];assert len(set(ca))>1
  assert any(sum(ca[i]*(P[i][a]-P[i][b]) for i in range(n))!=0 for a,b in combinations(range(n),2));C['nonadditive_mask_adverse']+=1
print(json.dumps({'status':'PASS','counts':dict(C),'total':sum(C.values())},sort_keys=True))
