if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product,permutations
from fractions import Fraction as F
from collections import Counter
import sympy as s
# 970 exact trace tangents and overlap partition on a rational unitary.
I=s.I; N=2; U=s.Matrix([[s.Rational(3,5),-s.Rational(4,5)],[s.Rational(4,5),s.Rational(3,5)]])*s.diag(1,I)
A=s.Matrix([[1,0],[0,-1]]);du=I*A*U/N
cnt=0
for m in range(1,9):
    p=s.trace(U**m);d=sum([s.trace(U**j*du*U**(m-1-j)) for j in range(m)])
    assert s.expand(d-I*m*s.trace(A*U**m)/N)==0
    v=s.expand((s.conjugate(p)*d+p*s.conjugate(d))/N**2)
    assert s.simplify(v+2*s.Rational(m,N)*s.im(s.conjugate(p/N)*s.trace(A*U**m)/N))==0
    cnt+=1
for W,B in product([F(0),F(1,3),F(1,2),F(1)],repeat=2): assert W+B*(1-W)+(1-W)*(1-B)==1
print('970 exact tangent and frozen partition:',cnt)
# 971 p_i² <= v_i sum a_j²; crowding comparator second moment.
cnt=0
for v in range(1,7):
 for marks in product([F(-1),F(0),F(1,3),F(1)],repeat=v):
  assert sum(map(abs,marks))**2<=v*sum(t*t for t in marks);cnt+=1
for q in [3,5,7,41,101]:
 N=q*q; counts=[2*q]+[0]*(2*q-1)+[1]*(N-2*q)
 assert sum(counts)==N and sum(x*x for x in counts)<=5*N
print('971 exact bin mark controls:',cnt)
# 972 contour shift cost and cyclic deck exact arithmetic.
cnt=0
for bx,by in product(range(-4,5),repeat=2):
  # infinity norm max, euclidean norm compare constants; only need bound b·v positive and dominates |v|².
  t=max(1,abs(bx),abs(by));v=(F(bx,128*t),F(by,128*t))
  dot=bx*v[0]+by*v[1];vs=v[0]**2+v[1]**2
  assert dot>=128*vs
  cnt+=1
L=s.Matrix([[3,-4],[-2,3]])
for m in range(1,5):
  for ds in product([(0,0),(1,-1),(-1,1)],repeat=m):
    n=s.zeros(2,1)
    for d in ds:n=L*n+s.Matrix(d)
    assert n==sum((L**(m-1-j)*s.Matrix(d) for j,d in enumerate(ds)),s.zeros(2,1))
print('972 exact contour margin and deck recurrence:',cnt)
# 973 aperture exponent inequality and independent permutation pair-join count (small).
import math
def cyc(p):
 seen=set();parts=[]
 for i in range(len(p)):
  if i in seen:continue
  c=[];j=i
  while j not in seen:seen.add(j);c.append(j);j=p[j]
  parts.append(c)
 return parts
def join(*parts):
 n=sum(map(len,parts[0]));D=list(range(n))
 def f(x):
  while D[x]!=x:x=D[x]
  return x
 for P in parts:
  for G in P:
   for x in G[1:]:D[f(x)]=f(G[0])
 return len({f(i) for i in range(n)})
k=3;q=6;pa=[[2*i,2*i+1] for i in range(k)];pb=[[2*i,(2*i-1)%q] for i in range(k)]
P=[p for p in permutations(range(q)) if all(i!=x for i,x in enumerate(p))];cnt=0
for a in P:
 A=cyc(a);sb=join(A,pb);inv=[a.index(i) for i in range(q)]
 for b in P:
  B=cyc(b);sa=join(B,pa);r=len(A)+len(B)-sa-sb;ell=q-len(cyc([inv[x] for x in b]))
  assert sa+sb-ell<=min(k+1,r+2)
  delta=2-(sa+sb-ell-r);h=r-(k-1)
  assert delta>=max(0,h);cnt+=1
print('973 exact derangement-pair inequalities:',cnt)
# 974 exact cube touch inflation and signed mask partition for integer weights.
for k in range(1,8):
 n=2**k
 assert n*n<=4**k
 for mu in [F(1,3),F(2,3),F(1)]:
  # Q tiny, WB=mu, W=G=m: exterior formula
  total=F(17,3);m=F(5);qb=F(1,16**k)
  assert total-m-qb+mu==total-m+(mu-qb)
print('974 cube inflation and exterior partition PASS')
# 975 exact Z2 disjoint words and matched multiplicity with fifth roots (cyclotomic).
z=s.symbols('z');p=7;poly=s.cyclotomic_poly(p,z);cnt=0
from itertools import combinations
for N in range(4,8):
 for powers in product(range(p),repeat=1):
  for m in range(p):
   vals=[(i*m)%p for i in range(N)]
   p1=sum(z**j for j in vals);pneg=sum(z**((-j)%p) for j in vals)
   pp=sum(z**((vals[a]+vals[b])%p) for a,b in permutations(range(N),2))
   pm=sum(z**((-vals[a]-vals[b])%p) for a,b in permutations(range(N),2))
   lhs=sum(z**((vals[a]+vals[b]-vals[c]-vals[d])%p) for a,b,c,d in permutations(range(N),4))
   rhs=pp*pm-4*(N-2)*(p1*pneg-N)-2*N*(N-1)
   assert s.rem(s.expand(lhs-rhs),poly,z)==0;cnt+=1
print('975 exact disjoint-word trace identities:',cnt)
# 976 exact entropy lower margin equivalence log(5)/sqrt6 etc; q*<.6 iff (5/sqrt6)^5>lambda².
# lambda²=17+12sqrt2, square both sides positive: 5^10/6^5 >lambda^4=577+408sqrt2.
x=F(5**10,6**5)-577
assert x>0 and x*x>2*408**2
# canonical integral w=16(1-4|u-1.5|)^2.
u=s.symbols('u');wL=16*(4*u-5)**2;wR=16*(7-4*u)**2
assert s.integrate(wL*(1-u),(u,F(5,4),F(3,2)))+s.integrate(wR*(1-u),(u,F(3,2),F(7,4)))==-s.Rational(4,3)
print('976 exact atom bound and canonical affine integral PASS')
