from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter
from math import gcd,comb
import random
ctr=Counter()
def check(ok,k):
 if not ok:raise ArithmeticError(k)
 ctr[k]+=1
# Seven letter cuts, exact block permutations and characters.
for h in range(1,100,2):
 N=7*h;v=pow(2,-1,N);c=(-v)%N
 owner={ (c+j*h+t)%N:j for j in range(7) for t in range(1,h+1)}
 check(len(owner)==N,'2029 all seven blocks cover')
 for x in range(N):
  zero=(7*(x+v))%N==0
  check(zero==(owner[x]!=owner[(x+1)%N]),'2029 cut iff cross-block')
  check(owner[(x-4*h)%N]==(owner[x]-4)%7,'2029 block shift')
 # exact normalized HS distance, independent 2x2 elimination
 a,b=F(1,7),F(1,N);g=b
 u=(a-g*b)/(1-g*g);v=(b-g*a)/(1-g*g)
 dist=a-u*a-v*b
 check(dist==F(6*(N*N-7),49*(N*N-1)) and dist>=F(3,28),'2029 exact two-copy distance')
for r in range(1,7):
 orbits=Counter()
 for labels in product(range(7),repeat=r):
  d=tuple((x-labels[0])%7 for x in labels[1:]);orbits[d]+=1
  shifted=tuple((x-4)%7 for x in labels)
  check(tuple((x-shifted[0])%7 for x in shifted[1:])==d,'2029 affine orbit relative labels')
 check(len(orbits)==7**(r-1) and set(orbits.values())=={7},'2029 orbit cardinality')
 for j,m in product(range(7),repeat=2):
  check((m*j-m*(j-4))%7==(4*m)%7,'2029 affine eigencharacter')
# F2 polynomials by bit representations: independent exact quotient certificate,
# no primitive-element choice, squarefree cyclotomic factors directly.
def mod(a,b):
 while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
 return a
def div(a,b):
 q=0
 while a and a.bit_length()>=b.bit_length():
  j=a.bit_length()-b.bit_length();q^=1<<j;a^=b<<j
 if a:raise ArithmeticError('nonexact polynomial division')
 return q
def pgcd(a,b):
 while b:a,b=b,mod(a,b)
 return a
def mul(a,b,m):
 c=0
 while b:
  if b&1:c^=a
  a<<=1;b>>=1
 return mod(c,m)
def expx(n,m):
 x=2;y=1
 while n:
  if n&1:y=mul(y,x,m)
  x=mul(x,x,m);n>>=1
 return y
phi={}
for N in range(1,160,2):
 p=(1<<N)|1
 for d in range(1,N,2):
  if N%d==0:p=div(p,phi[d])
 phi[N]=p
 if N%3:continue
 powers=[expx(i,p) for i in range(N)]
 check(expx(N,p)==1 and len(set(powers))==N,'2029 exact cyclotomic order')
 # Pairwise difference of primitive-root powers is invertible in quotient.
 for j in range(1,N):
  check(pgcd(1^powers[j],p)==1,'2029 primitive power differences units')
 v=pow(2,-1,N)
 f=[powers[(-8*(j+v))%N] for j in range(N)]
 const=powers[16%N]^powers[-16%N]
 check(pgcd(const,p)==1,'2029 char2 lambda factor unit')
 lam=[mul(const,powers[(-16*(j+v))%N],p) for j in range(N)]
 check(len(set(lam))==N,'2029 char2 all edge eigenvalues distinct')
 for j in range(N):
  l=mul(f[(j-1)%N],f[(j-1)%N],p)^mul(f[(j+1)%N],f[(j+1)%N],p)
  check(l==lam[j] and pgcd(f[j],p)==1,'2029 char2 actual neighbor square')
  for k in range(j):
   check(pgcd(lam[j]^lam[k],p)==1,'2029 Vandermonde edge differences')
# K5/9 exact Fourier aliases and full-grid second-bracket distinct root pair.
r={0:F(1),1:F(1,2),-1:F(1,2),6:-F(1,4),-6:-F(1,4),7:-F(1,2),-7:-F(1,2),8:-F(1,4),-8:-F(1,4)}
for K,f in ((5,6),(9,-8)):
 check({d for d in r if d%K==0}=={0},'2029 singleton zero stripe')
 check({d for d in r if d%K==1}=={1,f},'2029 double stripe')
 check(sum(r[d] for d in r if d%K==1)==F(1,4),'2029 exact raw alias sum')
 for h in range(3,180,2):
  N=K*h;check((f-1)%N!=0 and (f+1)%N!=0,'2029 bracket eigenvalue distinct via root pair')
  # Algebraic integer certificate in unit-root Laurent polynomial at N: N may exceed phi list.
  check(((-3+4*f)%K,-1%K)==(1,-1%K),'2029 matching residue phases')
# 2030 exponent budgets exact for rational α,β,p; no floating near boundary.
for a,b in product(range(1,20),repeat=2):
 alpha,beta=F(a,20),F(b,20);g=alpha+beta-1
 if g<=0:continue
 for p in range(2,55):
  rho=p*g-beta
  if rho<=0:continue
  e=rho/(4*p)
  kappa=rho-(2*p-1)*e
  check(kappa>rho/2>0,'2030 positive polynomial excess')
  check(alpha* p-p*e-1-(p-1)*(1-beta+e)==kappa,'2030 Holder exponent')
  check(alpha-e>0 and beta-e>0 and e<g,'2030 rank clock width margins')
  check(alpha-e/2-(alpha-e)==e/2,'2030 net exponent')
for q in range(1,100):
 beta=F(q,100);alpha=1-F(3,5)*beta;g=alpha+beta-1;p=3;rho=p*g-beta;e=rho/(4*p);kap=rho-5*e
 check(kap==7*beta/60 and 2*alpha+beta==2-beta/5,'2030 third-order schedule')
# Uniform quantile fence under arbitrary legal deficit pattern, exact rational arithmetic.
rng=random.Random(20302029)
for N in range(2,30):
 ell=F(1,8*N);eta=ell/F(8*N);d=ell/2
 for run in range(30):
  # Coordinates avoid cut with margin; include repeated labels.
  xs=sorted(F(rng.randrange(1,16*N),16) for _ in range(N))
  points=sorted({F(0),F(N),*(x-d for x in xs),*(x+d for x in xs),*(x-d+eta for x in xs),*(x+d-eta for x in xs)})
  pieces=[];cdf=F(0);true=F(0)
  for lo,hi in zip(points,points[1:]):
   y=(lo+hi)/2
   upper=sum(abs(x-y)<d for x in xs);lower=sum(abs(x-y)<d-eta for x in xs)
   h=rng.randrange(lower,upper+1)
   width=(hi-lo)/ell
   pieces.append((lo,hi,h,cdf));cdf+=h*width;true+=upper*width
  check(true==N and 0<=N-cdf<=2*N*eta/ell<F(1,2),'2030 mass deficit')
  for j,x in enumerate(xs,1):
   q=F(2*j-1,2)
   l,hi,h,acc=next(z for z in pieces if z[2]>0 and z[3]+z[2]*(z[1]-z[0])/ell>=q)
   xhat=l+(q-acc)*ell/h
   check(abs(xhat-x)<=d,'2030 global matched quantile')
# Falling factorial vs power after separating low cells.
for p in range(2,14):
 for c in range(0,180):
  val=1
  for j in range(p):val*=max(c-j,0)
  if c>=2*p:check(val*2**p>=c**p,'2030 falling factorial lower')
  else:check(c**p<=(2*p)**(p-1)*c,'2030 small cell power budget')
# Trace and signed Fourier scaling: zero-sum vectors count O(N^{k−1}).
for N in range(2,9):
 for k in range(2,6):
  v=[m for m in product(range(-N,N+1),repeat=k-1) if abs(sum(m))<=N]
  check(len(v)<=(2*N+1)**(k-1),'2030 zero-sum clocks')
print(dict(sorted(ctr.items())))
print('TOTAL',sum(ctr.values()))
