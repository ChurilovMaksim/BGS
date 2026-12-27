"""Independent finite controls for TRACE130–135; not analytic verification."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
I=(1,0,0,1)
S=(3,4,2,3)
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mod(A,n):return tuple(x%n for x in A)
def powers(A,t):
 P=[I]
 for _ in range(t): P.append(mul(P[-1],A))
 return P
def order(A,n):
 P=I
 for j in range(1,n*n*2+1):
  P=mod(mul(P,A),n)
  if P==I:return j
 raise AssertionError((A,n))
# Raw momentum row and sigma split.
r={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
assert sum(F(25*v*v,4000**2) for v in r.values()) == F(9,160000)
assert F(66033,160000)-F(13203,32000)==F(9,80000)
# Exact Egorov pointwise exponent, all residues of multiple composite and prime moduli.
count=0
for A in [(6,1,5,1),(1,1,3,4),(0,1,-1,-3),(5,2,2,1),S]:
 a,b,c,d=A
 assert a*d-b*c==1
 for n in [3,5,7,9,11,15]:
  if gcd(b,n)>1:continue
  h=pow(2,-1,n); k=(-pow(2*b,-1,n))%n
  Q=lambda x,y:k*(d*x*x-2*x*y+a*y*y)
  for x,z,u,v in product(range(n),repeat=4):
   U,V=a*u+b*v,c*u+d*v
   assert (Q(x,z-u)+v*(z-u+h*u)-Q(x+U,z)-V*(x+h*U))%n==0
   count+=1
  for x,y in product(range(n),repeat=2):
   E=lambda x:k*(d-a)*x*x
   assert (Q(x,y)-Q(y,x)-E(x)+E(y))%n==0
print('Egorov and gauge exact checks',count)
# Ramified false step; cyclic vector repair for all p<=31 and tested cat matrices.
A=(2,1,1,1);p=5
assert order(A,p)==10
assert mod(powers(A,2)[2],p)!=(1,0,0,1)
a,b,c,d=powers(A,2)[2]; assert ((a-1)*(d-1)-b*c)%p==0
for p in [3,5,7,11,13,17,19,23,29,31]:
 for A in [S,(2,1,1,1),(2,1,3,2),(5,2,2,1),(6,1,5,1),(-2,1,3,-2)]:
  if gcd(A[1],p)>1:continue
  m=order(A,p)
  for P in powers(A,m)[1:m]:
   assert (P[1]%p,P[3]%p)!=(0,1)
assert -5*F(5,8)*41**2 == -F(42025,8)
assert -3*F(5,8)*5**2 == -F(375,8)
assert -3*F(1,2)*5**2 == -F(75,2)
# Dihedral occupation, independently count exact cyclotomic polynomial coefficients at m<=4.
def path_phase(word,n,k,t,b):
 return (k*t*sum(x*x for x in word)+pow(b,-1,n)*sum(x*y for x,y in zip(word,word[1:]+word[:1])))%n
for n in [3,5,7,9,11]:
 for m in [1,2,3,4]:
  occ={}
  k=(-pow(8,-1,n))%n
  for x in product(range(n),repeat=m):
   c=occ.setdefault(tuple(sorted(x)),[0]*n)
   c[path_phase(x,n,k,6,4)]+=1
  # for m<=3 every bucket has only one phase, exact integer sum
  if m<=3:
   assert all(sum(v!=0 for v in c)==1 for c in occ.values())
   num=sum(sum(c)**2 for c in occ.values())
   expected=[None,F(1),F(2*n-1,n),F(6*n*n-9*n+4,n*n)][m]
   assert F(num,n**m)==expected
# closure counts and cocycle exact for selected m, N; test equality classical zero sum.
cnt=0
for n,m in [(3,4),(5,4),(7,3),(9,3),(11,3),(41,2)]:
 P=powers(S,m)
 vs=[(B,D) for A,B,C,D in P[:-1]]
 ys=[B//4 for A,B,C,D in P]
 closures=0
 for aa in product(range(n),repeat=m):
  v=(sum(a*x for a,(x,y) in zip(aa,vs)),sum(a*y for a,(x,y) in zip(aa,vs)))
  if v[0]%n==v[1]%n==0:
   closures+=1
   a1=sum(aa[i]*aa[j]*(vs[i][0]*vs[j][1]-vs[i][1]*vs[j][0]) for i in range(m) for j in range(i+1,m))
   a2=-2*sum(aa[i]*aa[j]*ys[j-i] for i in range(m) for j in range(i+1,m))
   assert a1==2*a2
  # evaluation as matrix has same vanishing criterion
  X=tuple(sum(aa[j]*P[j][i] for j in range(m)) for i in range(4))
  assert (v[0]%n==v[1]%n==0)==all(x%n==0 for x in X)
 assert closures==n**(m-2)
 cnt+=closures
print('exact closure counts',cnt)
# Exact counterexample unguarded E_R: exp W=3 chosen by eta=log3/sum amplitudes.
assert order(S,41)==5
# lambda^4 < 41² < lambda^5: lambda^d=x_d+2*y_d sqrt 2, compare without floats
# direct squared rational comparisons using eigenvalue x + 2 sqrt2*y = x + b/sqrt2.
a,b,_,_=powers(S,4)[4]; assert a<41**2 and b*b<2*(41**2-a)**2
a,b,_,_=powers(S,5)[5]; assert a>41**2 or b*b>2*(41**2-a)**2
rho=F(2); q=rho; w=rho**3/(1-q)
ET=5*2*3**4;ED=2**5;ER=(1+w)**5-1
assert (ET,ED,ER,ET+ED+ER)==(810,32,-16808,-15966)
print('unguarded finite bound RHS', ET+ED+ER)
for n,t,k in [(7,3,4),(41,5,4),(239,7,4),(1393,9,4),(8119,11,4),(47321,13,4),(35,6,32),(1189,10,32),(40391,14,32)]:
 assert order(S,n)==t
 P=powers(S,t)[t]; assert P[0]+P[3]-2==k*n*n
for n,scalar in [(201,-1),(401,-1),(801,-1),(203,57),(205,124),(1001,274)]:
 t=order(S,n); assert t%2==0
 assert mod(powers(S,t//2)[t//2],n)==(scalar%n,0,0,scalar%n)
print('minimal periods and half-period scalars PASS')
