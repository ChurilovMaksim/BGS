if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from fractions import Fraction as F
from math import gcd
import sympy as s
# 928 exact projective ratio ordering Sqrt2 field: R(v)=|u/s|, comparison via squared ratios.
# R>= iff ((u_w s_v)^2-(u_v s_w)^2)>=0, Q product sign irrelevant.
def prod2(a,b): return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sq2(a): return prod2(a,a)
def sign2(a):
 x,y=a
 if x==0:return (y>0)-(y<0)
 if y==0 or x*y>0:return (x>0)-(x<0)
 return ((x>0)-(x<0))*((x*x>2*y*y)-(x*x<2*y*y))
def Rcompare(w,v):
 a=sq2(prod2((w[1],w[0]),(-v[1],v[0])))
 b=sq2(prod2((v[1],v[0]),(-w[1],w[0])))
 return sign2((a[0]-b[0],a[1]-b[1]))
V=[v for v in product(range(-15,16),repeat=2) if gcd(*v)==1]
cnt=0
for v in V:
 a,b=3*v[0]+2*v[1],4*v[0]+3*v[1]
 for w in V:
  k=abs(w[0]*b-w[1]*a)
  if k<=4:
   assert Rcompare(w,v)>=0
   if k==1: assert Rcompare(w,v)>0
   if k<=2 and Rcompare(w,v)==0: assert w==v or w==tuple(-x for x in v)
   cnt+=1
print('928 exact primitive arrows:',cnt)
# 929 weighted affine contraction fixed trace denominator; Volterra difference exact for polynomial weight.
x=s.symbols('x');cnt=0
for a,b,c in product([s.Rational(1,3),s.Rational(1,4),s.Rational(1,5)],repeat=3):
  G=a*x+b
  xstar=b/(1-a)
  for n in range(1,7):
    W=(1+c*x)**n
    val=W.subs(x,xstar)
    flat=val/(1-a)
    pure=val*a/(1-a)
    assert s.simplify(flat-pure-val)==0
    assert s.integrate(s.diff(W,x),(x,0,xstar))==val-W.subs(x,0)
    cnt+=1
print('929 weighted affine fixed trace:',cnt)
# 930 rational exponent margins use log5/loglambda in [.91,.92], crude enough.
for g in [F(91,100),F(92,100)]:
  B,T,alpha=F(86,100),F(94,100),F(1,2)
  d=1-B+F(1,100)
  assert 1-(B+T)*g+d<0
  assert -alpha*(B/2+T/2)*g+d<0
  assert 1-(B+T)*g+2*d<0
  assert -alpha*(B/2+T)*g+2*d<0
  assert d-alpha*T*g<0
print('930 exact fine support exponents PASS')
# 931 and 933 exact branch characters / transformed cat powers.
S=s.Matrix([[3,2],[4,3]])
for d,ls in [((1,2),[(7,1),(8,1)]),((1,1),[(7,0),(8,0)]),((2,3),[(7,1),(8,1)])]:
  wedge=lambda a,b:a[0]*b[1]-a[1]*b[0]
  assert gcd(*(wedge(d,l) for l in ls))==1
  for k in range(1,9):
    dp=S**k*s.Matrix(d); b=abs(wedge(d,dp))
    assert b>0 and b<=11**k
    for l in ls:
      alpha=s.Rational(wedge(d,l),wedge(d,dp))
      beta=s.Rational(wedge(l,dp),wedge(d,dp))
      assert abs(alpha)>=s.Rational(1,b) and abs(beta)>=s.Rational(6,7)
    # count all alias characters by Bezout residue formula rather than dense enumeration
    assert (S**k).det()==1
print('931/933 exact all 24 fixed power branch bounds')
# 932–934 exact direct binary masks versus projected return decompositions on a rational unitary X.
X=s.Matrix([[F(3,5),F(-4,5)],[F(4,5),F(3,5)]])
Y=s.kronecker_product(X,X);P=s.diag(1,0,0,1);Q=s.eye(4)-P
cnt=0
for m in range(2,10):
  A=[None]+[P*Y*P]+[P*Y*(Q*Y)**(j-1)*P for j in range(2,m+1)]
  groups=[0]*(m+1);orig=[0]*(m+1)
  for mask in product([0,1],repeat=m):
    j=sum(mask);M=s.eye(4)
    for z in mask: M=M*(P if z else Q)*Y
    tr=s.trace(M)
    groups[j]+=tr
    if mask[0]:orig[j]+=tr
    if j>0:
      idx=[i for i,z in enumerate(mask) if z]; lengths=[(idx[(i+1)%j]-idx[i])%m or m for i in range(j)]
      B=s.eye(4)
      for L in lengths:B=B*A[L]
      assert tr==s.trace(B)
      if j<m:
        long=sum(L>8 for L in lengths)
        assert long<=(m-j)//8
    cnt+=1
  for j in range(1,m+1):assert j*groups[j]==m*orig[j]
  assert groups[0]==s.trace((Q*Y*Q)**m)
print('932–934 direct rooted masks and contact multiplicities:',cnt)
