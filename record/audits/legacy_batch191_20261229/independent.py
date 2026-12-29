"""Independent divisibility, nonunit torsion and exact full-vector anchoring."""
from itertools import product
from math import gcd
from fractions import Fraction as F
from collections import Counter
def need(x):
 if not x:raise ValueError('finite control failed')
count=Counter()
for m in product(range(-7,8),repeat=2):
 if gcd(*m)!=1:continue
 for a in list(range(-14,0))+list(range(1,15)):
  for A in range(1,16):
   need((all(A*x%a==0 for x in m))==(A%a==0))
   if A%a==0:need(abs(a)<=A)
   count['primitive']+=1
# Approximate *ordinary* translations via real nearest t/a, not modular inverse.
for N in (9,15,25,41,81,121):
 for a in range(-10,11):
  if not a:continue
  for u in range(-20,21):
   t=F(u,23)
   x=t*N/a; j=(2*x.numerator+x.denominator)//(2*x.denominator)
   need(abs(F(a*j,N)-t)<=F(abs(a),2*N))
   count['torsion']+=1
# Exact full-vector gauge anchors through odd composite moduli, arbitrary
# actual prior state and vector marks. Enumerate free last-mark determination.
for N in (3,5,9):
 G=list(product(range(N),repeat=2))
 def step(a,b):return ((3*a[0]+2*a[1]+b[0])%N,(4*a[0]+3*a[1]+b[1])%N)
 for a,t,b in product(G,G,G):
  nxt=step(a,b)
  required=((t[0]-3*a[0]-2*a[1])%N,(t[1]-4*a[0]-3*a[1])%N)
  need(step(a,required)==t)
  need((nxt==t)==(b==required))
  count['anchor']+=1
# Nonzero anchor dual cannot induce identically zero mark frequencies: simple
# exact triangular backwards recursion for any fixed calendar intervals.
for N in (3,5,9):
 G=list(product(range(N),repeat=2))
 for xi,eta in product(G,repeat=2):
  # anchors at times 1 and 3; mark dual coefficients via C^T.
  def CT(x):return ((3*x[0]+4*x[1])%N,(2*x[0]+3*x[1])%N)
  q0=tuple((a+b)%N for a,b in zip(xi,CT(CT(eta))))
  q1=CT(eta);q2=eta
  need((q0==q1==q2==(0,0))==(xi==eta==(0,0)))
  count['dual']+=1
print('PASS independent exact controls',dict(count),'total',sum(count.values()))
