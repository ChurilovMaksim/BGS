if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial
import random
rng=random.Random(1074)
# 1068 exact geometric lower for allowed mark count; error offsets represented separately.
assert F(1,14)-F(7,100)==F(1,700)>F(1,1000)
n=0
for g1,g2,g3,h1,h2 in product(range(-2,4),repeat=5):
 h3=g1+g2+g3-h1-h2
 if all(min(a,b)<=0 for a,b in zip([g1,g2,g3],[h1,h2,h3])):
  assert sum(abs(a-b)for a,b in zip([g1,g2,g3],[h1,h2,h3]))>=2*(g1+g2+g3)
  n+=1
print("1068 confined gap margin and order-preserving variation",n)
# 1069 conductor depth locks by exact small integer powers
p=41
def m2(a,b):return [[sum(a[i][k]*b[k][j]for k in range(2))for j in range(2)]for i in range(2)]
n=0
for e in [1,2,3]:
 N=p**e; S=[[3,4],[2,3]];A=[[1,0],[0,1]]
 for d in range(1,400):
  A=[[v%N for v in row]for row in m2(A,S)]
  v=0
  if d%5==0:
   v=1
   d0=d
   while d0%p==0:v+=1;d0//=p
  # compute fixed kernel of S^d-I on 41G through common divisor of all four entries.
  from math import gcd
  G=gcd(gcd(gcd(gcd(A[0][0]-1,A[0][1]),A[1][0]),A[1][1]-1),p**max(e-1,0))
  assert G==p**min(e-1,v),(e,d,A,G,v)
  assert G*G<=p*p*(1+d)**2
  n+=1
print("1069 depth lock valuations",n)
# 1070 exact symbol bounds via simple endpoint estimates; minimum reflected tail gap.
assert 1-F(22,100)-F(2,100)==F(76,100)
assert F(24,1)<F(1,10)+F(49,2)*(1-F(2,100))
assert F(1,10)+F(49,2)*(1+F(2,100))<26
assert 26*F(35,1000)**2<F(32,1000)
assert F(35,1000)/F(22,7)*F(128,1000)**2>F(18,100000)
print("1070 minimum rail and reflected tail strict rational bounds")
# 1072 exact interpolation polynomial row bound and Pell clock weight
nodes=[-15,-11,-3,-1,1,3,11,15]
def pmul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return c
for a in nodes:
 pol=[F(1)]
 for b in nodes:
  if a!=b:pol=pmul(pol,[F(-b,a-b),F(1,a-b)])
 assert sum(abs(x)for x in pol)<=16**7
 for b in nodes:assert sum(c*b**j for j,c in enumerate(pol))==(a==b)
s=F(60,41);assert 16*(1-4*abs(s-F(3,2)))**2==F(19600,1681)
print("1072 Vandermonde margin and Pell weight")
# 1073 exact rational Ward colligation, rational orthogonal W via Householder factors.
def transpose(a):return [list(x)for x in zip(*a)]
def mul(a,b):return [[sum(x*y for x,y in zip(row,col))for col in zip(*b)]for row in a]
def add(a,b):return [[x+y for x,y in zip(row,col)]for row,col in zip(a,b)]
def sc(t,a):return [[t*x for x in row]for row in a]
def eye(n):return [[F(i==j)for j in range(n)]for i in range(n)]
def inv(a):
 n=len(a);a=[row+eye(n)[i]for i,row in enumerate(a)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]); a[i],a[j]=a[j],a[i]
  v=a[i][i];a[i]=[x/v for x in a[i]]
  for j in range(n):
   if j==i:continue
   v=a[j][i];a[j]=[x-v*y for x,y in zip(a[j],a[i])]
 return [row[n:]for row in a]
n=0
for d in range(3,8):
 for seed in range(12):
  W=eye(d)
  for _ in range(3):
   a=[F(rng.randrange(-4,5))for _ in range(d)]
   if not any(a):continue
   H=add(eye(d),sc(-2/sum(x*x for x in a),[[x*y for y in a]for x in a]))
   W=mul(W,H)
  assert mul(transpose(W),W)==eye(d)
  for k in range(1,d):
   D=[row[:k]for row in W[:k]];C=[row[k:]for row in W[:k]];B=[row[:k]for row in W[k:]];A=[row[k:]for row in W[k:]]
   z=F(2,3);R=inv(add(eye(d-k),sc(-z,A)))
   assert add(add(R,transpose(R)),sc(-1,eye(d-k)))==mul(mul(transpose(R),add(eye(d-k),sc(-z*z,mul(transpose(A),A)))),R)
   Fz=add(sc(z,D),sc(z*z,mul(mul(C,R),B)))
   L=sc(z*z*(1-z*z),mul(mul(mul(C,R),transpose(R)),transpose(C)))
   assert L==add(sc(z*z,eye(k)),sc(-1,mul(Fz,transpose(Fz))))
   n+=1
print("1073 Ward/flux exact rational colligations",n)
# 1074 disk lower triangle and real near-zero inequality with rational complex samples.
n=0
for s in [F(3,5),F(7,10),F(9,10),F(1)]:
 for x,y in product(range(-4,5),repeat=2):
  # real and imaginary deviations in residual disk
  u=F(x,4)*(1-s);v=F(y,4)*(1-s)
  if u*u+v*v>(1-s)**2:continue
  assert (s+u)**2+v*v>=(2*s-1)**2
  n+=1
print("1074 positive disk bound at zero frequency",n)
