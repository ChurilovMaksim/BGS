#!/usr/bin/env python3
"""Independent exact finite constituent controls for TRACE1861--1864."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,comb
from random import Random
import json
rng=Random(20261228);C=Counter()
def ck(key,cond):
 if not cond:raise AssertionError(key)
 C[key]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(dot(row,col)for col in zip(*B))for row in A)
def mv(A,x):return tuple(dot(row,x)for row in A)
def ma(A,B):return tuple(tuple(a+b for a,b in zip(x,y))for x,y in zip(A,B))
def ms(A,s):return tuple(tuple(s*a for a in row)for row in A)
def mp(n):
 z=I;A=L
 while n:
  if n&1:z=mm(z,A)
  n//=2;A=mm(A,A)
 return z
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def centered(x):return x-((x+F(1,2))//1)
def step(x):
 y=mv(L,x);z=tuple(centered(a)for a in y)
 return z,tuple(a-b for a,b in zip(z,y))
def trajectory(x,m):
 out=[]
 for _ in range(m):x,n=step(x);out.append(n)
 return x,tuple(out)
# TRACE1861 full small mixed denominator block (no fixed prime support).
for Q in range(2,17):
 J=1
 while 5**J<=3*Q*Q:J+=1
 t=2*J; words={}
 for d in range(1,Q+1):
  for a,b in product(range(d),repeat=2):
   if gcd(gcd(a,b),d)!=1:continue
   x=(centered(F(a,d)),centered(F(b,d)))
   _,word=trajectory(x,t)
   ck('mixed denominator injective block',word not in words or words[word]==x)
   words[word]=x
   ck('centered carry alphabet',all(max(map(abs,n))<=4 for n in word))
   if any(x):ck('nonzero bounded-order excludes all-zero word',any(any(n)for n in word))
 ck('unique zero word identifies zero point',words.get(((0,0),)*t)==(0,0))
 for j in range(1,t+1):
  count=sum(sum(any(n)for n in w)==j for w in words)
  ck('mixed word binomial-alphabet cardinal bound',count<=comb(t,j)*80**j)
# Exact cyclic orbit carry transfer on rational torus, arbitrary lags.
def orbit(x):
 o=[x];z,_=step(x)
 while z!=x:
  o.append(z);z,_=step(z)
  if len(o)>100000:raise AssertionError('orbit cap')
 return o
def dist(x):return max(map(abs,x))
def sigma(o):return sum(any(step(x)[1])for x in o)
for Q in [5,7,11,13,17,19,23,41,43,65,123]:
 for _ in range(8):
  x=tuple(centered(F(rng.randrange(Q),Q))for _ in range(2));o=orbit(x);m=len(o);sa=sigma(o);mass=sum(map(dist,o))
  ck('integer carry Green comparison',mass<=8*sa and sa<=8*mass)
  for _ in range(6):
   lags=[(rng.randrange(m),rng.choice([-2,-1,1,2]))for _ in range(4)]
   B=sum(abs(c)for j,c in lags)
   ys=[tuple(centered(sum(c*o[(i+j)%m][q]for j,c in lags))for q in range(2))for i in range(m)]
   sb=sigma(ys);mb=sum(map(dist,ys))
   ck('cyclic polynomial orbit wrap subadditivity',mb<=B*mass)
   ck('carry transfer budget',sb<=8*B*mass<=64*B*sa)
# TRACE1862 exact full binary periodic word reconstruction, no approximation to sqrt2.
def inv2(A,x):
 a,b=A[0];c,d=A[1];den=det(A)
 return F(d*x[0]-b*x[1],den),F(-c*x[0]+a*x[1],den)
for m in range(1,14):
 powlist=[mp(j)for j in range(m)]
 A=ma(I,ms(mp(m),-1));seen=set();count=Counter()
 for bits in product((0,1),repeat=m):
  rhs=[0,0]
  for j,b in enumerate(bits):
   if b:
    v=mv(powlist[m-1-j],(1,-1));rhs[0]+=v[0];rhs[1]+=v[1]
  x=inv2(A,rhs)
  ck('binary periodic root in half-open chart',all(-F(1,2)<=u<F(1,2)for u in x))
  ck('binary injective rooted word',x not in seen);seen.add(x)
  y=x
  for b in bits:
   y=mv(L,y);y=(y[0]+b,y[1]-b)
   ck('binary Green orbit stays in exact centered chart',-F(1,2)<=y[0]<=0 and abs(y[1])<F(1,2))
  ck('binary exact periodicity',y==x)
  z,word=trajectory(x,m);ck('binary word recovered exactly',z==x and word==tuple((b,-b)for b in bits))
  if all(bits):ck('binary all-one negative half-seam retained',x==(-F(1,2),0))
  count[sum(bits)]+=1
 for k in range(m+1):ck('binary exact sphere cardinality',count[k]==comb(m,k))
# Finite correlation Parseval algebra via group characters exact Fourier coefficient convolution.
for n in range(3,41):
 for _ in range(12):
  # real signed roots suffice for exact W and nontrivial cancellation.
  beta=[rng.randrange(-5,6)for i in range(n)]
  c=[sum(beta[(i+a)%n]*beta[i]for i in range(n))for a in range(n)]
  W=[sum(abs(beta[(i+a)%n]*beta[i])for i in range(n))for a in range(n)]
  for a in range(n):
   ck('signed inner correlation reflection',c[a]==c[-a%n] and W[a]==W[-a%n])
   ck('positive overlap dominates signed',abs(c[a])<=W[a]<=c[0])
  # constant coefficient in Fourier fourth moment, exactly equals l2(C).
  mean4=sum(c[a]*c[-a%n]for a in range(n));ck('exact all-character Parseval fourth moment',mean4==sum(x*x for x in c))
  # exact finite Cauchy over a selected displacement set; no root mask independence.
  S=[a for a in range(n)if rng.choice((True,False))]
  ck('common Fourier error sqrt cardinality',sum(abs(c[a])for a in S)**2<=len(S)*sum(c[a]**2 for a in range(n)))
# TRACE1863 exact budget/floor checks, with directed rational logarithms.
def log_bounds(x,terms=60):
 u=(x-1)/(x+1);lo=sum(2*u**(2*j+1)/F(2*j+1)for j in range(terms));tail=2*u**(2*terms+1)/((2*terms+1)*(1-u*u))
 return lo,lo+tail
lo2,hi2=log_bounds(F(2));lo3,hi3=log_bounds(F(3));lo8,hi8=3*lo2,3*hi2;lo81,hi81=4*lo3,4*hi3
lo42,hi42=log_bounds(F(50,21))
ck('directed logarithm bounds',hi81<F('4.395') and hi2<F('.694') and lo8>F('2.079') and lo42>F('.867'))
ck('exact Dyson exponent guard',F(11,4)**162<10**72)
ck('directed hyperbolic 3-edge radius',F(1,1)/F('5.8')**3<F('.006'))
ck('primitive off-diagonal mass constant',F('.415')**2*F('2.415')<F('.42'))
for N in list(range(2000,2401))+[41**n for n in range(3,34)]:
 J=N//25;R=2*(J+4)
 ck('larger clean aperture actual radius',F('.006')*N+F(3,2)*J<R)
 ck('strict lifted no-alias inequality',F(3,2)*(7*R+J)<N)
 ck('unique centered representative',F(3,2)*R<F(N,2))
 ck('8R weight comparison',8*R<N)
 ck('exact total jump exponential floor',(F('.72')-F('0.00000004')-F('.71'))*N>=18)
for D,A,e,prim in [(F(2),81,F('.12'),True),(F(2),2,F('.70'),True),(F(1,4),81,F('.30'),False),(F(1,4),81,F('.19'),True)]:
 M=hi81 if A==81 else hi2
 for j in range(1,501):
  rho=F(j,100000)
  H=e*M+2*rho
  ck('rooted entropy contraction strict margin',H+8*rho<(1-e)*lo8)
  ck('rooted common-cutoff half-entropy margin',H*D/2<F('.71'))
  ck('full prefix prefactor entropy strict margin',H+10*rho<(1-e)*lo8-F('.01'))
  if prim:ck('distinct primitive same-root exclusion margin',H<lo42-F('.01'))
# finite interval certificates for cyclic binary words of moderate length
def covers(word,K,q):
 m=len(word);runs=[]
 if all(x==0 for x in word):return m>=m-K and q>=1
 start=next(i for i,v in enumerate(word)if v)
 count=0
 for j in range(1,m+1):
  if word[(start+j)%m]==0:count+=1
  elif count:runs.append(count);count=0
 return sum(sorted(runs,reverse=True)[:q])>=m-K
for m in range(3,11):
 for K in range(1,m):
  for q in range(1,min(3,m)+1):
   s=sum(covers(word,K,q)for word in product((0,1),repeat=m)if any(word))
   ck('cyclic zero-interval certificate count',s<=(q+1)*(m+1)**(2*q)*2**K)
# TRACE1864 independent exact transport arithmetic, reference regular or six-clock,
# no floating decisions. Cyclic roots of order 6 have rational cosine table.
cos2=(2,1,-1,-2,-1,1)
def trace_sq(coefs,m):
 return F(sum(a*b*cos2[(m*(i-j))%6]for i,a in enumerate(coefs)for j,b in enumerate(coefs)),2)
for N in [6,12,18,24,30,36,48,60]:
 y=[F(j*N,6)for j in range(6)for _ in range(N//6)]
 B=F(N,6);J=0
 while 2**J<F(N,4):J+=1
 yy=Counter(int(6*v/N) for v in y)
 for _ in range(20):
  x=[F(rng.randrange(6)*N,6)for v in y]
  xx=Counter(int(6*v/N)for v in x)
  cc=[xx[j]-yy[j]for j in range(6)]
  s=[min(abs(a-b),N-abs(a-b))for a,b in zip(x,y)]
  W=sum(s)/N;DP=sum(trace_sq(cc,m)/m for m in range(1,(N+3)//4))
  ck('exact six-root finite harmonic transport',DP/N<=(558*J+198*B)*W)
  for K in [1,2,4,8,16,32,64]:
   t=F(N,K);source=Counter();dest=Counter();Lsum=F(0);S=0
   for a,b,d in zip(x,y,s):
    if d>t/4:
     S+=1;Lsum+=d;source[int(b/t)%K]+=1;dest[int(a/t)%K]+=1
   Q0=sum(n*n for n in source.values());Q1=sum(n*n for n in dest.values())
   ck('long arcs source occupancy',Q0<=(t+B)*S)
   ck('long arcs destination squared occupancy',Q1<=2*(t+B)*S+4*Lsum)
   hs=[min(4*d*d/t,d)for d in s]
   total=sum(trace_sq(cc,m)/m for m in range(K,2*K))
   ck('exact full-octave bound incl t<1',total<=(558+396*B/t)*sum(hs))
for N in range(5,501):
 ks=[];K=1
 while 4*K<N:ks.append(K);K*=2
 ck('dyadic inverse first sum',sum(F(k,N)for k in ks)<F(1,2))
 ck('dyadic inverse second sum',sum(F(k*k,N*N)for k in ks)<F(1,12))
for _ in range(20000):
 t=F(rng.randrange(1,200),rng.randrange(1,50));a=F(rng.randrange(100),rng.randrange(1,40));b=F(rng.randrange(100),rng.randrange(1,40))
 s0=(a+b)*F(rng.randrange(100),100)
 ck('mixed RMS-L1 min cost inequality',min(4*s0*s0/t,s0)<=2*(4*a*a/t+b))
# Literal n=33 arithmetic exactly, not reevaluation of the source matching.
N=41**33
ck('literal integer dyadic octave count',4*2**174<N<4*2**175)
v=8*(279+33*265)*F('.233')**2+2*(558*175+198*265)*F('.01614')
ck('exact n33 reported transport cost',v==F('8765.105088'))
ck('exact outward root bounds',v<F(937,10)**2 and 14<F(15,4)**2 and (F(937,10)+F(15,4))**2<9500)
print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(sorted(C.items())),'arithmetic':'exact integers, Fraction, directed rational log enclosures','native_asymptotic_simulated':False},sort_keys=True))
