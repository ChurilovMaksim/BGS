"""Independent small exact guards. No native long-clock numerical replay."""
if not __debug__: raise RuntimeError("assertions required")
from fractions import Fraction as F
from math import factorial,comb
import itertools
import sympy as s
# Generate tangent series and defect Hankel moments by exact recurrence.
b=[F(1)]
for n in range(1,8): b.append(sum(b[k]*b[n-1-k] for k in range(n))/F(2*n+1))
c=[F(0)]*15
for n,x in enumerate(b): c[2*n]=factorial(2*n)*x
assert c[:7]==[1,0,F(2,3),0,F(16,5),0,F(272,7)]
a=[F(39,100) if j%2==0 else F(0) for j in range(15)]
d=[c[j]-sum(comb(j,k)*a[k]*c[j-k] for k in range(j+1)) for j in range(15)]
assert d[:9:2]==[F(61,100),F(1,60),F(1,500),F(97,140),F(16681,900)]
for n in range(4):
 H=s.Matrix([[d[i+j] for j in range(n+1)] for i in range(n+1)])
 assert H.is_positive_definite
assert d[8]-40*d[6]+400*d[4]==F(-52793,6300)
print("exact Hankel witness",d[8]-40*d[6]+400*d[4])
# Alternative positive Green source reference moments symbolic Taylor.
x=s.symbols('x')
assert s.series(s.tanh(x)/x,x,0,8).removeO()==1-x*x/3+2*x**4/15-17*x**6/315
# Independent Cartan triangle bound and optimized slopes for rational D=8.2.
D=F(41,5); count=0
for a in [D*F(k,11) for k in range(1,51)]:
 r=a%D; low=(a*a-min(r,D-r)**2)/D
 for j in range(37):
  c0=D*F(j,37)
  z=sum(max(0,a-abs(c0-k*D)) for k in range(-6,8))
  assert z>=low;count+=1
print("exact shifted triangle guards",count)
a0=F(233,1000); b0=F(1614,100000)
for L,r,cap in [(9,F(2,5),F(626,100000)),(10,F(9,10),F(391,100000)),(2*D,F(18,10),F(215,100000)),(100,F(56,10),F(215,1000000))]:
 l=L-2*r; k=l//D
 cD=((2*k+1)*D-l)/(k*(k+1)*D)
 assert cD*(b0+a0*a0/(4*r))/8<cap
assert F(4)*D*(a0+b0)/8==F(1021474,1000000)
assert D*F(87701,106600)**2>F(555019,100000)
print("4 exact upper void bounds and exact lower second-moment guard")
# Rank-one return counterexample to direct convexity, independently algebraic.
z,u=s.symbols('z u')
g=(1+u)/(2*(1-z))+(1-u)/(2*(1+z))
B=s.simplify(1-1/g)
assert s.simplify(s.series(B,z,0,3).removeO()-u*z-(1-u*u)*z*z)==0
assert (u*u+(1-u*u)**2).subs(u,1/s.sqrt(2))==s.Rational(3,4)
assert s.simplify(B.subs(u,0))==z*z
print("exact two-point Schur Jensen counterexample 3/4 vs 1")
# Generic transport circle count discrepancy exact enumeration on a finite grid.
count=0
for N in (5,7,11):
 for a,b,R in itertools.product(range(N),range(N),range(N+1)):
  h=sum((((a-o)%N)<R)!=(((b-o)%N)<R) for o in range(N))
  dist=min((a-b)%N,(b-a)%N)
  assert h<=2*min(dist,R,N-R);count+=1
print("exact circular indicator transport cases",count)
