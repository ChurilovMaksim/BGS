#!/usr/bin/env python3
"""Independent exact finite Markov analog of auxiliary-period common density.
Not actual nonlinear native pressure proof."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import isqrt
import random,json
rng=random.Random(2741)
def mm(A,B):return [[sum(A[i][k]*B[k][j]for k in range(2))for j in range(2)]for i in range(2)]
def mp(A,k):
 M=[[Q(1),Q(0)],[Q(0),Q(1)]]
 while k:
  if k%2:M=mm(M,A)
  A=mm(A,A);k//=2
 return M
def mass(P,w):
 out=Q(1)
 for i,j in zip(w,w[1:]):out*=P[i][j]
 return out
def pi(P):
 a=P[0][1];b=P[1][0];return (b/(a+b),a/(a+b))
def equilibrium(P,w):return pi(P)[w[0]]*mass(P,w)
P=[[Q(2,3),Q(1,3)],[Q(1,4),Q(3,4)]]
counts=dict(auxiliary_period=0,equilibrium_ratio=0,long_period=0,pressure_drift_adverse=0,reverse_marked_density=0)
worst=0.
for N in (41,64,127,256,512,1024,1681):
 J=isqrt(N)+1;eta=Q(1,N*N);H=[[P[0][0]+eta,P[0][1]-eta],[P[1][0]-2*eta,P[1][1]+2*eta]]
 assert all(sum(x)==1 and min(x)>0 for x in H)
 for d in (16*J,2*N+1):
  A=mp(P,d-J+1);B=mp(H,d-J+1)
  for w in [[0]*J,[1]*J,[i%2 for i in range(J)]]+[[rng.randrange(2)for _ in range(J)]for _ in range(17)]:
   r=equilibrium(H,w)/equilibrium(P,w)
   assert abs(r-1)<=Q(50*J,N*N)
   worst=max(worst,float(abs(r-1)*N*N/J));counts['equilibrium_ratio']+=1
   actual=(mass(H,w)*B[w[-1]][w[0]])/(mass(P,w)*A[w[-1]][w[0]])
   delta=abs(actual-r)
   # Two-state stochastic second eigenvalue has modulus <1/2 here.
   # The marked endpoint mass perturbation is geometric in remaining lag.
   assert delta<=Q(100,2**(d-J+1))
   counts['auxiliary_period'if d==16*J else'long_period']+=1
   # Compare exact h/0 weighted cylinder sums at this auxiliary period;
   # their ratio is a convex combination of wordwise factors.
   lo=(1-8*eta)**d;hi=(1+8*eta)**d
   assert lo<=actual<=hi
   counts['reverse_marked_density']+=1
 # Multiplying the transition by a scalar leaves equilibrium unchanged
 # but changes every m-step raw positive return weight by (1+eta)^m.
 # This would swamp the auxiliary J/N² estimate as m/J→∞.
 drift=(1+eta)**(4*N)
 assert drift-1>=Q(4,N) and drift-1>Q(J,N*N)
 counts['pressure_drift_adverse']+=1
print(json.dumps(dict(counts=counts,max_scaled_equilibrium_ratio=worst,scope='positive two-state normalized Markov cylinder and wrong-pressure adverse factor only, not a proof of native dynamical pressure',status='PASS'),sort_keys=True))
