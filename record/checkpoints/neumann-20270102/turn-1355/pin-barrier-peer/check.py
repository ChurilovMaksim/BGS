import json,itertools,random,math,cmath
from fractions import Fraction as Q
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
I=((1,0),(0,1)); H=((1,-2),(-2,5))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def neg(A):return tuple(tuple(-x for x in row) for row in A)
def sub(A,B):return add(A,neg(B))
def scale(a,A):return tuple(tuple(a*x for x in row) for row in A)
def inv(A):
 a,b=A[0];c,d=A[1];det=a*d-b*c
 return ((Q(d,det),Q(-b,det)),(Q(-c,det),Q(a,det)))
def power(A,n):
 if n<0:return power(inv(A),-n)
 B=I
 while n:
  if n&1:B=mul(B,A)
  n//=2;A=mul(A,A)
 return B
for h in range(1,110):
 s,e=divmod(h,2)
 B=I if not e else add(H,I)
 A=add(power(H,h),I)
 denom=mul(power(H,s),B)
 q=Q(A[0][0],denom[0][0])
 check(q.denominator==1 and A==scale(q,denom),'exact anti-grid denominator')
 for j in range(-9,10):
  actual=mul(power(H,-s-j),inv(A))
  model=scale(-1/q,mul(inv(B),power(H,e-j)))
  check(sub(actual,model)==power(H,e-j-h+s),'exact midpoint translation')
  check(all(x.denominator==1 for row in sub(actual,model) for x in row),'integer deck')
# Anti-grid comparator: Dirichlet at residue points in full mesh, exact roots on cyclic group.
for q in range(1,17):
 for e in [0,1]:
  B=I if not e else add(H,I)
  grid=set()
  for a,b in itertools.product(range(8*q),repeat=2):
   p=(Q(a,8*q),Q(b,8*q))
   z=[q*sum(B[i][j]*p[j] for j in range(2)) for i in range(2)]
   if all(x.denominator==1 for x in z):grid.add((a,b))
  check(len(grid)==q*q*(8 if e else 1),'true shifted grids')
  # H invariant and opposite; exactly one score=1 in whole grid.
  for a,b in grid:
   check(tuple(sum(H[i][j]*[a,b][j] for j in range(2))%(8*q) for i in range(2)) in grid,'H symmetry')
   check(((-a)%(8*q),(-b)%(8*q)) in grid,'opposite symmetry')
  check((0,0) in grid,'zero in anti-grid')
  if q>=3:
   # injective broad draw, mod qB; any small square difference cannot lie in qB Z²
   R=(q-1)//2
   reduced=set()
   for d in itertools.product(range(-R,R+1),repeat=2):
    v=[sum(inv(B)[i][j]*d[j] for j in range(2))/q for i in range(2)]
    reduced.add(tuple(x%1 for x in v))
   check(len(reduced)==(2*R+1)**2,'uniform broad atom cap')
# trace-zero unitary and opposite half construction, finite actual dimensions.
for N in [3,5,7,41,83]:
 for P in [0,1]:
  phases=[2*math.pi*j/N for j in range(N)]
  phases=[x-2*math.pi if x>math.pi else x for x in phases]
  v=sum(cmath.exp(1j*(1-P)*x) for x in phases)/N
  check(abs(abs(v)**2-P)<1e-12,'opposite half score')
print(json.dumps({'status':'PASS','checks':C},sort_keys=True))
