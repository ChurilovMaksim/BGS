if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, comb
from collections import Counter

def mult(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b): c[i+j]+=x*y
 return c

def cls(g):
 seen=set(); c=Counter()
 for i in range(len(g)):
  if i not in seen:
   j=i; k=0
   while j not in seen:
    seen.add(j); k+=1;j=g[j]
   c[k]+=1
 return tuple(sorted(c.items()))
def count_formula(c):
 n=sum(q*k for q,k in c)
 p=[1];den=1
 for q,k in c:
  v=[(-1)**j*comb(q,j) for j in range(q)] + [0]
  for _ in range(k):p=mult(p,v)
  den*=q**k*factorial(k)
 return Q(factorial(n),den)*sum(Q(x,i+1) for i,x in enumerate(p))
counts=0;tested=0
for n in range(2,9):
 hist=Counter(); classes=set()
 for g in permutations(range(n)):
  if any(i==g[i] for i in range(n)):continue
  c=cls(g);classes.add(c)
  if len(cls(tuple(g[(i+1)%n] for i in range(n))))==1 and cls(tuple(g[(i+1)%n] for i in range(n)))==((n,1),):hist[c]+=1
  tested+=1
 for c in classes: assert count_formula(c)==hist[c];counts+=1
# matching packing algebra and lower support exponent
for m in range(4,80):
 for s in range(2,8,2):
  for L in range(1,5):
   if 2*s*L>m:continue
   P=Q(1)
   for j in range(1,2*s):P*=1-Q(2*s*L-j,m)
   A=Q(m*m,2*s)*comb(m-2*s*L+2*s-1,2*s-1)*Q(factorial(2*s),2**s*factorial(s+1))
   assert A==m*P*Q(m*m,2)**s/factorial(s+1)
   assert 0<=1-P<=Q(4*s*s*L,m)
# exact constants
assert 172**100*5829**99<1000**199
assert 5829**199*1000<5828**200
assert 5829**99*1000<5828**100
assert Q(18,100)**3*Q(5829,1000)**2<1
assert Q(18,100)*Q(5829,1000)/5<1
print('explicit derangements',tested,'cycle class counts',counts,'packing + critical contractions PASS')
