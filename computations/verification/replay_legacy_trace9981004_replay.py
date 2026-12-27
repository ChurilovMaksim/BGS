if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as s
# 998 bare Pell valuation and matching weight identity for small rational unitary.
cnt=0
for n in [1,2,3]:
 N=41**n; a,b=1,0;T=5*N//41
 for k in range(T):
  g=gcd(2*b,N)
  exp=1
  for j in range(1,n+1):
   if k%(5*41**(j-1))==0:exp=41**j
  assert g==exp
  a,b=(3*a+4*b)%N,(2*a+3*b)%N
  cnt+=1
print('998 bare conductor period identities:',cnt)
U=s.Matrix([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])
N=2;V=s.kronecker_product(U,U);W=s.kronecker_product(V,V);cnt=0
idx=[]
for a,b,c,d in product(range(N),repeat=4):
 if (a,b)==(c,d) or (a,b)==(d,c):idx.append(((a*N+b)*N+c)*N+d)
for m in range(1,6):
 V=U**m;Wm=W**m
 diag=sum(V[i,i]**2 for i in range(N));four=sum(V[i,i]**4 for i in range(N))
 assert sum(Wm[i,i] for i in idx)==2*diag**2-four
 cnt+=1
print('998 exact positional matching traces:',cnt)
# 999 placement regroup, noncommuting sensor and terminal; X=polynomial W, commuting Y.
Fproj=s.diag(1,0);Q=s.eye(2);W=U;cnt=0
for m in range(2,9):
 X=s.eye(2)+W**2;Y=W**(-m)
 A=Fproj*X*Y*Fproj*W**m
 K=sum((W**(-t)*Q*W**t for t in range(1,m)),s.zeros(2))
 direct=sum(s.trace(Fproj*W**(m-t)*Q*W**t*Fproj*X*Y) for t in range(1,m))
 assert direct==s.trace(A*K);cnt+=1
print('999 exact placement regroup:',cnt)
# 1000 Laurent f_K and k_K exact identities, sum and constant.
z=s.symbols('z')
for K in range(2,24):
 f=sum(s.Rational(K-abs(j),K*K)*z**j for j in range(-K+1,K))
 k=sum(s.Rational(K-j,K*K)*sum(z**l for l in range(j))*sum(z**(-l) for l in range(j)) for j in range(1,K))
 assert s.expand((2-z-1/z)*k-(1-f))==0
 kk=s.expand(k)
 assert kk.coeff(z,0)==s.Rational(K*K-1,6*K)
 assert k.subs(z,1)==s.Rational(K*K-1,12)
print('1000 exact Laurent clock correction K=2..23')
# 1001/1002 quadratic fiber root cap exhaustive mod p^r for small odd p.
cnt=0
for p in [3,5,7]:
 for n in [1,2,3]:
  N=p**n
  if N>=130:continue
  def val(x):
   if x%N==0:return n
   t=0
   while x%p==0:t+=1;x//=p
   return t
  for a,b in product(range(N),repeat=2):
   # exact roots where (x-a)(x-b)=0 mod N; represented pair valuation cap
   c= sum(((x-a)*(x-b))%N==0 for x in range(N))
   assert c<=2*p**min(val(a-b),n//2)
   cnt+=1
print('1002 quadratic root fiber cap:',cnt)
# 1003 exact normalized triangular residue weights for full ± clock.
for T in range(1,40):
 h=8*T
 for k in range(T):
  assert sum(F(h-abs(m),h*h) for m in range(-h+1,h) if m%T==k)==F(1,T)
print('1003 triangular residue clock exact')
# 1004 canonical baseline and filter autocorrelation support.
x=s.symbols('x');a=F(5,4);b=F(3,2);c=F(7,4);wL=16*(4*x-5)**2;wR=16*(7-4*x)**2
assert s.integrate(wL,(x,a,b))+s.integrate(wR,(x,b,c))==s.Rational(8,3)
assert s.integrate(x*wL,(x,a,b))+s.integrate(x*wR,(x,b,c))==4
# exact finite random-grid expectation of |B|/N, integer unit bins with rational sample grid
cnt=0
for N in [2,3,4]:
 for pts in product(range(4*N),repeat=N):
  for K in range(1,N+1):
   obs=0;exp=0
   for u in range(4):
    counts=[sum(((p-u)%(4*N))//4==i for p in pts) for i in range(N)]
    obs+=sum(n for n in counts if n>K)
   for X in range(4*N):
    n=sum((p-X)%(4*N)<4 for p in pts);exp+=n*(n>K)
   assert obs==exp;cnt+=1
print('1004 exact fixed-grid occupancy identity:',cnt)
