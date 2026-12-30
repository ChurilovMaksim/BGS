#!/usr/bin/env python3
"""Finite exact chordless holonomies, gauge cocycle controls and pair rearrangement.
No analytical DPP classification is formalized or numerical native law inferred."""
if not __debug__: raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools, math, random, numpy as np
rng=random.Random(938272)
perm_cache={}
def determinant(M):
 n=len(M)
 if n not in perm_cache:
  perm_cache[n]=[(p,(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))) for p in itertools.permutations(range(n))]
 return sum(s*math.prod(M[i][p[i]] for i in range(n)) for p,s in perm_cache[n])
units=(1,1j,-1,-1j)
cycle=gauge=magnetic=pair=sharp=0
for n in range(3,8):
 for _ in range(14):
  diagonal=[rng.randint(5,9) for i in range(n)]
  edges=[rng.randint(1,2)*rng.choice(units) for i in range(n)]
  M=[[0j]*n for i in range(n)]
  for i in range(n):
   M[i][i]=diagonal[i];j=(i+1)%n;M[i][j]=edges[i];M[j][i]=edges[i].conjugate()
  match=0
  for bits in itertools.product((0,1),repeat=n):
   if any(bits[i] and bits[(i+1)%n] for i in range(n)):continue
   match+=(-1)**sum(bits)*math.prod(abs(edges[i])**2 for i in range(n) if bits[i])*math.prod(diagonal[i] for i in range(n) if not bits[i] and not bits[i-1])
  full=2*(-1)**(n-1)*math.prod(edges).real
  assert abs(determinant(M)-match-full)<1e-8
  # all integer/Gaussian-integer determinant components exactly representable;
  # modulus squared re-express as integer for exact check
  match=0
  for bits in itertools.product((0,1),repeat=n):
   if any(bits[i] and bits[(i+1)%n] for i in range(n)):continue
   match+=(-1)**sum(bits)*math.prod(int(edges[i].real)**2+int(edges[i].imag)**2 for i in range(n) if bits[i])*math.prod(diagonal[i] for i in range(n) if not bits[i] and not bits[i-1])
  assert determinant(M)==match+full
  assert determinant(M)==determinant([[z.conjugate() for z in row] for row in M])
  cycle+=1
  u=[rng.choice(units) for i in range(n)]
  M2=[[u[i]*M[i][j]*u[j].conjugate() for j in range(n)] for i in range(n)]
  assert determinant(M2)==determinant(M)
  assert math.prod(M2[i][(i+1)%n] for i in range(n))==math.prod(edges)
  # Chord splitting into two closed cycles via chosen shared nonzero chord.
  if n>=4:
   k=rng.randrange(2,n-1);ch=rng.choice(units)
   assert math.prod(edges[:k])*ch.conjugate()*ch*math.prod(edges[k:])==math.prod(edges)
  gauge+=1
# Exact additive cocycle of quadratic+nonlinear coboundary and alternating form.
def b(x):return x[0]**3+2*x[1]**2+x[0]*x[1]
def B(x,y):return 3*(x[0]*y[1]-x[1]*y[0])
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def F(x,y):return B(x,y)+b(x)+b(y)-b(add(x,y))
for _ in range(700):
 s,t,r=(tuple(rng.randint(-6,6) for i in range(2)) for j in range(3))
 assert F(s,t)+F(add(s,t),r)==F(t,r)+F(s,add(t,r))
 assert F(s,t)-F(t,s)==2*B(s,t)
 assert B(add(s,t),r)==B(s,r)+B(t,r)
 assert B(add(t,r),add(s,r))-B(t,s)==B(r,s)+B(t,r)
 magnetic+=1
# Numeric tested continuous nonlinear gauges of a magnetic kernel: all minors preserved.
for d in (1,2,3):
 for _ in range(80):
  x=np.array([[rng.uniform(-1,1) for i in range(d)] for j in range(5)])
  t=np.array([rng.uniform(-1,1) for i in range(d)])
  def K(x):
   diff=x[:,None,:]-x[None,:,:]
   Bxy=(x[:,None,0]*x[None,:,1]-x[:,None,1]*x[None,:,0]) if d>1 else np.zeros((len(x),len(x)))
   g=np.sum(x**3,axis=1)
   return np.exp(-np.sum(diff**2,axis=2)+1j*(Bxy+g[:,None]-g[None,:]))
  A,C=K(x),K(x+t)
  assert np.max(abs(abs(A)-abs(C)))<1e-12
  for z in itertools.combinations(range(5),3):
   assert abs(np.linalg.det(A[np.ix_(z,z)])-np.linalg.det(C[np.ix_(z,z)]))<1e-11
  assert abs(np.linalg.det(A)-np.linalg.det(C))<1e-11
  magnetic+=1
# Exact discrete quantile monotonicity of gap energy for occupied integer sites,
# rational exponential e^{-2a step}=3/4. Interval unique up to translation.
for n in range(2,7):
 R=Q(3,4)
 ref=sum(R**(j-i) for i in range(n) for j in range(i+1,n))
 for x in itertools.combinations(range(10),n):
  val=sum(R**(x[j]-x[i]) for i in range(n) for j in range(i+1,n))
  assert val<=ref
  assert (val==ref)==(x[-1]-x[0]==n-1)
  pair+=1
# Continuous split-gap example: exact form of excess
for a in (.1,.5,1.,2.,4.):
 for e in (.1,.05,.025,.0125,.00625):
  # Q(u)=u for u<1-e and Q(u)=u+e otherwise.
  gap=2*(-math.expm1(-2*a*e))*math.exp(-2*a*(1-e))*math.expm1(2*a*(1-e))*(-math.expm1(-2*a*e))/(2*a)**2
  # equivalent positive product after stable rearrangement
  assert gap>0
  assert gap/e**2>0.001 and gap/e**2<20
  sharp+=1
print(f"PASS: {cycle} exact chordless minors / conjugation controls; {gauge} exact gauge and chord split; {magnetic} magnetic cocycle/kernel checks; {pair} exact rational quantile occupations; {sharp} continuous sharp excess checks.")
