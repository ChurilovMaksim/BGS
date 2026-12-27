"""Independent finite arithmetic controls TRACE163–169."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from math import gcd, comb, isqrt
from itertools import product
from collections import Counter, defaultdict
from sympy import mobius, totient, cyclotomic_poly, Symbol, Poly
def pell(m):
 x,y=1,0
 for _ in range(m): x,y=3*x+8*y,x+3*y
 return x,y
def h(m):
 d=2*(pell(m)[0]-1)
 q=isqrt(d//4); assert q*q*4==d
 return q
for m in range(1,31):
 x,y=pell(m);D=2*(x-1)
 X=[[pell(abs(i-j))[1]+pell(m-abs(i-j))[1] for j in range(m)] for i in range(m)]
 for i in range(m):
  for j in range(m):
   assert 6*X[i][j]-X[(i-1)%m][j]-X[(i+1)%m][j]==D*(i==j)
 for z in range(5):
  n=[(i*i+z*i+z)%13-6 for i in range(m)]
  a,b=0,0
  for j in range(m):
   xj,yj=pell(j);a+=n[j]*xj;b+=n[j]*yj
  Nm=a*a-8*b*b
  lhs=F(2*sum(n[i]*n[j]*X[i][j] for i in range(m) for j in range(m)),D)
  rhs=F(y,x-1)*Nm-2*sum(n[i]*n[j]*pell(j-i)[1] for i in range(m) for j in range(i+1,m))
  assert lhs==rhs
print('Pell inverse and norm identity m<=30 PASS')
# odd exact ramp: direct enumerate recurrence on h for m<=7, count stabilizers
for m in [1,3,5,7]:
 q=h(m);total=0; ref=Counter()
 for a,b in product(range(q),repeat=2):
  seq=[a,b]
  for _ in range(2,m):seq.append((6*seq[-1]-seq[-2])%q)
  seq=tuple(seq[:m]); assert all((seq[(i+1)%m]+seq[(i-1)%m]-6*seq[i])%q==0 for i in range(m))
  gs={seq[j:]+seq[:j] for j in range(m)}
  rev=seq[::-1];gs.update(rev[j:]+rev[:j] for j in range(m))
  total+=2*m-len(gs)
 for d in range(1,m+1,2):
  if m%d:continue
  A=sum(int(mobius(d//e))*h(e)**2 for e in range(1,d+1,2) if d%e==0)
  B=sum(int(mobius(d//e))*h(e) for e in range(1,d+1,2) if d%e==0)
  ref[d]=2*(m-d)*A+d*d*B
 assert total==sum(ref.values())
 print('odd ramp',m,q,total)
# exact coefficients independently derived from scalar r Fourier coefficients
r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
C={}
for k in range(-9,10):
 re=F(abs(k)==7,2)+r.get(k,F(0))/10-F(k==0,10)
 im=-(r.get(k-1,F(0))-r.get(k+1,F(0)))/200
 if re or im:
  assert (800*re).denominator==(800*im).denominator==1
  C[k]=(int(800*re),int(800*im))
assert len(C)==14
Cs={k:tuple((-1)**abs(k)*v for v in w) for k,w in C.items()}
assert Cs[7]==Cs[-7]==(-360,0)
assert all(a<=0 for a,b in Cs.values())
assert 2*sum(abs(a) for k,(a,b) in Cs.items() if abs(k)!=7)==320
def gm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def alias(n):
 d=defaultdict(lambda:(0,0))
 for k,(a,b) in C.items():
  x,y=d[k%n];d[k%n]=(x+a,y+b)
 return {k:v for k,v in d.items() if v!=(0,0)}
assert alias(7)=={0:(720,0)}
# All affine shifts b=j/n at n<=40, use exact criterion root-of-unity in Q(i).
roots=[(1,0),(0,1),(-1,0),(0,-1)]
nontrivial=[]
for n in range(2,41):
 c=alias(n)
 for a in range(n):
  if gcd(a,n)!=1:continue
  for j in range(n):
   if a==1 and j==0:continue
   # if c(r) ≠0 and equality, e(rj/n)∈Q(i) ∩ roots of unity = fourth roots.
   d={}
   for k,v in c.items():
    if 4*k*j%n:break
    d[k*a%n]=gm(v,roots[(4*k*j//n)%4])
   else:
    if d==c:nontrivial.append((n,a,j))
assert {n for n,a,j in nontrivial}=={7}
print('full affine small n<=40, only n=7 nontrivial PASS')
# prime admissibility independent field split: lambda roots by brute square root for small prime, then orbit exponents.
for m in [3,5,7,19,29,47,59,163,257,421,937,947,1493]:
 q=h(m);x,y=pell(m);assert 2*(x-1)==4*q*q
 # in O/hO, represented x+2sqrt2*y
 pows=[(pell(j)[0]%q,pell(j)[1]%q) for j in range(m)]
 assert len(set(pows))==m and pell(m)[0]%q==1 and pell(m)[1]%q==0
 assert all(v==0 and u==1 or v!=0 for u,v in pows)
 for a,b in [(1,-1),(-1,1)]:assert ((pows[a%m][0]+pows[b%m][0])%q,(pows[a%m][1]+pows[b%m][1])%q)==(6%q,0)
 lookup={v:j for j,v in enumerate(pows)}
 hits=[]
 for j,(u,v) in enumerate(pows):
  k=lookup.get(((6-u)%q,-v%q))
  if k is not None:hits.append((j,k))
 assert sorted(hits)==[(1,m-1),(m-1,1)]
 if m>=7:
  assert q>28*m
  Nm=comb(14*m,2)+m+m*(m*(m+1)//2-1)
  bound=F(8*m*m*Nm,q)
  assert (bound<1)==(m>=29)
print('admissibility exact all 13 listed h and threshold PASS (primality not independently recertified)')
# Invariant binary form directly solve T^tGT=G: a=c,2b+6c=0, then norm form.
for q in [3,5,7,9,11,25,27,49]:
 actual=set()
 for a,b,c in product(range(q),repeat=3):
  if (c-a)%q==(-b-6*c-b)%q==(a+12*b+36*c-c)%q==0:actual.add((a,b,c))
 assert actual=={(c,-3*c%q,c) for c in range(q)}
# Exact Kloosterman norm fibre autocorrelation at small split primes in cyclotomic ring: coefficient convolution.
for p in [7,17,23,31]:
 K={r:Counter((a+b)%p for a,b in product(range(p),repeat=2) if a*b%p==r) for r in range(p)}
 for s,t in [(1,1),(1,2),(2,3)]:
  count=Counter()
  for r in range(p):
   for a,na in K[r*s%p].items():
    for b,nb in K[r*t%p].items():count[(a-b)%p]+=na*nb
  assert len(set(count[k] for k in range(1,p)))==1
  assert count[0]-count[1]==p*(p*(s==t)-1)
print('invariant norm forms prime powers and Kloosterman orthogonality PASS')
# Exact witness of nonconstancy for fixed eta generically: first derivative
# Z'(0)= i*m sum c_k exp(-2pi i nu y' k²/g'). Compare nu=±1 via cyclotomic polynomial.
u=Symbol('u')
for m in [2,3,4,5,6,7,8,9]:
 x,y=pell(m);g=(x-1)//gcd(x-1,y); yp=y//gcd(x-1,y)
 d=g if g%4==0 else 2*g
 # d multiple of 4 (g even); i=ζ_d^(d/4)
 polynomial=0
 for k,(a,b) in C.items():
  if k<=0:continue
  e=(-yp*k*k*d//g)%d
  polynomial+=2*a*(u**e-u**((-e)%d))
 # derivative imaginary part nonzero iff this nonzero in cyclotomic field
 pr=Poly(polynomial,u).rem(Poly(cyclotomic_poly(d,u),u))
 assert not pr.is_zero,(m,g)
print('exact first-derivative nonconstancy witnesses m=2..9 PASS')
