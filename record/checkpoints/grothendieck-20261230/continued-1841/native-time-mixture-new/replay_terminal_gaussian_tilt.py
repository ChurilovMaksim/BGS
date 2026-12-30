import random, math, mpmath as mp
from fractions import Fraction as F
rng=random.Random(30122026)
mp.mp.dps=100
moments=0;freq=0;weyl=0;tail=0;normalization=0
for n in range(1,151):
 k=[F(j)-F(n-1,2) for j in range(n)]
 assert sum(v*v for v in k)==F(n*(n*n-1),12);freq+=1
for n in [2,3,7,13,31]:
 for _ in range(20):
  x=[F(rng.randrange(-40,41),17) for j in range(n)]
  for p in range(1,7):
   z=sum((a-b)**(2*p) for i,a in enumerate(x) for b in x[i+1:]);tr=[sum(y**q for y in x) for q in range(2*p+1)]
   rhs=sum(F((-1)**q*math.comb(2*p,q),2)*tr[2*p-q]*tr[q] for q in range(2*p+1));assert z==rhs;moments+=1
for n in range(2,9):
 for t in [mp.mpf('.01'),mp.mpf('.1'),mp.mpf('.5')]:
  s=t/n;k=[mp.mpf(j)-mp.mpf(n-1)/2 for j in range(n)]
  matrix=mp.matrix(n)
  for j,kj in enumerate(k):
   # polynomial Gaussian Fourier moments recurrence P_{r+1}=i*s*k*P_r+s*r*P_{r-1}
   # verify sign via actual E X^r e^{ikX}: derivative relation indeed P2=s+(i s k)^2
   vals=[mp.mpc(1),1j*s*kj]
   for r in range(1,n-1):vals.append(1j*s*kj*vals[r]+s*r*vals[r-1])
   for r in range(n):matrix[r,j]=mp.exp(-s*kj**2/2)*vals[r]
  d=n*(n-1)//2
  denom=s**d*mp.fprod(mp.factorial(j) for j in range(n))
  calc=mp.det(matrix)/(1j**d*denom)
  target=mp.exp(-(n*n-1)*t/24)
  assert abs(calc-target)<=mp.mpf('1e-75')*max(1,abs(target));normalization+=1
 for _ in range(10):
  x=sorted(rng.sample(range(-100,101),n));x=[mp.mpf(v)/101 for v in x]
  matrix=mp.matrix([[mp.exp(1j*(mp.mpf(j)-mp.mpf(n-1)/2)*xi) for j in range(n)] for xi in x])
  target=mp.fprod(2*mp.sin((b-a)/2) for i,a in enumerate(x) for b in x[i+1:]);calc=mp.det(matrix)/(1j**(n*(n-1)//2))
  assert abs(calc-target)<=mp.mpf('1e-80')*max(1,abs(target));weyl+=1
for j in range(1,9):
 for i in range(1,61):
  r=mp.mpf(i)/31;truth=-mp.log(mp.sin(r/2)/(r/2));q=(r/(2*mp.pi))**2
  approx=sum(mp.zeta(2*n)*q**n/n for n in range(1,j+1));rest=truth-approx
  assert 0<rest<=2*q**(j+1)/(1-q);tail+=1
print({'exact_frequency_sums':freq,'exact_multitrace_identities':moments,'high_precision_weyl':weyl,'high_precision_tilt_tail':tail,'high_precision_signed_normalization':normalization})
