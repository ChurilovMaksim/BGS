if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as s
# Bernoulli mixture plus erased point exact monotone transport across rational probabilities.
count=0
for d,p in product([F(i,11) for i in range(1,11)], [F(i,13) for i in range(14)]):
 X=[(F(0),1-d),(F(1),d)]; Y=[(F(0),(1-p)*(1-d)),(d,p),(F(1),(1-p)*d)]
 i=j=0; cost=F(0); xa=X[0][1];ya=Y[0][1]
 while i<len(X) and j<len(Y):
  t=min(xa,ya); cost+=t*(X[i][0]-Y[j][0])**2; xa-=t;ya-=t
  if xa==0:
   i+=1
   if i<len(X):xa=X[i][1]
  if ya==0:
   j+=1
   if j<len(Y):ya=Y[j][1]
 assert cost==p*d*(1-d)
 count+=1
print('Bernoulli optimal PVM transport',count)
# Late-block triangular moments, phase-stationary overlap exact moments on finite circle.
for L in range(1,501):
 assert sum(d*(L-d) for d in range(1,L))==L*(L*L-1)//6
 assert sum(L-d for d in range(1,L))==L*(L-1)//2
print('late-block triangular moments 500')
# Exact finite prediction/dilation residual via positive real rank-one integer frame
rng=Random(429); N=2
# normalized (unit) frame with rational 3/5,4/5 basis rotation, each pair an ON basis.
V=s.Matrix([[1,0],[0,1],[s.Rational(3,5),s.Rational(4,5)],[-s.Rational(4,5),s.Rational(3,5)]])/s.sqrt(2)
assert V.T*V==s.eye(2)
count=0
for f in product(range(-2,3),repeat=4):
 M=s.diag(*f); T=V.T*M*V; T2=V.T*M*M*V; D=T2-T*T
 R=(s.eye(4)-V*V.T)*M*V
 assert D==R.T*R
 assert D.is_positive_semidefinite
 # risk for arbitrary real-symmetric predictor B, spectral measurement second moment B²
 for _ in range(2):
  a,b,c=[rng.randint(-2,2) for _ in range(3)]; B=s.Matrix([[a,b],[b,c]])
  risk=s.Rational(sum(x*x for x in f),4)+(B*B-2*B*T).trace()/2
  optimal=s.Rational(sum(x*x for x in f),4)-(T*T).trace()/2
  assert risk-optimal==((B-T)**2).trace()/2
 count+=1
print('Kadison residual and finite PVM optimizer',count)
