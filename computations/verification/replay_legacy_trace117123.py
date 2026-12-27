if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from itertools import product,combinations
from collections import Counter
from math import factorial,gcd,lcm
from fractions import Fraction as F
from functools import lru_cache

# Factorial interleaving identity, independent toy exact group Z/5 with two times, all words through degree 6.
# Each factor weight 1 or 2 depending mode; occurrences labelled by position.
p=5; modes=[1,4]; w={1:F(1,3),4:F(2,3)}
def indec(word):
 if not word or sum(word)%p:return False
 return all(sum(word[i] for i in subset)%p for r in range(1,len(word)) for subset in combinations(range(len(word)),r))
@lru_cache(None)
def partition_count(word):
 # Counts unlabelled partitions of index occurrences into indecomposable blocks by size.
 if not word:return Counter({0:1})
 ans=Counter()
 for r in range(1,len(word)+1):
  for subset in combinations(range(1,len(word)),r-1):
   block=(0,)+subset
   if not indec(tuple(word[i] for i in block)):continue
   other=tuple(word[i] for i in range(len(word)) if i not in block)
   for k,c in partition_count(other).items():ans[k+1]+=c
 return ans
phi=Counter(); dec=Counter(); raw=Counter(); checks=0
for m in range(1,7):
 for n in range(m+1):
  for words in product(modes,repeat=m):
   if sum(words)%p:continue
   mass=F(1,factorial(n)*factorial(m-n))
   for j in words:mass*=w[j]
   if indec(words):phi[m]+=mass
   counts=partition_count(words)
   for k,c in counts.items():dec[m,k]+=mass*c
   raw[m]+=mass
   checks+=1
def cv(a,b):
 c=Counter()
 for i,x in a.items():
  for j,y in b.items():
   if i+j<=6:c[i+j]+=x*y
 return c
cur={0:F(1)}
for k in range(1,4):
 cur=cv(cur,phi)
 for m in range(1,7):assert cur.get(m,0)/factorial(k)==dec[m,k]
for m in range(1,7):assert raw[m]<=sum(v for (i,k),v in dec.items() if i==m)
assert partition_count((1,4,1,4))[2]==2 # repeated equal blocks, distinct occurrence IDs
print('labelled-occurrence factorial identity PASS',checks,'resonant time words')

# CRT kernel count independent by direct enumeration small odd moduli; compare exact products and prime-power lift.
def mul(A,B,N):
 a,b,c,d=A;e,f,g,h=B
 return ((a*e+b*g)%N,(a*f+b*h)%N,(c*e+d*g)%N,(c*f+d*h)%N)
def pwr(m,N):
 r=(1,0,0,1); A=(3,2,4,3)
 while m:
  if m&1:r=mul(r,A,N)
  A=mul(A,A,N);m//=2
 return r
def order(N):
 r=(1,0,0,1)
 for m in range(1,N*N+1):
  r=mul(r,(3,2,4,3),N)
  if r==(1,0,0,1):return m
 raise Exception(N)
def kern(N,m):
 a,b,c,d=pwr(m,N)
 return sum(((a-1)*x+b*y)%N==0 and (c*x+(d-1)*y)%N==0 for x,y in product(range(N),repeat=2))
def fact(N):
 out=[]
 for p in range(2,N+1):
  k=0
  while N%p==0:N//=p;k+=1
  if k:out.append((p,k))
  if N==1:return out
def vp(n,p):
 k=0
 while n%p==0:k+=1;n//=p
 return k
def pell(n):
 u,v=1,0
 for _ in range(n):u,v=u+2*v,u+v
 return u,v
count=0
for N in range(3,100,2):
 fs=fact(N);assert order(N)==lcm(*(order(p**k) for p,k in fs))
 for m in range(1,25):
  direct=kern(N,m);pred=1
  for p,k in fs:
   t=order(p)
   if m%t==0:
    delta=vp(pell(2*t)[1],p)
    pred*=p**(2*min(k,delta+vp(m,p)))
  assert direct==pred,(N,m,direct,pred)
  count+=1
print('CRT and prime-power direct kernels PASS',count)

# Independent all rational endpoints in kick windows, Pell n203/205/207 exact overlaps using support from Fourier structure.
# Verify support by explicit real/imag rational Laurent convolution.
def add(A,B):
 C=A.copy()
 for k,v in B.items():C[k]=C.get(k,0)+v
 return {k:v for k,v in C.items() if v}
def scale(A,s):return {k:v*s for k,v in A.items() if v*s}
def conv(A,B):
 C={}
 for (k,l),v in A.items():
  for (i,j),w in B.items():C[k+i,l+j]=C.get((k+i,l+j),0)+v*w
 return {k:v for k,v in C.items() if v}
import sympy as sy
I=sy.I;one={(0,0):sy.Rational(1)}
cos=lambda n:{(n,0):sy.Rational(1,2),(-n,0):sy.Rational(1,2)}
sin=lambda n:{(n,0):1/(2*I),(-n,0):-1/(2*I)}
r=conv(add(one,scale(cos(7),-1)),add(one,cos(1)))
g=add(add(cos(7),scale(r,sy.Rational(1,10))),scale(conv(r,sin(1)),sy.Rational(1,100)))
g=add(g,scale(conv(r,{(0,1):(-3-4*I)/10,(0,-1):(-3+4*I)/10}),sy.Rational(1,100)))
g=add(g,{(0,0):-sy.Rational(1,10)})
g={k:sy.expand(v) for k,v in g.items() if sy.expand(v)!=0}
assert len(g)==32
sigma=sum(sy.simplify(v*sy.conjugate(v)) for v in g.values())
assert sigma==sy.Rational(66033,160000)
B=F(184981,160000);sig=F(1650797,4000000)
for n in (203,205,207):
 N=pell(n)[0]
 D={(k%N,l%N):v for (k,l),v in g.items()}; hits=[]
 for j in range(1,n):
  a,b,c,d=pwr(j,N)
  for (k,l),v in g.items():
   w=((-a*k-b*l)%N,(-c*k-d*l)%N)
   if w in D:hits.append((j,sy.expand(v*D[w])))
 assert len(hits)==4
 assert set(j for j,v in hits)=={1,n-1}
 assert sum(v for j,v in hits if j==1)==-sy.Rational(7,2000000)
 theta=F(N,10**80);eps2=n*sig*theta**2/2
 if n==203:assert (1-F(2*n,N))*(1-eps2-(n*theta*B)**3/6)**2>F(3,4)
 if n==205:assert (1-F(2*n,N))*(1-eps2-F(1,12))**2>F(3,4)
 if n==207:assert 0<eps2<1 and (1-eps2)**2<F(3,4)
print('literal Fourier overlap and Pell disk rational checks PASS')
# Independent rational geometric-series sandwich of all semiprimes p,q<=199 and squarefree triples <=47.
def e_lo(z,n=20):return sum(z**j/F(factorial(j)) for j in range(n+1))
def e_hi(z,n=20):return sum(z**j/F(factorial(j)) for j in range(n))+z**n/F(factorial(n))/(1-z/F(n+1))
def abel_bounds(ps):
 N=1
 for p in ps:N*=p
 ts=[order(p) for p in ps]
 low=F(0);high=F(0)
 for mask in range(1<<len(ps)):
  c=F(1);d=1
  for i,p in enumerate(ps):
   if (mask>>i)&1:c*=1-F(1,p*p);d=lcm(d,ts[i])
   else:c*=F(1,p*p)
  z=F(2*d,N);assert z<21
  low+=c/(e_hi(z)-1);high+=c/(e_lo(z)-1)
 return low,high
primes=list(sy.primerange(3,200));K=0
for a,b in combinations(primes,2):
 lo,hi=abel_bounds((a,b));short=12*lcm(order(a),order(b))<=5*a*b
 if short or 7 in (a,b):assert lo>F(3,4),(a,b,lo)
 else:assert hi<F(5,7),(a,b,hi)
 K+=1
print('exact rational semiprime threshold sandwiches PASS',K)
K=0
for ps in combinations([p for p in primes if p<=47],3):
 lo,hi=abel_bounds(ps);assert lo>F(3,4)
 K+=1
print('exact rational squarefree triple threshold sandwiches PASS',K)
q=sy.symbols('q',positive=True)
delta=6/(7*q)
MM=lambda x:1+x+x*x/(2*(1-x))
phi=sy.Rational(48,49)*(1-q**-2)/(sy.Rational(23441,9947)*MM(delta)-1)+48/(49*q*q)*(1-delta)/delta+(1-q**-2)/(49*(sy.Rational(45187,33957)*MM(delta/3)-1))
num=200914962101*q**6+281046183404*q**5-3360079183489*q**4-7015097338690*q**3+759755266431*q*q+3854354403900*q-610115596992
den=q*q*(110201*q*q+69629*q-70323)*(275135*q*q+237699*q-45187)
assert sy.cancel(phi-sy.Rational(3,4)-num/(196*den))==0
assert num.subs(q,13)==962927132597336369
assert sy.diff(num,q).subs(q,13)==454663292137321722
print('seven-family global rational positivity identity PASS')
