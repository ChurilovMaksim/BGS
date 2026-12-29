"""Independent formal-MGF and exact integer tests for the one-pulse candidate, not an asymptotic proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from math import factorial
from random import Random
import json

def tr(a):return a[0][0]+a[1][1]
def det(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def psd(r):
  x,y,z,t=[r.randrange(-3,4) for _ in range(4)]
  return ((x*x+z*z,x*y+z*t),(x*y+z*t,y*y+t*t))
def centered_joint_mgf(A,B,top=2):
  a,b=tr(A),tr(B)
  d={(1,0):-a,(0,1):-b,(2,0):det(A),(0,2):det(B),(1,1):a*b-tr(mm(A,B))}
  inv={(0,0):F(1)}
  for n in range(1,2*top+1):
    for i in range(top+1):
      j=n-i
      if 0<=j<=top:
        inv[i,j]=-sum(v*inv.get((i-k,j-l),0) for (k,l),v in d.items())
  def moment(i,j):
    return factorial(i)*factorial(j)*sum(inv[i-k,j-l]*F((-a)**k,factorial(k))*F((-b)**l,factorial(l)) for k in range(i+1) for l in range(j+1))
  return moment
def main():
  rng=Random(42378142); count=noncomm=0; lag=cal=sharp=0
  for _ in range(420):
    A,B=psd(rng),psd(rng)
    f=centered_joint_mgf(A,B)
    ab=mm(A,B); v=2*tr(ab)**2+4*tr(mm(mm(A,A),mm(B,B)))+2*tr(mm(ab,ab))
    assert f(2,2)-f(2,0)*f(0,2)==v
    assert v>=2*tr(ab)**2
    count+=1; noncomm+=int(ab!=mm(B,A))
  for n in range(1,17):
   for t in range(1,13):
    for k in range(-19,20):
      pairs=[(u,a) for u in range(n) for a in range(t) if a-u==k]
      assert len(pairs)==max(0,min(n,t-k)-max(0,-k))
      lag+=1
  for d in range(3,27):
    for L in range(1,1+d//2):
      for H in range(1,9):
        counts=[[sum(h%d==j for h in range(i*L,(i+1)*L)) for j in range(d)] for i in range(H)]
        A=[sum(c[j] for c in counts) for j in range(d)]
        v=F(sum(z*z for z in A),H*H*L)
        assert v>=F(L,d)
        ov=[[F(sum(x*y for x,y in zip(c,e)),L) for e in counts] for c in counts]
        assert v==sum(map(sum,ov),F(0))/(H*H)
        assert sum((z*z for row in ov for z in row),F(0))/(H*H)>=v*v
        cal+=1; sharp+=int(H*L%d==0 and v==F(L,d))
  print(json.dumps(dict(status='PASS',polynomial_MGF=count,noncommuting=noncomm,orientation_integer_delays=lag,clock_calendar_models=cal,exact_cluster_sharp=sharp)))
if __name__=="__main__":main()
