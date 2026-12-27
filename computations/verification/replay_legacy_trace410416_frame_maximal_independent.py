if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as s
rng=Random(411)
count=0
for d in range(3,9):
 for case in range(20):
  L=4; r=2
  X=s.Matrix(d,L,[rng.randrange(-3,4) for _ in range(d*L)])
  Y=s.Matrix(d,r,[rng.randrange(-3,4) for _ in range(d*r)])
  for j in range(r):Y[0,j]=0
  if case%3==0:Y[:,1]=2*Y[:,0]
  I=s.eye(d)[:,0]; G=X.T*X;p=X.T*I;R=X.T*Y;K=Y.T*Y
  # Orthogonal projection directly via independent column basis, not pseudo inverse algorithm.
  Yb=s.Matrix.hstack(*Y.columnspace()) if Y.rank() else s.zeros(d,0)
  P=I*I.T+(Yb*(Yb.T*Yb).inv()*Yb.T if Yb.cols else s.zeros(d))
  assert P*P==P and P.T==P
  assert p*p.T+R*K.pinv()*R.T==X.T*P*X
  D=G-p*p.T-R*K.pinv()*R.T
  assert D==((s.eye(d)-P)*X).T*((s.eye(d)-P)*X)
  count+=1
print('exact singular and regular source Gram identities',count)
# exhaust circular maximal averages on all short occupancy vectors, including wrap.
checks=0
for n in range(2,8):
 for v in product(range(4), repeat=n):
  if not sum(v):continue
  M=[F(0)]*n
  for i in range(n):
   z=0
   for l in range(1,n+1):
    z+=v[(i+l-1)%n];a=F(z,l)
    for j in range(l):M[(i+j)%n]=max(M[(i+j)%n],a)
  # stronger real weak bound used for an Orlicz maximal inequality and cubic constant.
  assert sum(x**3 for x in M)<=36*sum(x**3 for x in v)
  checks+=1
print('short circular occupancy cubic maximal cases',checks)
