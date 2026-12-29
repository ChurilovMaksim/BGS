"""Finite exact reference checks, not a proof of weak native Sine convergence."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json,itertools,random

class R:
 def __init__(self,a,b=0): self.a,self.b=Q(a),Q(b)
 @staticmethod
 def lift(x):return x if isinstance(x,R) else R(x)
 def __add__(self,y):
  y=R.lift(y);return R(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __neg__(self):return R(-self.a,-self.b)
 def __sub__(self,y):return self+-R.lift(y)
 def __rsub__(self,y):return R.lift(y)+-self
 def __mul__(self,y):
  y=R.lift(y);return R(self.a*y.a+15*self.b*y.b,self.a*y.b+self.b*y.a)
 __rmul__=__mul__
 def __truediv__(self,y):
  y=R.lift(y);d=y.a*y.a-15*y.b*y.b;assert d!=0
  return self*R(y.a/d,-y.b/d)
 def __eq__(self,y):
  y=R.lift(y);return (self.a,self.b)==(y.a,y.b)
 def __repr__(self):return f'R({self.a},{self.b})'
def moment(k):return {0:Q(7,24),1:Q(-1,8),2:Q(-1,48)}.get(abs(k),Q(0))
def solve(a,b):
 n=len(b);a=[list(x)+[y] for x,y in zip(a,b)]
 for j in range(n):
  assert a[j][j]!=0
  d=a[j][j];a[j]=[x/d for x in a[j]]
  for k in range(n):
   if k==j:continue
   d=a[k][j];a[k]=[x-d*y for x,y in zip(a[k],a[j])]
 return [x[-1] for x in a]

def run():
 s=R(-4,-1); gamma=R(4,1)/48; A=R(0);B=R(0);sj=R(1)
 for p in range(31):
  n=p+2
  if p==0:sj=s*s;A=s+sj;B=s*s+sj*sj
  else:sj=sj*s;A+=sj;B+=sj*sj
  i_formula=gamma*(1+(n+B-2*A)/(n*B-A*A))
  if p==0:i_exact=moment(0)
  else:
   v=[moment(p-j) for j in range(p)]
   a=solve([[moment(i-j) for j in range(p)] for i in range(p)],v)
   i_exact=moment(0)-sum(x*y for x,y in zip(a,v))
  assert i_formula==i_exact
  assert i_exact>Q(1,8) # coarse exact lower check
 for c in [Q(i,j) for i in range(-20,21) for j in range(1,8)]:
  coeff={-1:Q(1),0:-c,1:Q(1)}
  L=sum(a*b*moment(i-j) for i,a in coeff.items() for j,b in coeff.items())
  assert L==(13+12*c+7*c*c)/24
  assert L>=Q(55,168)
  if c>=-Q(2,3):assert L>=Q(73,216)
 rng=random.Random(243227)
 cell=0
 for M in range(1,30):
  for _ in range(1000):
   n=[rng.randrange(10) for _ in range(M)];t=sum(n)
   if t>2*M:
    assert t*t<=2*M*sum(x*(x-1) for x in n);cell+=1
 return dict(status='PASS',gram_quadratic_field_exact=31,recurrence_exact=287,ui_cell_controls=cell)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
