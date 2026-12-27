if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,ceil
import sympy as sp
# 1432 exact degree group coverage independently of factor cert.
D=[[(1,1),(2,2),(25,25),(215,215),(1053,1053)],[(1,2),(2,4),(14,14),(29,29),(45,45),(119,119),(440,440),(643,643)],[(1,1),(2,2),(6,6),(7,7),(37,37),(48,48),(1195,1195)]]
assert all(sum(t for d,t in groups)==1296 for groups in D)
residual=[];maxd=0;large=0
for triple in product(*D):
 ds=[a[0] for a in triple];rels=[d//gcd(d,lcm(*[ds[j] for j in range(3) if j!=i])) for i,d in enumerate(ds)]
 if max(rels)>=4:large+=1
 else:
  residual.append(tuple(ds));maxd=max(maxd,triple[0][1]*triple[1][1]*triple[2][1])
assert large==267 and len(residual)==13 and maxd==196
x,y,z=sp.symbols('x y z')
w=x*y+3;u=y*z+5;v=z*x+7
K=u*sp.diff(w,y)-v*sp.diff(w,x)+w*(sp.diff(v,x)-sp.diff(u,y))+v*sp.diff(u,z)-u*sp.diff(v,z)
# independent exterior derivative coefficient via antisymmetrized coordinate cyclic sum
alpha=[u,v,w];coords=[x,y,z]
cyclic=sum(alpha[i]*(sp.diff(alpha[(i+2)%3],coords[(i+1)%3])-sp.diff(alpha[(i+1)%3],coords[(i+2)%3])) for i in range(3))
assert sp.expand(K-cyclic)==0
# 1433 crossed exponent and sample budgets, exact equality of reference scale exponents.
Ap,Am,tp,tm=map(F,['.52','.51','.47','.47'])
assert Ap+Am>1 and tp+Am<1 and tm+Ap<1 and tp+tm<1
assert F(3,2)*(tp+tm)+min(tp,tm)>F(3,2)
assert (Ap-tp+Am-tm)/(1-tp-tm)>1
# 1434 mesh exponent (2/3)*log7/log5<1 exactly
assert 7**2<5**3
# 1435 mod-two path pairing rank 34 and null vector
def rank2(A):
 A=[list(row) for row in A];k=0
 for j in range(len(A[0])):
  i=next((i for i in range(k,len(A)) if A[i][j]%2),None)
  if i is None:continue
  A[k],A[i]=A[i],A[k]
  for i in range(len(A)):
   if i!=k and A[i][j]%2:A[i]=[(a+b)%2 for a,b in zip(A[i],A[k])]
  k+=1
  if k==len(A):break
 return k
A=[[int(abs(i-j)==1) for j in range(35)] for i in range(35)]
assert rank2(A)==34
# independent endpoints parity for all pair arcs relative to chain
for i in range(36):
 for j in range(i+1,36):
  c=[int(i<=k<j) for k in range(35)]
  for k in range(35):
   assert sum(A[k][h]*c[h] for h in range(35))%2==len({i,j}&{k,k+1})%2
# 1436 finite roof coboundary telescoping and overshoot at discrete stops.
p=[F(2),F(3),F(4),F(5)];h=[F(0),F(2),F(-1),F(3)]
g=[h[(i+1)%4]-h[i] for i in range(4)]
checks=0
for start in range(4):
 for H in range(1,60):
  a=0;n=0
  while a<H:a+=p[(start+n)%4];n+=1
  b=0;m=0
  while b<H:m+=1;b+=p[(start-m)%4]
  assert sum(g[(start+j)%4] for j in range(-m,n))==h[(start+n)%4]-h[(start-m)%4]
  assert 0<=a-H<max(p) and 0<=b-H<max(p)
  checks+=1
# 1437 Schur geometric tail over bounded bins (rational 2^-β with β=1).
for K in range(2,20):
 for M in range(0,2*K+2):
  maxrow=max(sum(F(1,2**(k+l)) for l in range(-K,K+1) if k+l>=M) for k in range(-K,K+1))
  assert maxrow<=F(2,2**M)
# 1438 good scale digit hole margin and dyadic prefix decomposition count
for M in range(12,100):
 # d=2; use rational stricter lower 1/sqrt2>7/10; 2*c_d=1/(4sqrt2)<1/4
 assert F(1,M)+F(1,4)<F(7,10)
for m in range(1,500):
 for n in range(m+1):
  parts=[i for i in range(n.bit_length()) if n>>i&1]
  assert sum(2**i for i in parts)==n
print('1432 group coverage',large,len(residual),maxd,'contact algebra PASS')
print('1433 crossed exponents; 1434 mesh margin; 1435 mod-two rank34 and all pair intersections PASS')
print('1436 exact roof stop checks',checks,'1437 Schur tails; 1438 digit margin and dyadic prefixes PASS')
