if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product,combinations,permutations
from fractions import Fraction as F
from collections import Counter
import sympy as s
L=s.Matrix([[3,-4],[-2,3]])
# determinant polar exact using grid representatives for r=1,2,3 (group orders 4,32,196)
checks=0
for r in range(1,4):
 A=L**r-s.eye(2); D=abs(int(A.det())); adj=A.adjugate(); sign=1 if A.det()>0 else -1
 pts=sorted({tuple(int(x)%D for x in sign*adj*s.Matrix([a,b])) for a,b in product(range(D),repeat=2)})
 assert len(pts)==D
 def om(x,y):return x[1]*y[0]-x[0]*y[1]
 def ph(y):
  Y=s.Matrix([F(i,D) for i in y]); Z=A*Y; return (F(int(Z[0]*Z[1]),2)-F(om(Y,L**r*Y),2))%1
 def pol(y,z):return (-F(om(y,A*s.Matrix(z)),D*D))%1
 phi={y:ph(y) for y in pts}
 for y in pts:
  vals=[]
  for z in pts:
   yz=tuple((a+b)%D for a,b in zip(y,z)); assert (phi[yz]-phi[y]-phi[z]-pol(y,z))%1==0
   vals.append(pol(y,z)); checks+=1
  assert all(v==0 for v in vals)==(y==(0,0))
print('determinant quadratic polar and nondegenerate exact pairs:',checks)
# sparse unique difference for all normalized ≤4 element subsets in Z/41
n=0
for t in range(2,5):
 for rest in combinations(range(1,41),t-1):
  a=(0,)+rest;c=Counter((x-y)%41 for x in a for y in a if x!=y); assert 1 in c.values();n+=1
print('sparse unique ordered difference mod41:',n)
# Triangle/rectangle homometry exhaustive supports independent of actual isolated-class enumerations.
for p,basis in [(7,((0,0),(1,0),(0,1))),(3,((0,0),(1,0),(0,1),(1,1)))]:
 G=list(product(range(p),repeat=2)); dif=lambda seq:Counter(((x[0]-y[0])%p,(x[1]-y[1])%p) for x in seq for y in seq if x!=y); target=dif(basis)
 allowed={frozenset(((i+sg*x)%p,(j+sg*y)%p) for x,y in basis) for i,j in G for sg in (-1,1)}
 n=0
 for seq in combinations(G,len(basis)):
  if dif(seq)==target: assert frozenset(seq) in allowed; n+=1
 assert n==len(allowed)
 print('homometric supports mod',p,':',n)
# Exact reflected ratio repeated comparison.
z=s.symbols('z'); phi=sum(z**i for i in range(7)); A=s.expand((2+z**6)**2*(2+z**2)); B=s.expand((2+z)**2*(2+z**5)); A=s.rem(A,z**7-1,z); B=s.rem(B,z**7-1,z)
assert [A.coeff(z,i) for i in range(7)]==[9,4,4,0,0,2,8]; assert [B.coeff(z,i) for i in range(7)]==[9,8,2,0,0,4,4]
for eps,k in product((-1,1),range(7)):
 assert s.rem(A-eps*z**k*B,phi,z)!=0
 assert s.rem(2+z**6-eps*z**k*(2+z),phi,z)!=0
print('all 28 reflected cyclotomic root-of-unity exclusions')
# Exact independent phase moment inequality vs cycle overcount for small signed real matrices.
B=[[0,F(1,3),-F(1,4)],[F(1,3),0,F(2,5)],[-F(1,4),F(2,5),0]]; C=s.Matrix([[abs(v) for v in row] for row in B]); edges=[(i,j) for i in range(3) for j in range(3) if i!=j]
for n in range(1,7):
 mom=0
 for es in product(edges,repeat=n):
  if Counter(i for i,j in es)==Counter(j for i,j in es):
   v=F(1)
   for i,j in es:v*=B[i][j]
   mom+=v
 bound=0
 for p in permutations(range(n)):
  if any(i==p[i] for i in range(n)):continue
  done=set();val=1
  for i in range(n):
   if i in done:continue
   j=i;k=0
   while j not in done:done.add(j);k+=1;j=p[j]
   val*=s.trace(C**k)
  bound+=val
 assert abs(mom)<=bound
print('balanced phase moments/cycle overcount n=1..6')
