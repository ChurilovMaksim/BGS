"""Independent small integer/rational checks for 1700–1720 only."""
if not __debug__:raise RuntimeError("assertions required")
from fractions import Fraction as F
from math import isqrt
import itertools
# Exact recurrence of stable/unstable traces, divisibility factor for even/odd.
L=((3,-4),(-2,3)); I=((1,0),(0,1)); Li=((3,4),(2,3))
def mat(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def scale(a,A):return tuple(tuple(a*x for x in row) for row in A)
powers=[I]; inverse=[I]
for k in range(1,42):powers.append(mat(L,powers[-1]));inverse.append(mat(Li,inverse[-1]))
c0,c1=0,1; c=[c0,c1]
for t in range(2,20):c.append(6*c[-1]-c[-2])
for t in range(1,20):
 assert sub(powers[2*t],I)==scale(c[t],mat(powers[t],sub(L,Li)))
 d=1+sum(powers[j][0][0]+powers[j][1][1] for j in range(1,t+1))
 assert sub(powers[2*t+1],I)==scale(d,mat(powers[t],sub(L,I)))
print("38 exact parity mesh identities")
# Finite detector for all odd moduli, including non-prime-power modulus.
T=((3,2),(4,3)); Ti=((3,-2),(-4,3))
def mv(A,v):return tuple(sum(A[i][k]*v[k] for k in range(2)) for i in range(2))
def moddist(x,N):return min(x%N,(-x)%N)
count=0
for N in [9,15,21,35]:
 vp=[(1,0)]; vn=[(1,0)]
 for j in range(1,8): vp.append(mv(T,vp[-1]));vn.append(mv(Ti,vn[-1]))
 for d in itertools.product(range(N),repeat=2):
  if d==(0,0): continue
  assert max(moddist(v[0]*d[1]-v[1]*d[0],N) for v in vp+vn)*16>=N
  count+=1
print("full-sector finite nonzero detectors",count)
# Exact split order lift through 44, no floating operations.
p=41; root=17
for n in range(2,45):
 q=p**n; old=q//p
 root=next(root+j*old for j in range(p) if ((root+j*old)**2-2)%q==0)
 mu=3+2*root;P=5*p**(n-1)
 assert pow(mu,P,q)==1 and pow(mu,P//p,q)!=1 and pow(mu,P//5,q)!=1
print("43 exact split order lifts")
# Independent root-class count quadratic (small prime).
count=0
for p in [3,5,7]:
 for t in [1,2]:
  q=p**t
  for a,b,c in itertools.product(range(q),repeat=3):
   if a%p==0 and b%p==0:continue
   roots=sum((a*u*u+c*u-b)%q==0 for u in range(1,q) if u%p)
   if a%p==0: assert roots<=1
   else:
    d=(c*c+4*a*b)%q;v=0
    while v<t and d%p**(v+1)==0:v+=1
    assert roots**2<=4*p**v
   count+=1
print("exact primitive quadratic root bounds",count)
# Shared finite kernel witness rational final margin.
q=F(903,1000)
v=F(898,1000)-q**32/8-7*q**40/8-F(1,128)
assert v>F(8706,10000)
print("finite Gibbs witness lower",float(v))
# Independent numerical-bound comparisons via exact rationals.
assert F(279,100)*F(717,1000)>2+F(40001,10**10)
assert F(42,10)>F(2365,1000)*F(1671,1000)+F(215,1000)*(1+F(2,10**6))
assert F(1671,1000)**2>F(279,100)
for n in range(34,45):
 N=41**n;beta=F(N,10**80);m=F(5*N,4)
 if n==34: c=F(46,1000)
 else:c=2000/(beta*beta*m)
 L=10**42 if n<42 else 15*10**40
 coef=F(2223 if n<42 else 2226,1000)
 cap=F(228 if n<42 else 94,1000)
 assert c*(coef+F(168,10)*L*beta*beta)**2<cap
print("11 independent exact transport margins")
