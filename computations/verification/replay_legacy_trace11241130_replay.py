if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import defaultdict
from math import comb
# 1127 exact simultaneous permuter and tensor constant/centered decomposition
num=0
for k in [2,3]:
 for m in range(1,5):
  words=list(product(range(k),repeat=m))
  vals={w:F(sum((j+1)*x*x for j,x in enumerate(w))%7-3) for w in words}
  perms=list(permutations(range(k)))
  pinv={w:sum(vals[tuple(p[x] for x in w)] for p in perms)/len(perms) for w in words}
  for eps in [F(1,3),F(1),F(0)]:
   lhs=F(0)
   for x,y in product(words,repeat=2):
    weight=sum((1-eps)**sum(p[a]==b for a,b in zip(x,y)) for p in perms)/len(perms)
    lhs+=vals[x]*vals[y]*weight
   rhs=F(0)
   for bits in product([0,1],repeat=m):
    v=pinv.copy()
    for j,bit in enumerate(bits):
     e={w:sum(v[w[:j]+(x,)+w[j+1:]] for x in range(k))/k for w in words}
     v={w:v[w]-e[w] if bit else e[w] for w in words}
    sq=sum(x*x for x in v.values())
    if sum(bits)==1:assert sq==0
    rhs+=(k-eps)**(m-sum(bits))*(-eps)**sum(bits)*sq
   assert lhs==rhs
   num+=1
print('alternating invariant controls',num)
# 1126 temporal primitive for scalar cyclic sequences
num=0
for n in range(2,11):
 for H in range(2,n+1):
  B=list(range(n))
  bar=[sum(B[(i-j)%n] for j in range(H))/F(H) for i in range(n)]
  C=[sum(F(H-j-1,H)*B[(i-j)%n] for j in range(H-1)) for i in range(n)]
  assert all(B[i]-bar[i]==C[i]-C[(i-1)%n] for i in range(n))
  num+=1
print('temporal coboundary controls',num)
# 1128 Poisson combination rational exact positivity, r=1/(...), cos rational
num=0
for r,c in product([F(i,20) for i in range(1,20)],[F(i,10) for i in range(-10,11)]):
 A=(r+r**-1)/2; sh=(r**-1-r)/2; A2=2*A*A-1
 P=sh/(A-c);P2=2*sh*A/(A2-c)
 J=2*P-P2
 assert J==2*sh*(A-1)*(A+1+c)/((A-c)*(A2-c))
 assert J>=0
 num+=1
print('positive smoothing identities',num)
# 1130 normalized tent convolution and second difference bound
num=0
for K in range(1,101):
 t={m:F(K+1-abs(m),K+1) for m in range(-K,K+1)}
 norm=sum(v*v for v in t.values())
 c={m:sum(v*t.get(m-i,0) for i,v in t.items())/norm for m in range(-2*K,2*K+1)}
 assert c[0]==1 and all(c[m]==c[-m] and 0<=c[m]<=1 for m in c)
 vals=lambda m:c.get(m,0)
 assert max(abs(vals(m+1)-vals(m)) for m in range(-2*K-2,2*K+2))<=F(3,K)
 assert max(abs(vals(m+2)-2*vals(m+1)+vals(m)) for m in range(-2*K-2,2*K+2))<=F(6,K*K)
 g=lambda m:vals(m)*abs(m)
 assert sum(abs(g(m+2)-2*g(m+1)+g(m)) for m in range(-2*K-2,2*K+2))<20
 num+=1
print('Jackson finite differences',num)
