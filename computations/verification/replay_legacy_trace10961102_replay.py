if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import random
rng=random.Random(1102)
p=41
# 1097 exact distinct Cayley parameters and complete residue lifts
def matmul(a,b,N):return tuple(tuple(sum(a[i][k]*b[k][j]for k in range(2))%N for j in range(2))for i in range(2))
S=((3,4),(2,3));I=((1,0),(0,1))
n=0
for k in [1,2,3]:
 N=p**k;T=5*N//p;A=I;gammas=set()
 for j in range(1,T+1):
  A=matmul(A,S,N)
  if j%5==0:continue
  a,b=A[0];g=b*pow(8*(a-1),-1,N)%N
  assert g not in gammas;gammas.add(g)
  w=8*g%N
  assert (1+4*pow(w*w-2,-1,N))%N==a
  assert w*(a-1)%N==b
  n+=1
 assert A==I and len(gammas)==4*N//p
 assert len({x%p for x in gammas})==4
 assert all(sum(y%p==x for y in gammas)==N//p for x in {g%p for g in gammas})
print("1097 Cayley distinct and exact residue lifts",n)
# square completion direct at arbitrary x for N=p²; Weyl trace completion uses coefficient gamma.
N=p*p; A=I;n=0
for j in range(1,40):
 A=matmul(A,S,N)
 if j%5==0:continue
 a,b=A[0]; ib=pow(b,-1,N);i2=pow(2,-1,N)
 for l,k in product(range(-1,2),range(-9,10)):
  x=rng.randrange(N)
  phase=(-ib*((a*i2)*((x+l)**2+x*x)-(x+l)*x)+k*(x+l*i2))%N
  # quadratic coefficient -(a-1)/b and linear k-(a-1)l/b.
  q=-(a-1)*ib;linear=k-(a-1)*ib*l
  completed=(q*(x+linear*pow(2*q,-1,N))**2+b*pow(8*(a-1),-1,N)*(2*k*k-l*l))%N
  assert phase==completed;n+=1
print("1097 bare slope square completions",n)
# 1098 nonconstant weights: Jensen identity in exact rational arithmetic, spectral positive form
n=0
for d in range(2,9):
 for _ in range(25):
  W=[[F(0)]*d for i in range(d)]
  for i in range(d):
   for j in range(i,d):W[i][j]=W[j][i]=F(rng.randrange(1,20),rng.randrange(1,8))
  r=[sum(a)for a in W];P=[[w/r[i]for w in W[i]]for i in range(d)]
  x=[F(rng.randrange(-6,7),rng.randrange(1,7))for i in range(d)]
  Px=[sum(a*b for a,b in zip(row,x))for row in P]
  Wx=[sum(a*b for a,b in zip(row,x))for row in W]
  Wr=[sum(a*b for a,b in zip(row,r))for row in W]
  lhs=sum(a*b*b for a,b in zip(Wr,x))-sum(a*a for a in Wx)
  rhs=sum(r[i]**2*(sum(P[i][j]*x[j]**2 for j in range(d))-Px[i]**2)for i in range(d))
  assert lhs==rhs>=0
  inv2=sum(r[i]*(x[i]**2-Px[i]**2)for i in range(d))
  assert min(r)*inv2<=lhs<=max(r)*inv2
  h1=sum(r[i]*x[i]**2-x[i]*Wx[i]for i in range(d))
  assert lhs<=2*max(r)*h1
  n+=1
print("1098 exact noncommuting weighted two-hop Dirichlet forms",n)
# 1099 finite-time average lag weights and 1100 exact chord multiplier identities
n=0
for H in range(1,100):
 counts={r:sum(a-b==r for a,b in product(range(H),repeat=2))for r in range(1-H,H)}
 assert counts=={r:H-abs(r)for r in range(1-H,H)}
 n+=1
print("1099 Fejer lag weights",n)
# 1101 full principal subgroup orbit and upper digit distribution.
n=0
for k in [1,2,3]:
 N=p**k;B=I
 for j in range(5):B=matmul(B,S,N)
 # B1 from S^5 integer = I+41 [[82,116],[58,82]]
 for v in [(rng.randrange(N),rng.randrange(N)) for _ in range(30)]:
  if v[0]%p==v[1]%p==0:continue
  i=0 if (82*v[0]+116*v[1])%p else 1
  w=v;xs=set()
  for t in range(p**(k-1)):
   xs.add(w[i]);w=tuple(sum(a*b for a,b in zip(row,w))%N for row in B)
  assert len(xs)==p**(k-1) and all(x%p==v[i]%p for x in xs) and w==v
  n+=1
print("1101 bare full suborbit upper-digit uniformity",n)
# 1102 scalar-root locking centered norm inequalities for sparse arbitrary shifts.
n=0
for N in range(2,20):
 for k in range(1,N//2+1):
  z=[F(rng.randrange(1,10),10)*(-1)**i for i in range(k)]+[F(0)]*(N-k)
  mean=sum(z)/N;y=[w-mean for w in z]
  z2=sum(w*w for w in z)/N;y2=sum(w*w for w in y)/N
  z1=sum(abs(w)for w in z)/N;y1=sum(abs(w)for w in y)/N
  assert y2>=(1-F(k,N))*z2 and y1<=2*z1 and z2>=min(abs(w)for w in z if w)*z1
  n+=1
print("1102 centered sparse-root norm inequalities",n)
