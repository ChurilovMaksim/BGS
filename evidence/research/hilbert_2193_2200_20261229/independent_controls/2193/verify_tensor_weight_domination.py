"""Small exact compression and noncommuting controls; finite, no Weyl or physical asymptotic evidence."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
import sympy as s
import json
from itertools import product
from collections import Counter
I=s.I;Q=s.Rational;C=Counter()
def ck(k,t):
 if not t: raise ArithmeticError(k)
 C[k]+=1
def v(P,t):
 return (P**t).applyfunc(s.expand_complex)
def ps(A):return A[0,0]>=0 and A[1,1]>=0 and A.det()>=0 and A==A.H
W=[s.Matrix([[0,1],[0,0]]),s.Matrix([[s.Rational(3,5),4*I/5],[4*I/5,s.Rational(3,5)]]),s.Matrix([[0,0],[I,0]]),s.diag(1,-I)]
ck('spectator genuinely noncommutes',W[0]*W[2]!=W[2]*W[0])
U=s.Matrix([[Q(3,5),-4*I/5],[Q(4,5),3*I/5]])
ck('system unitary',U.H*U==s.eye(2))
def P(t):return v(U,t).applyfunc(lambda q:(q*q.conjugate()).expand())
def a(t):return s.trace(P(t))/2
PT=lambda A: (A[:2,:2]+A[2:,2:])/2
for times in ([0,1,-1,2],[-2,1,3],[1,1,3,-2],[0,0,0],[2,-3]):
 b=len(times);pp=[P(t) for t in times];A=sum((a(t-u) for u in times for t in times),s.S(0))/b**2
 for j in range(4):
  ww=[W[(j+d)%4] for d in range(b)]; K=sum((s.kronecker_product(p,w) for p,w in zip(pp,ww)),s.zeros(4))/b
  for k,ops in enumerate((ww,[w.H for w in ww])):
   R=sum((a(t-u)*o.H*p for u,o in zip(times,ops) for t,p in zip(times,ops)),s.zeros(2))/b**2
   r0=PT(K.H*K if k==0 else K*K.H);alg=lambda X:X.applyfunc(lambda q:s.simplify(s.expand_complex(q)))
   ck('positive partial trace compression defect',ps(alg(R-r0)))
   ck('real-positive return weighted auxiliary domination',ps(alg(A*s.eye(2)-R)))
# Cyclic shift M=4, linear full period, Fourier code. Lifted operator on time-frequency tensor: one per matched pair.
roots=[1,I,-1,-I]
for j,x in product(range(4),repeat=2):
 ck('exact Fourier channel pin for shift spectator',sum(roots[(j-x)*d%4] for d in range(4))==4*int(j==x))
print(json.dumps(dict(C),sort_keys=True))
