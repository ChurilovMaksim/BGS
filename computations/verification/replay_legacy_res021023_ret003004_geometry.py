if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import ceil,floor
from itertools import product
S=((3,4),(2,3)); M=((1,0),(0,1));z=(F(5,11),F(0));r=F(1,96)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
total=0;minmargin=None
for j in range(1,4):
  M=mul(S,M)
  for sg in [-1,1]:
    c=tuple(dot(M[i],z)-sg*z[i] for i in range(2))
    radii=tuple(r*(1+sum(abs(v) for v in row)) for row in M)
    Ns=[range(ceil(c[i]-radii[i]),floor(c[i]+radii[i])+1) for i in range(2)]
    normals=[(1,0),(0,1),(-M[1][0],M[0][0]),(-M[1][1],M[0][1])]
    count=0
    for n in product(*Ns):
      d=tuple(n[i]-c[i] for i in range(2))
      def sep(w):return abs(dot(w,d))-r*(sum(abs(x) for x in w)+sum(abs(w[0]*M[0][k]+w[1]*M[1][k]) for k in range(2)))
      margin=max(map(sep,normals));assert margin>0
      minmargin=margin if minmargin is None else min(minmargin,margin)
      count+=1
    total+=count; print(j,sg,count)
assert total==30
assert F(1,11)-2*r==F(37,528) and 32*r*r==F(1,288)
print('PASS',total,'min unnormalized separating margin',minmargin)
