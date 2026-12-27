if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
import sympy as s

# mixed M6 port sum, subtract repeated-port universal scalar; rational orthogonal matrices
def mm(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def pw(A,k):
 n=len(A); out=[[F(i==j) for j in range(n)] for i in range(n)]
 for _ in range(k): out=mm(out,A)
 return out
def tr(A): return sum(A[i][i] for i in range(len(A)))
count=0
for N in (2,3,4):
 J=[[F(1,N)]*N for _ in range(N)]
 for vec in ([i+1 for i in range(N)],[2*i+3 for i in range(N)]):
  v2=sum(x*x for x in vec)
  U=[[F(i==j)-F(2*vec[i]*vec[j],v2) for j in range(N)] for i in range(N)]
  P=[[x*x for x in row] for row in U]
  I=pw(P,0)
  for Q in (I,J,P,pw(P,2),[[F((i-j)%N==1) for j in range(N)] for i in range(N)]):
   K=mm(P,Q); T=[[K[i][j]-J[i][j] for j in range(N)] for i in range(N)]
   W={(a,c,b):sum(Q[x][b]*U[a][x]*U[c][x] for x in range(N)) for a,c,b in product(range(N),repeat=3)}
   for l,r in product(range(2,5),repeat=2):
    Kl,Kr,Tl,Tr=pw(K,l-1),pw(K,r-1),pw(T,l-1),pw(T,r-1)
    raw=sum(Kl[b][a]*Kr[d][c]*W[a,c,b]*W[c,a,d] for a,c,b,d in product(range(N),repeat=4))
    err=sum(Tl[b][a]*Tr[d][c]*W[a,c,b]*W[c,a,d] for a,c,b,d in product(range(N),repeat=4))
    assert raw==F(1,N)+tr(pw(T,l))/N+tr(pw(T,r))/N+err
    count+=1
print('mixed port interface exact',count)

# Independent additive energy, centered fourth moment and source q_N rational normalization.
count=0
for N in range(3,300,2):
 k=(N-1)//2
 C=Counter((i+j)%N for i,j in product(range(k),repeat=2))
 E=sum(v*v for v in C.values())
 assert E==F(2*k**3+k,3)
 t2=F(N*N-1,4*N)
 t4=F(E,N*N)-F(k**4,N**3)
 assert t4==F((N*N-1)*(N*N+3),48*N**3)
 q=(t4-t2*t2/F(N*N-1))/(t2*t2*(1-F(1,N*N-1)))
 assert q==F(N*N-3*N+3,3*N*(N*N-2))
 if N>=19: assert q>=F(1,6*N)
 count+=1
print('quadratic source exact',count)

# Count balanced offdiagonal marker lists, Hamming growth bound.
count=0
from math import factorial
for N in (2,3,4):
 edges=[(a,b) for a,b in product(range(N),repeat=2) if a!=b]
 for d in range(5):
  balanced=sum(Counter(a for a,b in w)==Counter(b for a,b in w) for w in product(edges,repeat=d))
  assert balanced<=factorial(d)*N**d
  if d==2: assert balanced==N*(N-1)
  count+=1
print('balanced marker counts exact',count)

# Explicit torus exponent matching for Fourier/symplectic autocorrelation moments, including order-two mode.
count=0
for n in range(2,10):
 for k in range(1,n):
  second=sum(Counter([j,(l-k)%n])==Counter([(j-k)%n,l]) for j,l in product(range(n),repeat=2))
  assert second==n
  raw2=sum(Counter([j,l])==Counter([(j-k)%n,(l-k)%n]) for j,l in product(range(n),repeat=2))
  if n%2: assert raw2==0
  if 2*k%n: assert raw2==0
  else: assert raw2==n
  count+=1
print('torus quadratic coefficient counts exact',count)
print('PASS')
