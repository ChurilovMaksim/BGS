from fractions import Fraction as F
import itertools,random,json,math

def require(c,m):
 if not c:raise RuntimeError(m)
def prod(a):
 r=F(1)
 for x in a:r*=x
 return r
rng=random.Random(632);cases=0;assignments=0;bounds=0
# Exact equality of categorical probability and soft encounter for independent date matching.
for m in range(1,5):
 for _ in range(10):
  P=[];Q=[]
  for i in range(m):
   a=rng.randrange(5);b=rng.randrange(5-a);P.append((F(a,4),F(b,4),1-F(a+b,4)))
   a=rng.randrange(5);b=rng.randrange(5-a);Q.append((F(a,4),F(b,4),1-F(a+b,4)))
  for k in range(m+1):
   matches=list(itertools.product(itertools.permutations(range(m),k),repeat=2)); n=len(matches)
   chi=[[sum(P[i][c]*Q[j][c] for c in (1,2)) for j in range(m)] for i in range(m)]
   direct=sum((prod(1-chi[i][j] for i,j in zip(a,b)) for a,b in matches),F(0))/n
   # group exact labels by histogram then compute canonical representative probability
   def hist_probs(R):
    out={}
    for a in itertools.product(range(3),repeat=m):
     h=tuple(a.count(c) for c in range(3));out[h]=out.get(h,0)+prod(R[i][v] for i,v in enumerate(a))
    return out
   v=F(0)
   for h,p in hist_probs(P).items():
    a=tuple(c for c,nc in enumerate(h) for i in range(nc))
    for g,q in hist_probs(Q).items():
     b=tuple(c for c,nc in enumerate(g) for i in range(nc))
     n_no=sum(all(a[i]==0 or a[i]!=b[j] for i,j in zip(x,y)) for x,y in matches)
     v+=p*q*F(n_no,n);assignments+=1
   require(v==direct,'histogram equality');cases+=1
# Conditional no-hit recursion over good counts incl background; rational bound per step.
from functools import lru_cache
@lru_cache(None)
def prob(a,b,k):
 if k==0:return F(1)
 m=sum(a); ans=F(0)
 for i,ai in enumerate(a):
  for j,bj in enumerate(b):
   if ai and bj and (i==0 or i!=j):
    aa=list(a);bb=list(b);aa[i]-=1;bb[j]-=1
    ans+=F(ai*bj,m*m)*prob(tuple(aa),tuple(bb),k-1)
 return ans
for _ in range(200):
 q=rng.randrange(1,4);m=2*q+rng.randrange(0,5);a=[m-2*q,q,q];b=a.copy()
 k=rng.randrange(q//2+1)
 e=F(2*(q-k)**2,m*m)
 require(prob(tuple(a),tuple(b),k)<=(1-e)**k,'conditional survival bound');bounds+=1
print(json.dumps({'exact_histogram_cases':cases,'type_pairs':assignments,'without_replacement_bound':bounds,'status':'PASS'},sort_keys=True))
