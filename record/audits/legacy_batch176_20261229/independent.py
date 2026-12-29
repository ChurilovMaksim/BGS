from itertools import product
from collections import Counter,deque
from fractions import Fraction as F
from random import Random
from math import gcd
ctr=Counter()
def check(b,k):
 if not b:raise ArithmeticError(k)
 ctr[k]+=1
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def plus(A,B):return tuple(x+y for x,y in zip(A,B))
def neg(A):return tuple(-x for x in A)
def scale(A,k):return tuple(k*x for x in A)
Z=(0,0,0,0);I=(1,0,0,1);S=(3,4,2,3);Si=(3,-4,-2,3);E=(0,0,1,0)
def power(A,n):
 if n<0:return power((A[3],-A[1],-A[2],A[0]),-n)
 out=I
 for _ in range(n): out=mul(out,A)
 return out
def act(A,v):return (A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
def sym(a,b):return a[0]*b[1]-a[1]*b[0]
x=act(Si,(1,0));y=act(Si,(1,1));v=(0,1);w=act(Si,v)
# Independent exact Fourier expansion of native r: use variable e^{2πiq}
r=Counter({0:F(1),1:F(1,2),-1:F(1,2),7:-F(1,2),-7:-F(1,2),6:-F(1,4),-6:-F(1,4),8:-F(1,4),-8:-F(1,4)})
stripe=set(r)
for K in range(11,150,2):
 for a,d in product((-1,0,1),range(-8,9)):
  z=act(Si,(a,d))
  check((sym(v,z),sym(w,z))==(-3*a+4*d,-a),'2023 exact raw observer residues')
  for b in range(-4,5):
   check(sym((0,b),z)==-b*z[0],'2023 low conjugate phase exponent')
 for a,d in ((1,0),(1,1),(-1,0),(-1,-1)):
  z=act(Si,(a,d));target=(sym(v,z)%K,sym(w,z)%K)
  check(all(target) and r[d]!=0,'2023 nonzero stripe factors')
  candidates=[(aa,dd) for aa,dd in product((-1,1),stripe) if ((-3*aa+4*dd)%K,-aa%K)==target]
  check(candidates==[(a,d)],'2023 isolated stripe')
 for N in (K,3*K,7*K,K*K):
  h=N//K
  for a,d in product(range(-5,6),repeat=2):
   check((sym((0,h),act(Si,(a,d)))%N)==(h*(-3*a+4*d))%N,'2023 submodulus phase')
  check((sym((0,h),(-4*h,3*h))%N==0)==(N% (K*K)==0),'2023 zero kick commute criterion')
  # Surjective character coordinates by unit determinant 4 modulo K.
  for a,b in product(range(K),repeat=2):
   c=(-b)%K;d=((a+3*c)*pow(4,-1,K))%K
   check((-3*c+4*d)%K==a and -c%K==b,'2023 finite Fourier inverse')
# Exact Weyl commutator bracket propagation in composite moduli, no unit assumption.
for N in range(11,105,2):
 def label(a,b):return (a%N,b%N)
 seen={label(*u) for u in (x,y,tuple(-i for i in x),tuple(-i for i in y))}
 u=y
 for j in range(N):
  check(sym(x,u)%N!=0,'2023 row bracket nonzero');seen.add(label(*u));u=(u[0]+x[0],u[1]+x[1])
 for j in range(1,N):
  u=(j*x[0]+y[0],j*x[1]+y[1])
  for l in range(1,N+1):
   check(sym(y,u)%N!=0,'2023 column bracket nonzero');seen.add(label(*u));u=(u[0]+y[0],u[1]+y[1])
 for l in range(1,N):
  a=(x[0]+l*y[0],x[1]+l*y[1]);b=(-x[0],-x[1])
  check(sym(a,b)%N!=0,'2023 axis bracket nonzero');seen.add(label(a[0]+b[0],a[1]+b[1]))
 check(len(seen)==N*N-1 and (0,0) not in seen,'2023 full sl label census')
# Independent exact commutator-jet coefficient via multiplication of linear factors
# using modular characters as exponents in the cyclic group ring.
# E_s=B+is(Ad_B H-H)B; commutator right derivative = (Ad_D-I)(Ad_B-I)H.
for K in range(11,72,2):
 for dv,bv in product(range(K),repeat=2):
  # derivative from four factors: +DB, -D, -B, +I as group algebra exponent.
  a=Counter()
  for e,sign in ((dv+bv,1),(dv,-1),(bv,-1),(0,1)):a[e%K]+=sign
  b=Counter()
  for e,f in product((0,1),repeat=2):b[(e*dv+f*bv)%K]+=(-1)**(e+f)
  check(a==b,'2023 first relator jet')
# 2024 independent exact polynomial matrices with truncation by index.
def pmul(A,B,L):
 out=[Z]*(min(L+1,len(A)+len(B)-1))
 for i,x in enumerate(A):
  for j,y in enumerate(B):
   if i+j<len(out):out[i+j]=plus(out[i+j],mul(x,y))
 return out
def inverse(A,L):
 out=[I]
 for k in range(1,L+1):
  z=Z
  for j in range(1,min(k,len(A)-1)+1):z=plus(z,mul(A[j],out[k-j]))
  out.append(neg(z))
 return out
def comm(A,B,L):return pmul(pmul(pmul(A,B,L),inverse(A,L),L),inverse(B,L),L)
def coeff(A,j):return A[j] if j<len(A) else Z
def order(A):
 return next((i for i in range(1,len(A)) if A[i]!=Z),None)
for C in (S,Si):
 B=mul(mul(C,E),power(C,-1));check(mul(E,E)==Z and mul(B,B)==Z,'2024 nilpotent shears')
 check(mul(mul(E,B),E)==scale(E,-16),'2024 exact common equilibrium bracket')
 for k in range(1,14):
  L=k+1;A=[I,E];P=[I,B];W=A
  for j in range(2,k+1):W=comm(P if j%2==0 else A,W,L)
  check(order(W)==k,'2024 every jet order')
  Wi=inverse(W,L);check(pmul(W,Wi,L)==[I]+[Z]*L,'2024 exact inverse series')
# Random fixed zero-cat words; exact nonidentity derivative and leading coefficient check.
rng=Random(20232024)
for b in range(1,11):
 for _ in range(120):
  hs=[rng.randrange(-7,8)]
  for j in range(1,b):hs.append(rng.choice([x for x in range(-7,8) if x!=hs[-1]]))
  ks=[rng.choice([-3,-2,-1,1,2,3]) for _ in hs]
  W=[I]
  for h,k in zip(hs,ks):
   L=mul(mul(power(S,-h),E),power(S,h))
   W=pmul(W,[I,scale(L,k)],b)
  check(order(W) is not None and order(W)<=b,'2024 fixed word derivative witness')
  if b>1 and hs[0]!=hs[-1]:
   lead=1
   for j,k in enumerate(ks):lead*=k*power(S,hs[j]-hs[(j+1)%b])[1]
   check(W[b][0]+W[b][3]==lead and lead!=0,'2024 cyclic leading trace')
# Finite Laurent orbit convolution nonzero: no zero divisor via extreme index.
for _ in range(5000):
 a={i:rng.choice([-3,-2,-1,1,2,3]) for i in rng.sample(range(-9,10),rng.randrange(1,8))}
 b={i:rng.choice([-3,-2,-1,1,2,3]) for i in rng.sample(range(-9,10),rng.randrange(1,8))}
 c=Counter()
 for i,x0 in a.items():
  for j,y0 in b.items():c[i+j]+=x0*y0
 check(c[min(a)+min(b)]==a[min(a)]*b[min(b)]!=0,'2024 no Laurent translate relation')
# First signed generator exact Hessian rational; half-shift is essential.
check(-49+F(98,10)+F(2,100)*F(-3,5)==-F(9803,250),'2024 Hessian coefficient')
print(dict(sorted(ctr.items())))
print('TOTAL',sum(ctr.values()))
