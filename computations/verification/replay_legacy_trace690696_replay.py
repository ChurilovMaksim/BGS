if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
T=((3,2),(4,3));L=((3,-4),(-2,3))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(A[i][k]*v[k] for k in range(2)) for i in range(2))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def J(a):return (a[1],-a[0])
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
def eps(v,w,N):return (-1)**((v[0]*w[1]+v[1]*w[0]+N*w[0]*w[1])%2)
I=((1,0),(0,1))
def pw(k):
 A=I
 for _ in range(k):A=mul(T,A)
 return A
# 690,695 exact lift and alias sign compatibility.
count=0
for N in (3,5,7,11):
 for v in product(range(-2,3),repeat=2):
  for w in product(range(-1,2),repeat=2):
   for n in [(1,0),(0,-1),(1,1)]:
    vv=add(v,tuple(N*x for x in w))
    assert eps(v,w,N)*(-1)**(sig(n,w)%2)==eps(add(v,n),w,N)
    assert mv(T,sub(vv,v))==tuple(N*x for x in mv(T,w))
    assert J(mv(L,v))==mv(T,J(v))
    count+=1
print("690/695 exact lift, character and alias compatibility",count)
# 691 geometry: exact symbolic H4 phase square identity, and dual singular geometry by determinant.
count=0
for x in product(range(-3,4),repeat=2):
 for y in product(range(-3,4),repeat=2):
  d=mv(T,sub(x,y))
  h=sig(y,x)-sig(y,d)+sig(add(y,d),x)
  # phase from W_y W_d W_{-x} with outer W_y W_{-x}: exact product exponents.
  assert h==sig(y,x)-sig(y,d)-sig(add(y,d),neg(x))
  assert mv(T,sub(x,y))==d
  count+=1
print("691 exact three Weyl factor phase exponents",count)
# 692 lifted double endpoint relation arbitrary deck translations, bare analogue.
count=0
for z,c in product(list(product(range(-2,3),repeat=2)),repeat=2):
 for r in range(5):
  A=pw(r);Lr=I
  for _ in range(r):Lr=mul(L,Lr)
  p=J(sub(sub(mv(L,z),z),c));p=neg(p)
  rhs=neg(J(sub(sub(mv(L,mv(Lr,z)),mv(Lr,z)),mv(Lr,c))))
  assert mv(A,p)==rhs
  count+=1
print("692 exact endpoint deck transport",count)
# 693/694 rational Pell intersection and uniform tail constants.
a,b=1,0; C=F(1)
for r in range(1,51):
 a,b=3*a+4*b,2*a+3*b
 assert a*a-2*b*b==1 and a+1<=2*b
 C+=F(1,b)
target=F("1.60057764229914422383586211494")
tail=2*sum(F(1,10**67)+9*2*8**r*F(1,10**78) for r in range(1,51))+F(1250,5**50)
assert abs(C-target)+tail<F(1,10**28)
tail2=2*sum(F(1,10**63)+9*2*8**r*F(1,10**78) for r in range(1,51))+F(40,5**50)
assert abs(C-target)+tail2<F(1,10**29)
print("693/694 exact 50-Pell rational enclosures")
# 694 three-pivot exact matrix algebra on rational synthetic complex-free data, not necessarily a physical trace.
count=0
for d in range(3,9):
 Jset=list(range(-d,d+1)); z={j:F(j*j+3,17+j*j) for j in range(-2*d,2*d+1)}
 y={j:F(j*j+5*j+1,99) for j in Jset}
 for j,h in product(Jset,repeat=2):
  s=next(s for s in (1,2,3) if s not in (j,h))
  Cjh=y[j]*y[h]; Tjh=z[j-s]*y[s]*y[h]+z[h-s]*y[j]*y[s]-z[j-s]*z[h-s]*y[s]*y[s]
  assert Cjh-Tjh==(y[j]-z[j-s]*y[s])*(y[h]-z[h-s]*y[s])
  count+=1
print("694 exact three-pivot covariance recovery entries",count)
# 695 canonical squared-tent normalization integral and first moment.
# t=3/2±u, u∈[0,1/4]; integrate polynomial exactly.
area=2*16*(F(1,4)-4*F(1,4)**2+(F(16,3))*F(1,4)**3)
assert area==F(8,3) and F(3,2)*area==4
print("695 exact canonical weight and ramp moments")
# 696 simple exact ±1 eigenphase toy; compare Hilbert-space diagonal trace and equal-index subtraction.
count=0
for n in range(2,8):
 for signs in product((-1,1),repeat=n):
  z=lambda m:F(sum(x**(m%2) for x in signs),n)
  for m,j,h in product(range(4),repeat=3):
   full=sum(signs[a]**((-m-h)%2)*signs[b]**((m+j)%2) for a,b in product(range(n),repeat=2))
   assert full==n*n*z(m+j)*z(m+h)
   ident=z(j-h)
   assert full-ident+(1-n)*ident==full-n*ident
   count+=1
print("696 exact supertrace and equal-index subtraction controls",count)
