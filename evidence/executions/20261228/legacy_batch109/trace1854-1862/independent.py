import sys
if not __debug__: raise RuntimeError("run without optimization")
from fractions import Fraction as F
from itertools import product
from math import comb
L=((3,-4),(-2,3))
def mat(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,b): return tuple(sum(A[i][k]*b[k] for k in range(2)) for i in range(2))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
I=((1,0),(0,1)); P=I
binary=0
for m in range(1,11):
 P=mat(P,L); A=((1-P[0][0],-P[0][1]),(-P[1][0],1-P[1][1]))
 det=A[0][0]*A[1][1]-A[0][1]*A[1][0]; seen=set()
 for w in product((0,1),repeat=m):
  z=(0,0)
  for b in w:z=add(mv(L,z),(b,-b))
  u=(F(A[1][1]*z[0]-A[0][1]*z[1],det),F(-A[1][0]*z[0]+A[0][0]*z[1],det))
  assert u not in seen;seen.add(u); v=u
  for b in w:
   assert all(-F(1,2)<=x<F(1,2) for x in v)
   v=add(mv(L,v),(b,-b))
  assert v==u
  binary+=1
 assert len(seen)==2**m
print("exact binary cyclic lifts:",binary)
# Independently multiply tapered Laurent coefficients, verify only the cited three-term support remains.
count=0
for ell in range(20,101):
 a,b=ell//4,3*ell//4
 for r in (F(1,2),F(9,10),F(99,100)):
  def w(s): return max(F(0),min(F(1),F(b-abs(s),b-a)))
  def k(s):return w(s)*r**abs(s)
  for s in range(ell+1):
   d=(1+r*r)*k(s)-r*(k(s-1)+k(s+1))
   expected={0:1-r*r,a:r**(a+2)/(b-a),b:-r**b/(b-a)}.get(s,-(1-r*r)*r**s/(b-a) if a<s<b else 0)
   assert d==expected;count+=1
print("exact tapered Poisson coefficients:",count)
# Defect telescoping test of finite weighted shift on rational vector: true powers, all lags.
count=0
for n in range(2,36):
 r=F(3,5); x=[F(i+1,n) for i in range(n)]
 def shift(x):return [0]+[r*q for q in x[:-1]]
 def dot(a,b):return sum(u*v for u,v in zip(a,b))
 def defect(a,b): return dot(a,b)-dot(shift(a),shift(b))
 v=[x]
 for j in range(2*n+2):v.append(shift(v[-1]))
 for s in range(1,n+3):
  assert dot(x,v[s])==sum(defect(v[j],v[j+s]) for j in range(n))+dot(v[n],v[n+s]);count+=1
print("exact finite all-lag telescopes:",count)
