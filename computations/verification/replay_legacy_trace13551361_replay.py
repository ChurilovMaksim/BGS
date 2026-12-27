if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from math import prod,comb
# 1355 exact rational orthogonal two-site scattering trace occupation Parseval.
a,b=F(3,5),F(4,5); M=((a,b),(-b,a))
def convolve(x,y,n):
 return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(n)]
for m in range(1,10):
 C=defaultdict(F)
 for w in product(range(2),repeat=m):
  C[w.count(0)]+=prod(M[w[j]][w[(j+1)%m]] for j in range(m))
 lhs=sum(x*x for x in C.values())
 c=[a]+[-b*b*a**(j-1) for j in range(1,m)]
 power=[F(1)]+[F(0)]*(m-1)
 expect=0
 for k in range(1,m+1):
  power=convolve(power,c,m)
  expect+=2*F(m,k)*power[m-k]**2
 assert lhs==expect
# geometric c coefficients mass and degree mean exact
assert a*a+b**4/(1-a*a)==1
assert b**4/(1-a*a)**2==1
# 1356 rooted positive marker gap composition identity, all m<=11 subsets.
count=0
for m in range(1,12):
 for k in range(1,m+1):
  actual=defaultdict(int); predicted=defaultdict(int)
  for mark in combinations(range(m),k):
   for r in range(k):
    cyc=mark[r:]+tuple(x+m for x in mark[:r])+(mark[r]+m,)
    g=tuple(cyc[j+1]-cyc[j] for j in range(k));actual[g]+=1
   count+=1
  for cuts in combinations(range(1,m),k-1):
   x=(0,)+cuts+(m,);g=tuple(x[j+1]-x[j] for j in range(k));predicted[g]=m
  assert actual==predicted
# 1357 graph repeated rank and ambiguity by exact binary words, cyclic shifts.
ambiguity=0
for m in range(2,9):
 for w in product(range(2),repeat=m):
  for s in range(1,m):
   neq=sum(w[j]!=w[(j+s)%m] for j in range(m))
   parent=list(range(m))
   def root(i):
    while parent[i]!=i:i=parent[i]
    return i
   for j in range(m):
    if w[j]==w[(j+s)%m]:parent[root(j)]=root((j+s)%m)
   assert m-len(set(root(j) for j in range(m)))>=m//2-neq
   ambiguity+=1
# 1358 opposite-order overlap exact path sum for H=2 and tiny clock m=4..6.
def weight(w):
 return prod(M[w[j]][w[(j+1)%len(w)]] for j in range(len(w)))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mp(A,r):
 B=((F(1),F(0)),(F(0),F(1)))
 for _ in range(r):B=mm(B,A)
 return B
P=tuple(tuple(x*x for x in row) for row in M)
E3=tuple(tuple(P[i][j]*M[i][j] for j in range(2)) for i in range(2))
for m in range(4,7):
 r=m-2;U=mp(M,r);W=mp(M,r-1)
 simple=restricted=F(0)
 for s,t in product(product(range(2),repeat=m),repeat=2):
  if s[:2]!=t[1:3] or s[1:3]!=t[:2]:continue
  value=weight(s)*weight(t);simple+=value
  if s[2]!=t[3] and s[3]!=t[2]:restricted+=value
 assert simple==sum(P[x][y]*P[y][x]*U[x][x]*U[y][y] for x,y in product(range(2),repeat=2))
 # H=2 fixes a=y,b=x
 q=sum(P[x][y]*P[y][x]*(U[x][x]-M[x][y]*W[y][x])*(U[y][y]-M[y][x]*W[x][y]) for x,y in product(range(2),repeat=2))
 assert restricted==q
# 1361 support hexagon independent integer extremal checks; resultant degree.
support=[(u,v) for v in (-1,0,1) for u in range(-9,10) if abs(u)+abs(v)<=9]
ab=[(3*u+2*v,4*u+3*v) for u,v in support]
assert max(abs(u) for u,v in ab)==27 and max(abs(v) for u,v in ab)==36
assert max(abs(u+v) for u,v in ab)==63 and max(abs(u-v) for u,v in ab)==9
assert 17+2*(27+17*36)+63+9==1367
assert 1+2*(27+36)-63-9==55
assert 1367-55-2-14==1296
print('1355 exact occupation moments m=1..9; geometric mass and mean PASS')
print('1356 rooted compositions',count)
print('1357 equality graph checks',ambiguity)
print('1358 opposite overlap exact clocks 4..6; 1361 resultant degree bound PASS')
