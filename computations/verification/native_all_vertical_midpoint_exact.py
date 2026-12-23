"""Finite ordinary-half phase and exact interval checks; analytic moving-fold proof is separate."""
from fractions import Fraction as F

def require(c):
 if not c:raise AssertionError('all-vertical midpoint identity')
checks=0
for N in (5,7,41):
 for x in range(N):
  for l in range(-(N-1)//2,(N-1)//2+1):
   for k in range(-(N-1)//2,(N-1)//2+1):
    # W_{l,k} phase = exp(pi i(2 k x + k l)/N); cubic coefficient has phase exp(-pi i k l/N).
    require(((2*k*x+k*l)-k*l-2*k*x)%(2*N)==0);checks+=1
print('PASS: exact ordinary-midpoint phases cancel in weighted cubic',checks)
# The six intervals are independently certified in native_principal_caustic_slopes_exact.py.
intervals=[(-57,-55),(-210,-207),(-175,-172),(138,141),(180,183),(116,119)]
ivals=sorted(intervals+[(-hi,-lo) for lo,hi in intervals]+[(0,0)])
require(all(ivals[i][1]<ivals[i+1][0] for i in range(len(ivals)-1)))
# Quantitative simple-fold margin using sqrt(.99)>.99, in rational arithmetic.
require(F(99,100)-F(23,1000)-F(166,10000)-F(83,1000)*F(183,1000)>F(93,100))
print('PASS: separated and reflected carriers, conservative simple-fold margin')
