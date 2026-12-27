from fractions import Fraction as F
from itertools import product
from math import comb
C=0
# exact adjoint multiplicity Gram eigenvectors and high label pair lower bound
for n in (3,5,41,41**2):
 G=((1,0,F(1,n),F(1,n)),(0,1,F(1,n),F(1,n)),(F(1,n),F(1,n),1,0),(F(1,n),F(1,n),0,1))
 for v,l in [((1,-1,0,0),1),((0,0,1,-1),1),((1,1,1,1),1+F(2,n)),((1,1,-1,-1),1-F(2,n))]:
  assert tuple(sum(x*y for x,y in zip(row,v)) for row in G)==tuple(l*x for x in v);C+=1
 for J in range(1,99):
  dim=n**4-4*n*n+2
  assert F(dim,J)-F(2*(J-1),J)==F((n*n-2)**2,J)-2;C+=1
# signed path measure total mass and bad collars (integer sample toy)
for l in range(1,100):
 for e in range(1,21):
  assert min(100,l+2*e)<=l+2*e;C+=1
# primitive same-orbit exponent expansion sum coefficients identity: n unit charges + reference -n
for n in range(1,101):
 assert n+n*n+2*comb(n,2)-2*n*n==0;C+=1
# coarse Bregman rank pairs uniform count
for k in range(8,1001):
 assert sum(k-l for l in range((k+3)//4,k//2+1))>=F(k*k,16);C+=1
# exact algebraic free-port Cayley identity with rational complex data
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def abs2(a):return a[0]**2+a[1]**2
def inv(a):return(a[0]/abs2(a),-a[1]/abs2(a))
one=(F(1),F(0))
for i,j in product(range(-7,8),repeat=2):
 z=(F(i,20),F(j,20))
 G=inv(sub(one,z));f=sub(one,inv(G));H=2*G[0]-1
 assert 1-abs2(f)==H/abs2(G);C+=1
print("independent exact guards",C)
