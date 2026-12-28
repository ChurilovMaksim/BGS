#!/usr/bin/env python3
"""Independent exact rational finite rank-cutoff and volume tests."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from math import prod
def check(c,msg):
    if not c: raise RuntimeError(msg)
def det(M):
    if not M:return Q(1)
    return sum((-1)**i*M[0][i]*det([r[:i]+r[i+1:] for r in M[1:]]) for i in range(len(M)))
def gram(X):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*X)] for a in zip(*X)]
def mm(A,B):
    return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
count=0
for d in range(1,8):
 for s0 in combinations_with_replacement([Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)],d):
  s=tuple(reversed(s0))+(Q(0),)*16
  for u in [Q(1,4),Q(1,2),Q(3,4),Q(1)]:
   r=max(1,sum(v>=u for v in s[:d]))
   R=2*r
   check(all(v<u for v in s[r:]),'threshold order')
   check(prod(s[:R])<=u**r,'rank product')
   for k in range(6):
    # Positive diagonal contraction: time t=km+q, m=1.
    z=tuple(v**k for v in s[:d])+(Q(0),)*16
    check(z[R-1]**2<=u**k,'even-root bound')
    check(sum(z[R-1:])**2<=d*d*u**k,'nuclear tail')
    count+=1
# Exact volume identity and contraction for rectangular floating-free frames.
volume_count=0; rank_deficient=0
for a,b,c,e in product([Q(-1,2),Q(0),Q(1,2)],repeat=4):
 X=[[a,b],[c,e],[a+c,b+e]]
 for q1,q2,q3 in product([Q(0),Q(1,2),Q(1)],repeat=3):
  D=[[q1,0,0],[0,q2,0],[0,0,q3]]
  DX=mm(D,X)
  g=det(gram(X));h=det(gram(DX))
  check(0<=h<=g,'contractive Gram volume')
  if g==0:
   rank_deficient+=1;check(h==0,'rank-deficient frame survives only at zero volume')
  volume_count+=1
# Nonnormal weighted cyclic shift, exact singular values from orthogonal
# columns of D^t. Nonconstant weights rule out a diagonal normal simulation.
shift_cases=0
for d in range(2,7):
 for w in product([Q(0),Q(1,2),Q(1)],repeat=d):
  def singular(k):
   return sorted([prod(w[(i+j)%d] for j in range(k)) for i in range(d)],reverse=True)+[Q(0)]*16
  for m in [1,2,3]:
   u=Q(1,2);r=max(1,sum(v>=u for v in singular(m)[:d]));R=2*r
   for t in range(12):
    z=singular(t)
    check(z[R-1]**2<=u**(t//m),'weighted-shift actual power rank')
    check(sum(z[R-1:])**2<=d*d*u**(t//m),'weighted-shift tail')
    shift_cases+=1
# Negative controls: false count, omission of middle noncontractive block.
check(prod([Q(1),Q(1),Q(1),Q(1)])>Q(1,2)**2,'false threshold count')
check(Q(1,2)*4>Q(1,2),'residual contraction necessary')
print(f'PASS {count} exact diagonal rank/time/tail cases; {volume_count} exact Gram volume cases ({rank_deficient} rank deficient); {shift_cases} weighted cyclic-shift actual power cases; 2 negative controls')
