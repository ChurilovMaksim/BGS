from itertools import product
from fractions import Fraction as F
from math import isqrt,gcd
from random import Random
R=Random(231819)
counts={}
def req(name,cond):
 if not cond: raise RuntimeError(name)
 counts[name]=counts.get(name,0)+1
def matmul(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
I=((1,0),(0,1))
def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
# Rational field a+b sqrt(D), exact signs; no floating point.
def sign(a,b,D):
 if a==0:return (b>0)-(b<0)
 if b==0:return (a>0)-(a<0)
 if a>0 and b>0:return 1
 if a<0 and b<0:return -1
 n=a*a-D*b*b
 return ((n>0)-(n<0))*(1 if a>0 else -1)
def floor_quad(a,b,D):
 # |sqrt(D)|<isqrt(D)+1; safe rational bounds, binary search.
 v=(abs(a)+abs(b)*(isqrt(D)+1))
 lo,hi=-int(v)-2,int(v)+2
 while hi-lo>1:
  mid=(lo+hi)//2
  if sign(a-mid,b,D)>=0:lo=mid
  else:hi=mid
 return lo
for q in range(3,26):
 L=((q,-1),(1,0));D=q*q-4
 C=tuple(tuple(q*I[i][j]-2*L[i][j] for j in range(2)) for i in range(2))
 req('C^2=DI',matmul(C,C)==((D,0),(0,D)))
 req('adjugate determinant',matmul(C,adj(C))==((-D,0),(0,-D)))
 for v in product(range(-8,9),repeat=2):
  if v==(0,0):continue
  cv=mv(C,v);Q=[(F(v[j],2),F(cv[j],2*D)) for j in range(2)]
  A=[(a-floor_quad(a+F(1,2),b,D),b) for a,b in Q]
  req('nonintegral projection',any(a or b for a,b in A))
  # Multiply by 2D to obtain integer coefficients, norm nonzero.
  for a,b in A:
   if a==0 and b==0:continue
   a*=2*D;b*=2*D
   req('cleared nonzero integer norm',a.denominator==b.denominator==1 and abs(a*a-D*b*b)>=1)
  u=v;m=tuple(2*x for x in mv(adj(C),u))
  req('adjugate torus rotation',all(x%2==0 for x in m) and mv(C,m)==tuple(-2*D*x for x in u))
 for M in (2,3,4,5,8,13,21,34,55,89,144,233):
  pair=None
  for n in range(1,M+1):
   p0=isqrt(D*n*n)
   for p in (p0,p0+1):
    if (p*M-1)**2<=D*(n*M)**2<=(p*M+1)**2:
     pair=p,n;break
   if pair:break
  req('Dirichlet pair exists',pair is not None);p,n=pair;g=gcd(p,n);p//=g;n//=g
  req('reduced error',gcd(p,n)==1 and (p*M-1)**2<=D*(n*M)**2<=(p*M+1)**2)
  req('reduced badly approximable denominator',(2*(isqrt(D)+1)+1)*n>=M)
  req('reduced exact grid',len({j*p%n for j in range(n)})==n)
# exact finite analogue: arbitrary strictly positive product law, signed
# factor preserved by vertical shifts. Use actual pointwise ratio for
# each joint translate instead of a loose global uniform ratio.
for p,k in ((3,2),(5,2),(3,3),(3,4),(5,3)):
 for signs in product((-1,1),repeat=k):
  weights=[[R.randrange(1,15) for _ in range(p)] for i in range(k)]
  free=list(product(range(p),repeat=k-1))
  for t in range(p):
   def last(x):return (signs[-1]*(t-sum(s*z for s,z in zip(signs,x))))%p
   def mass(x):
    v=1
    for i,z in enumerate(tuple(x)+(last(x),)):v*=weights[i][z]
    return v
   masses={x:mass(x) for x in free};Z=sum(masses.values())
   for shift in free:
    m=shift+((-signs[-1]*sum(s*z for s,z in zip(signs,shift)))%p,)
    req('exact signed shift',sum(s*z for s,z in zip(signs,m))%p==0)
    K=F(1)
    for i in range(k):
     K*=max(max(F(weights[i][(z+m[i])%p],weights[i][z]),F(weights[i][z],weights[i][(z+m[i])%p])) for z in range(p))
    for x in free:
     y=tuple((a+b)%p for a,b in zip(x,shift))
     req('factor last translation',(last(y)-last(x)-m[-1])%p==0)
     req('conditional RN',1/K<=F(masses[y],masses[x])<=K)
   # Every translate of a singleton partitions fibre; all have mass >= A/K0 and <= A*K0.
   K0=F(max(masses.values()),min(masses.values()))
   for x in free:
    a=F(masses[x],Z)
    req('packing and covering',1/(K0*len(free))<=a<=K0/len(free))
# use rational extreme oscillation margin without transcendental dependence (H>1).
delta=F(6,10**70);b=1/(1+F(1,10**70))
req('native gamma margin',b*(1-2*delta)>1-F(1,10**68))
# Compare exact squared rounding bound on rational grid.
for d in [F(j,17) for j in range(0,60)]:
 for e in [F(j,31) for j in range(0,45)]:
  req('rounding Gaussian square',max(d-e,0)**2>=d*d/2-e*e)
print('PASS independent exact integer/rational checks',sum(counts.values()),counts)
