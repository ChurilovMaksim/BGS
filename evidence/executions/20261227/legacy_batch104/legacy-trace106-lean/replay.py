if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import random
# ordinary Gaussian rational pairs; exact Hermitian matrix operations
zero=(Q(0),Q(0));one=(Q(1),Q(0));I=(Q(0),Q(1))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def cj(a):return a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sm(s,a):return s*a[0],s*a[1]
def norm2(a):return a[0]**2+a[1]**2
def cs(xs):
 t=zero
 for x in xs:t=add(t,x)
 return t
def matmul(A,B):return [[cs(mul(x,y) for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def adj(A):return [[cj(x) for x in a] for a in zip(*A)]
def tr(A):return cs(A[j][j] for j in range(len(A)))
def eye(d):return [[one if i==j else zero for j in range(d)] for i in range(d)]
def regram(A):return tr(matmul(adj(A),A))[0]
rng=random.Random(106)
def randc():return Q(rng.randrange(-9,10),rng.randrange(1,11)),Q(rng.randrange(-9,10),rng.randrange(1,11))
def main():
 guards=0
 for d in range(1,9):
  for _ in range(30):
   A=[[randc() for j in range(d)] for i in range(d)]
   F=eye(d)
   # exact rational nontrivial unitary rotations and phase factors
   for j in range(d-1):
    U=eye(d)
    U[j][j]=U[j+1][j+1]=(Q(3,5),Q(0))
    U[j][j+1]=(Q(0),Q(4,5));U[j+1][j]=(Q(0),Q(4,5))
    F=matmul(F,U)
   for i in range(d):
    z=[one,I,sm(-1,one),sm(-1,I)][rng.randrange(4)]
    F[i]=[mul(z,x) for x in F[i]]
   assert matmul(F,adj(F))==eye(d)
   r=regram(A);assert r>=0 and norm2(tr(matmul(matmul(adj(A),A),F)))<=r*r;guards+=1
   AF=matmul(A,F)
   for i in range(d):
    assert sum(map(norm2,AF[i]))==sum(map(norm2,A[i]));guards+=1
   a=[[zero]*d for _ in range(d)];b=[[zero]*d for _ in range(d)];g=[[zero]*d for _ in range(d)]
   for i in range(d):
    for j in range(i,d):
     a[i][j]=a[j][i]=randc();g[i][j]=g[j][i]=randc()
     if i!=j:b[i][j]=randc();b[j][i]=sm(-1,b[i][j])
   assert cs(add(mul(a[i][j],g[i][j]),mul(b[i][j],g[i][j])) for i in range(d) for j in range(d))==cs(mul(a[i][j],g[i][j]) for i in range(d) for j in range(d));guards+=1
 for x in (Q(1),Q(101,100),Q(11,10),Q(3,2),Q(2),Q(9),Q(100)):
  assert 1/x+1/x**9*(x*x)**4+(1/x**9)**2*(x*x)**8 <=3/x;guards+=1
 # finite weighted alias splitting and second-moment on actual integer labels
 for _ in range(300):
  N=rng.randrange(2,45);L=[(rng.randrange(-100,101),rng.randrange(-100,101)) for j in range(rng.randrange(0,15))]
  w=[Q(rng.randrange(0,10),rng.randrange(1,11)) for z in L];r=[sum(abs(x) for x in z) for z in L]
  tail=lambda i:2*r[i]>=N
  rel=lambda i,j:L[i]!=L[j] and all((L[i][k]-L[j][k])%N==0 for k in (0,1))
  assert all(not rel(i,j) or tail(i) or tail(j) for i in range(len(L)) for j in range(len(L)))
  T=sum(w[i] for i in range(len(L)) if tail(i))
  assert sum(w[i]*w[j] for i in range(len(L)) for j in range(len(L)) if rel(i,j))<=2*sum(w)*T
  assert T<=Q(4,N*N)*sum(x*x*y for x,y in zip(r,w));guards+=2
 print(guards,'exact rational matrix/row/swap/balance/alias guards PASS')
if __name__=='__main__':main()
