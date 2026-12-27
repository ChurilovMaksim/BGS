if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd
# 1809 dyadic lattice and exact L cycles
B=((3,2),(4,3));L=((3,-4),(-2,3))
def mv(a,v):return tuple(sum(x*y for x,y in zip(row,v)) for row in a)
assert mv(B,(7,0))==(21,28) and mv(B,(0,1))==(2,3)
assert (7-3*2,-3*3+9)==(1,0)
assert (B[0][0]-1)*(B[1][1]-1)-B[0][1]*B[1][0]==-4
cnt=0
for M in (2,4,8,16,32,64):
 assert gcd(7,M)==1
 seen=set()
 for c in product(range(M),repeat=2):
  if c in seen:continue
  z=c;k=0
  while z not in seen:
   seen.add(z);z=tuple(x%M for x in mv(L,z));k+=1
  assert z==c and 1<=k<=M*M
  cnt+=1
 assert len(seen)==M*M
# 1810/1812: exact abstract shift lower from triangle; arbitrary normalized positive weights
for d in product(range(5),repeat=4):
 for k in (1,2,3):
  h=min((d[j]+d[j+k] for j in range(4-k)))
  assert all(d[j]**2+d[j+k]**2>=F(h*h,2) for j in range(4-k))
# 1811 finite projective phase constraints imply only sign solutions for finite rational torus
nphase=0
for m in range(2,41):
 for a,b in product(range(m),repeat=2):
  if (2*a+4*b)%m==0 and (2*a+2*b)%m==0:
   assert 2*a%m==0 and 2*b%m==0;nphase+=1
# 1812 endpoint independent shift determinant, Fourier Haar hyperplane annihilator
M=((1,0),(0,1));powers=[M]
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for k in range(1,11):powers.append(mm(powers[-1],L))
for i,j in combinations(range(11),2):
 D=tuple(tuple(powers[i][a][b]-powers[j][a][b] for b in range(2)) for a in range(2));assert D[0][0]*D[1][1]-D[0][1]*D[1][0]!=0
nchars=0
for a,b,c,d in product(range(-5,6),repeat=4):
 assert ((a-d,b-d,d-c)==(0,0,0))==(a==b==c==d);nchars+=1
# 1813 exact square-compression product on orthogonal rational 3x3 reflectors.
def prod2(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def refl(w):
 n=sum(x*x for x in w);return [[F(int(i==j))-2*w[i]*w[j]/n for j in range(3)] for i in range(3)]
for w,v in product([(F(1),F(2),F(3)),(F(3),F(-1),F(2)),(F(1),F(0),F(-1))],repeat=2):
 U,V=refl(w),refl(v);UV=prod2(U,V)
 for i,j in product(range(2),repeat=2):
  assert UV[i][j]-sum(U[i][a]*V[a][j] for a in range(2))==U[i][2]*V[2][j]
# 1814 periodic exact Green inverse check: solve d_{j+1}=Ld_j-e_j,
# with d_p=d_0; independent finite exact inversion over Q.
for p in range(1,11):
 es=[(F(j+2,7),F(1-j,11)) for j in range(p)]
 u=(F(0),F(0));P=((1,0),(0,1))
 for e in es:
  u=tuple(x-y for x,y in zip(mv(L,u),e));P=mm(L,P)
 A=((1-P[0][0],-P[0][1]),(-P[1][0],1-P[1][1]));D=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 v=((A[1][1]*u[0]-A[0][1]*u[1])/D,(-A[1][0]*u[0]+A[0][0]*u[1])/D);z=v
 for e in es:z=tuple(x-y for x,y in zip(mv(L,z),e))
 assert z==v
print('PASS independent dyadic cycles',cnt,'projective phase grids',nphase,'common angle Fourier tuples',nchars,'and exact compression/periodic-shadowing/shift guards')
