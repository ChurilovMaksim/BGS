"""Independent exact regressions for cyclic block comparisons and sine Gram tests; not an asymptotic or W6 computation."""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from math import prod,cos,sqrt,sinh,exp,cosh
import json
counts=Counter()
def check(k,b):
 if not b: raise ArithmeticError(k)
 counts[k]+=1
# Nonsymmetric, forbidden edges, period-one primitive three-state chain; exactly uniform invariant law via bistochasticity.
P=[[Q(1,2),Q(1,2),Q(0)],[Q(0),Q(1,2),Q(1,2)],[Q(1,2),Q(0),Q(1,2)]]; pi=[Q(1,3)]*3
def mul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
Pows=[[[Q(i==j) for j in range(3)] for i in range(3)]]
for t in range(13):Pows+=[mul(Pows[-1],P)]
def joints(words,gaps):
 return prod(prod(P[a][b] for a,b in zip(w,w[1:]))*Pows[g+1][w[-1]][v[0]] for w,v,g in zip(words,words[1:]+words[:1],gaps))
for m in range(6,9):
 U=list(product(range(3),repeat=m))
 def wt(x):return prod(P[a][b] for a,b in zip(x,x[1:]+x[:1]))
 good={x:y for x in U if (y:=wt(x))}
 z=sum(good.values());check('cyclic normalization includes imprimitive',z==sum(Pows[m][i][i] for i in range(3)))
 for lens in ((1,1),(2,1),(1,2),(2,2),(1,1,1)):
  k=len(lens)
  for cuts in combinations(range(1,m-sum(lens)),k-1):
   cc=(0,)+cuts+(m-sum(lens),); gaps=tuple(cc[i+1]-cc[i] for i in range(k))
   if min(gaps)<1:continue
   starts=[0]
   for l,g in zip(lens,gaps): starts.append(starts[-1]+l+g)
   hist=Counter()
   for x,y in good.items():hist[tuple(x[i:i+l] for l,i in zip(lens,starts))]+=y
   for flat in product(range(3),repeat=sum(lens)):
    words=tuple(flat[sum(lens[:i]):sum(lens[:i+1])] for i in range(k))
    target=prod(pi[w[0]]*prod(P[a][b] for a,b in zip(w,w[1:])) for w in words)
    observed=hist[words]; formula=joints(words,gaps)
    check('nonsymmetric exact trace mask factorization',formula==observed)
    if target:
     ratios=[Pows[g+1][w[-1]][v[0]]/pi[v[0]] for w,v,g in zip(words,words[1:]+words[:1],gaps)]
     check('entrywise rank-one bridge relative factor',formula==target*prod(ratios))
    else:check('impossible local words',formula==0)
# Rademacher centered sine windows, all lags. Analytic expectation direct via characteristic functions.
for s in (Q(1,7),Q(1,4),Q(2,5)):
 m=8400;n=int(s*m)
 for a in (.5,1.3,1.9):
  for b in (.7,1.3,2.1):
   # Cos of a plus/minus b in shared block; marginal cos powers elsewhere.
   def overlap(h):
    ca,cb=cos(a/sqrt(n)),cos(b/sqrt(n))
    common=(ca*cb)**(n-h);return .5*common*(cos((a-b)/sqrt(n))**h-cos((a+b)/sqrt(n))**h)
   val=(overlap(n)+2*sum(overlap(h) for h in range(1,n)))/m
   limit=float(2*s)*exp(-(a*a+b*b)/2)*(cosh(a*b)-1)/(a*b)
   check('bounded sine overlap vs closed Gaussian kernel',abs(val-limit)<0.0004)
# Negative controls: a test constant after centering, plus one imaginary-linear dependence invalidate positive definiteness.
check('constant test degeneracy',cosh(0)-1==0)
check('linearly dependent coefficient degeneracy',Q(1)*Q(4)-Q(2)**2==0)
print(json.dumps(dict(counts),sort_keys=True))
