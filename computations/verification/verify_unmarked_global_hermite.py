if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations,combinations,product
from math import prod
from collections import defaultdict
from fractions import Fraction as Q
import random,json

def sign(p):return (-1)**sum(a>b for i,a in enumerate(p)for b in p[i+1:])
def det(A):return sum(sign(p)*prod(A[i][j]for i,j in enumerate(p))for p in permutations(range(len(A))))
def cont(t):return [sum(k==x for k in t[:i])for i,x in enumerate(t)]
def form(ws,C,t):
 m=len(t);ell=cont(t);allc=defaultdict(int);bases=[]
 for b in combinations(range(len(ws)),m):
  co=det([C[i]for i in b]);
  if not co:continue
  q=[ws[i]for i in b];bases.append(b)
  for pp in permutations(range(m)):
   x=sum(t[i]*q[j]for i,j in enumerate(pp));c=co*sign(pp)*prod(q[j]**ell[i]for i,j in enumerate(pp));allc[x]+=c
 return {x:v for x,v in allc.items()if v},bases
rng=random.Random(2741);samples=terms=coalescent=bads=0;ext=0
for m in (2,3,4):
 for rep in range(24):
  n=m+2;ws=sorted(rng.sample(range(-24,28),n));C=[[rng.randrange(-2,3)for k in range(m)]for j in range(n)]
  # Include genuinely degenerate minors / multiple histories, not just full spark arrays.
  if rep%3==0:C[-2]=C[-1][:]
  for t in (list(range(1,m+1)),[2]*m,[1]*(m-1)+[5],[1]+[4]*(m-1),[Q(1,3)+Q(i//2,5)for i in range(m)]):
   cc,bs=form(ws,C,t)
   if not bs:continue
   best=max(bs,key=lambda b:tuple(reversed(b)));assert all(all(x>=y for x,y in zip(best,v))for v in bs);q=[ws[i]for i in best];top=sum(a*j for a,j in zip(t,q));D=det([C[j]for j in best]);expected=D*prod(q[j]-q[i]for i in range(m)for j in range(i+1,m)if t[i]==t[j]);assert max(cc)==top and cc[top]==expected;samples+=1;terms+=len(cc);coalescent+=any(t[i]==t[i+1]for i in range(m-1));ext+=len(bs)>1
for a in range(1,31):
 c,bs=form([-1,0,1],[[0,1],[1,0],[0,1]],[-a,a]);assert not c;bads+=1
assert samples>300 and ext>300
print(json.dumps(dict(exact_complete_grouped_exponential_minors=samples,confluent_patterns=coalescent,distinct_surviving_exponential_terms=terms,multiple_nonsingular_Cauchy_Binet_bases=ext,mixed_sign_even_counterexamples=bads,scope='Finite exact grouping and leading coefficient across all contributing determinants; no floating evidence of transcendence or dimension-asymptotic Sine.'),sort_keys=True))
