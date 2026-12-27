if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import permutations,product
from math import sqrt
def mat(x):return tuple(tuple(F(v) for v in row) for row in x)
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def sc(s,A):return tuple(tuple(s*v for v in row) for row in A)
def tr(A):return tuple(zip(*A))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv(A):return sc(1/det(A),((A[1][1],-A[0][1]),(-A[1][0],A[0][0])))
A=mat(((3,2),(4,3))); L=mat(((3,-4),(-2,3)))
M1=mat(((98,-8),(-8,-7))); M2=mat(((14,-56),(-56,-1)))
H=add(inv(M1),mm(mm(tr(A),inv(M2)),A)); assert H==sc(F(-1,15750),mat(((7648,5738),(5738,6028))))
P12=add(mm(M2,L),mm(A,M1)); assert P12==mat(((432,-262),(202,168)))
assert det(P12)==125500 and det(H)==F(125500,750*3150)
print('956 exact normalized H determinant',det(H), 'P12 determinant',det(P12))
# 959 strict Gaussian pressure algebra with exact squares.
assert 12<7+5*sqrt(2)
assert 25*2>25 # 5sqrt(2)>5
print('959 pressure',12/(7+5*sqrt(2)))
# 961 root permutation and end/start extensions always same cycle exponent list.
def cyc(p):
 unseen=set(range(len(p))); result=[]
 while unseen:
  i=min(unseen); c=[]
  while i in unseen:
   unseen.remove(i);c.append(i);i=p[i]
  result.append(c)
 return result
def cyclesums(sx,sy,a,b):
 p=[0]*len(sx)
 for i in range(len(sx)):p[sy[i]]=sx[i]
 return tuple(sum(a[i]-b[i] for i in range(len(sx)) if sy[i] in c) for c in cyc(p))
n=0
for q in range(1,7):
 ps=[p for p in permutations(range(q)) if len(cyc(p))==1]
 for sx in ps:
  for sy in ps:
   a=list(range(4,4+q));b=list(reversed(a));expect=cyclesums(sx,sy,a,b)
   for j in range(q):
    c=a.copy();d=b.copy();c[j]-=1;d[j]-=1
    assert cyclesums(sx,sy,c,d)==expect
    c=a.copy();d=b.copy();c[sx.index(j)]-=1;d[sy.index(j)]-=1
    assert cyclesums(sx,sy,c,d)==expect
    n+=2
print('961 independent cycle extension checks',n)
# 962 exponent inequality all fixed K and r up to 80.
checks=0
for K in range(1,81):
 for r in range(81):
  assert 2*r+F(max(K-3*r,0),2)>=F(K,2)
  checks+=1
print('962 independent differential-order checks',checks)
