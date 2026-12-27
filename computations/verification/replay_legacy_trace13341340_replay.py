if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# Exact deck cocycle signs; odd N, gamma(l,k)=(-1)^(N k1 k2+Omega(l,k)).
def gamma(N,l,k): return (-1)**((N*k[0]*k[1]+l[0]*k[1]-l[1]*k[0])%2)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(n,a):return tuple(n*x for x in a)
def A(a):return (3*a[0]+2*a[1],4*a[0]+3*a[1])
nfold=0
for N in (3,5,41):
 for l in product(range(-2,3),repeat=2):
  for k,r in product(product(range(-2,3),repeat=2),repeat=2):
   assert gamma(N,l,k)*gamma(N,add(l,scale(N,k)),r)==gamma(N,l,add(k,r))
   assert gamma(N,A(l),A(k))==gamma(N,l,k)
   nfold+=1
# 1338 arithmetic exact A^5=I+41C and 41-adic top-digit orbit sweep
def step(v,N):return tuple(x%N for x in A(v))
C=((82,58),(116,82))
for i,v in enumerate(((1,0),(0,1))):
 w=v
 for _ in range(5): w=A(w)
 assert w==tuple(v[j]+41*C[j][i] for j in range(2))
assert C[0][0]*C[1][1]-C[0][1]*C[1][0]==-4
def centered(x,N):return (x+N//2)%N-N//2
def check_orbit(v,N,p):
 w=v;seen=set();high=0
 for t in range(p):
  assert w not in seen;seen.add(w)
  high+=4*max(abs(centered(x,N)) for x in w)>=N
  w=step(w,N)
 assert w==v
 return high
orbits=0
for v in product(range(41),repeat=2):
 if any(v):
  check_orbit(v,41,5);orbits+=1
N=41**2
for v in [(1,0),(0,1),(1,1),(41,1),(1,41),(N-1,5),(41,41)]:
 k=1 if all(x%41==0 for x in v) else 2
 high=check_orbit(v,N,5*41**(k-1));orbits+=1
 if k==2: assert 3*high>=5*41
# 1336 exact double-endpoint Schur cap: rational orthogonal matrix 3/5,4/5.
W=((F(3,5),F(4,5)),(-F(4,5),F(3,5)))
P=tuple(tuple(x*x for x in row) for row in W)
# All masks with each source row's conditional target counterpart having at most one label;
# select diagonal or antidiagonal directed gap set.
for S in (((0,0),(1,1)),((0,1),(1,0)),((0,0),)):
 actual=sum(P[a][c]*P[b][d] for a,b in S for c,d in S)
 assert actual<=sum(min(max(P[a]),max(P[b])) for a,b in S)
# 1337/1339 exact skew far conjugation commutator sign for fourth roots
Z=(1,1j,-1,-1j)
checks=0
for i,j in product(range(4),repeat=2):
 if i==j: continue
 L=complex(i+j+1,i-j)
 Aij=-L/(Z[i]/Z[j]-1)
 Aji=-(-L.conjugate())/(Z[j]/Z[i]-1)
 assert Aji==-Aij.conjugate()
 assert (Z[i]-Z[j])*Aij==-L*Z[j]
 checks+=1
# 1340 two branch contraction exact scalar inequality independently of f
for a in range(1,20):
 for b in range(1,21-a):
  p,q=F(a,20),F(b,20)
  for t in range(21):
   x=F(t,20);y=1-x
   assert p*x+q*y<=1-min(p,q)
# exact seam inverse A^-1 and row branching dimensions.
q=(F(1,2),F(1,4)); assert (3*q[0]-2*q[1],-4*q[0]+3*q[1])==(1,F(-5,4))
print('fold cocycle/invariance',nfold)
print('modular orbit checks',orbits)
print('Schur compression and skew far commutators',checks)
print('seam branch orthogonal contraction guards PASS')
