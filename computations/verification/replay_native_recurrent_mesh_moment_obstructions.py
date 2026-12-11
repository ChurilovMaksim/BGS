"""Exact packing and compact test arithmetic, not a practical recurrence-time estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


from fractions import Fraction as Q
import json
from itertools import product
from math import prod

R=(3,4,2,3)

def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def apply(A,x):
 a,b,c,d=A;u,v=x
 return a*u+b*v,c*u+d*v

def det(A):
 a,b,c,d=A
 return a*d-b*c

def wedge(x,y):
 return x[0]*y[1]-x[1]*y[0]

def q(x):
 return wedge(x,apply(R,x))

def packing():
 P=(1,0,0,1);out=[]
 for m in range(1,81):
  P=mul(P,R);A=(P[0]-1,P[1],P[2],P[3]-1);D=det(A)
  adj=(A[3],-A[1],-A[2],A[0]);ct=0
  for k in product(range(-7,8),repeat=2):
   if k==(0,0):continue
   v=apply(adj,k);x=tuple(Q(vi,D) for vi in v)
   assert apply(A,x)==k
   assert abs(q(k))>=1 and q(k)==D*q(x)
   assert abs(q(x))<=8*max(abs(t) for t in x)**2
   ct+=1
  if m in (1,2,8,17,40,80):out.append(dict(clock=m,determinant_digits=len(str(abs(D))),lifts_checked=ct))
 return out

def moment_arith():
 total=0
 for n in range(4,1001):
  assert Q(1,n*n)+Q(1,32)<=Q(1,8)
  for r in range(2,min(12,n)+1):
   if n>=2*r:
    falling=prod(n-j for j in range(r))
    assert falling*2**r>=n**r
    total+=1
 return total

if __name__=='__main__':
 print(json.dumps(dict(
    scope="Exact arithmetic of the original compatible-grid quadratic form and test support; no clock-onset estimate",
    exact_lift_recurrences=80*224,
    selected_clocks=packing(),
    native_factorial_checks=moment_arith(),
    origin_probability="1/(16N)",
    trace_real_part_lower="N*cos(2*pi/N^3)"),indent=2))
