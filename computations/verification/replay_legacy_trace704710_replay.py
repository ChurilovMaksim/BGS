if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
# TRACE704 exact rational limiting series; independent finite convolution and reflection.
def w(t):return 16*max(F(0),1-4*abs(t-F(3,2)))**2
def S(u):return sum(w(F(3*v,u)) for v in range(1,u))
def B(z):return F(56,9)/(1-7*z)-F(32,7)/(1-z/7)+(-80/(1-z/49)-360/(1+z/49))/441
for j in range(3):
 u=7**(j+1)
 assert S(u)==F(56,9)*7**j-F(32,7)*F(1,7)**j+F(-80-360*(-1)**j,441)*F(1,49)**j
 for i in range(j+1):
    a=7**(j-i)
    p=sum((v-1)//a*w(F(3*v,u)) for v in range(1,u))
    assert p==((7**(i+1)-1)*S(u)-S(7**(i+1)))/2
 assert sum(w(F(3*v,u)) for v in range(2,u,2))==S(u)/2
D=(1-F(1,7**4))*B(F(1,7**4))/2
C=F(48,49)**2*(F(343,48)*B(F(1,49))-F(14,3)*B(F(1,343)))
assert D==F(48755638960,145385420427)
assert C==F(80600387828744,10071566693925)
assert w(F(12,7))==F(16,49) and w(F(12,7))*F(-12,7)==F(-192,343)
print('exact resonant convolution',D,C)
# Möbius activation: compare arbitrary signed original exact support weights
# with deletion/subset reconstruction; no positivity.
num=0
for h in range(1,10):
 Bset=frozenset(range(h))
 subsets=[frozenset(i for i in range(h) if mask>>i&1) for mask in range(1<<h)]
 exact={D: F((-1)**len(D)*(1+sum((i+1)**2 for i in D)),23) for D in subsets}
 altered={C:sum(exact[D] for D in subsets if not(D&C)) for C in subsets}
 for T in subsets:
    v=sum((-1)**(len(C)-len(Bset-T))*altered[C] for C in subsets if Bset-T<=C)
    assert v==exact[T];num+=1
print('exact signed activation marginals',num)
# TRACE708 two-circle curvature coefficient and sin(7t) polynomial using formal complex pair.
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
num=0
for s in (F(0),F(1),F(-1),F(3,5),F(-3,5),F(5,13),F(-5,13)):
 for c in (F(0),F(1),F(-1),F(4,5),F(-4,5),F(12,13),F(-12,13)):
    if c*c+s*s!=1:continue
    p=(F(1),F(0))
    for _ in range(7):p=cmul(p,(c,s))
    assert p[1]==7*s-56*s**3+112*s**5-64*s**7;num+=1
assert F(392,10)+F(2,100)<F(492,10)-F(98,100)
# rational square-root bounds from binomial series with tail (< geometric).
for a,b in [(F(392,10),F(-2,100)),(F(492,10),F(98,100))]:
 q=(b/a)**2
 lo=sum(F(comb(4*r,2*r)*comb(2*r,r),4**(3*r))*q**r for r in range(12))
 hi=lo+q**12/(1-q)
 assert lo<=hi and hi-lo<F(1,10**39)
print('exact sine recursion and curvature intervals',num)
# TRACE709 periodic lift recurrence with rational arithmetic.
L=((3,-4),(-2,3)); T=((3,2),(4,3)); J=((0,1),(-1,0)); I=((1,0),(0,1))
def prod(A,B):return tuple(tuple(sum(A[i][j]*B[j][k] for j in range(2)) for k in range(2)) for i in range(2))
def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def power(A,k):
 a=I
 for _ in range(k):a=prod(a,A)
 return a
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def transpose(A):return tuple(zip(*A))
def inv(A):
 d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 return ((F(A[1][1],d),F(-A[0][1],d)),(F(-A[1][0],d),F(A[0][0],d)))
def vs(a,b):return tuple(x-y for x,y in zip(a,b))
def neg(v):return tuple(-x for x in v)
assert prod(J,T)==prod(L,J)
num=0
for k in range(2,11):
 for h in range(1,k):
  for ell in product(range(-2,3),repeat=2):
   d=mv(J,ell)
   q=mv(inv(sub(power(T,k),I)),mv(power(T,k-h),d))
   curr=q
   for i in range(1,k+1):
    curr=vs(mv(T,curr),d if i==h else (0,0))
   assert curr==q
   assert mv(sub(transpose(power(L,k)),I),q)==neg(mv(transpose(power(L,h)),d))
   num+=1
print('exact periodic return gauges',num)
