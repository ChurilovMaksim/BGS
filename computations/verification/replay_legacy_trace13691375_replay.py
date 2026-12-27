if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb,prod
from itertools import product, permutations,combinations
# 1369 exact root-of-unity filter integer cyclic polynomial arithmetic.
count=0
for M in range(2,12):
 for j in range(25):
  coeff=[0]*M
  for b in range(M):
   for l in range(j+1): coeff[(b*l)%M]+=comb(j,l)*(-1)**(j-l)
  # evaluate formal group ring; for prime/composite M nontrivial L_j all sums of roots need
  # evaluate at primitive generator by summing all powers; cyclotomic reduction via sympy.
  import sympy as sp
  x=sp.Symbol('x')
  R=sp.rem(sum(c*x**i for i,c in enumerate(coeff)),sp.cyclotomic_poly(M,x),x)
  expected=M*sum(comb(j,l)*(-1)**(j-l) for l in range(0,j+1,M))
  assert R==expected
  count+=1
for n in range(3,11):
 e=40*41**(n-1)
 for k in range(1,n-1):
  Q=41**k;R=Q//41+16
  assert -7+(1-F(R,Q))*(n-k)*e>e
# cyclic group module first moment p=3,N=9 (elementary test analog)
def rank_mod(A,p):
 A=[list(row) for row in A];n=len(A);m=len(A[0]);q=0
 for j in range(m):
  pivot=next((i for i in range(q,n) if A[i][j]%p),None)
  if pivot is None:continue
  A[q],A[pivot]=A[pivot],A[q];b=pow(A[q][j]%p,-1,p);A[q]=[x*b%p for x in A[q]]
  for i in range(n):
   if i!=q:
    c=A[i][j];A[i]=[(x-c*y)%p for x,y in zip(A[i],A[q])]
  q+=1
  if q==n:break
 return q
cycles=0
for B in combinations(range(9),3):
 A=[[int((i-j)%9 in B) for i in range(9)] for j in range(9)]
 if sum(B)%3: assert rank_mod(A,3)==8
 cycles+=1
# 1370 exact finite closed path bridge factorization with nontrivial rational stochastic P.
P=((F(3,4),F(1,4)),(F(1,4),F(3,4)))
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def power(A,n):
 B=[[F(i==j) for j in range(len(A))] for i in range(len(A))]
 for _ in range(n):B=mm(B,A)
 return B
bridges=0
for m in range(3,8):
 for clocks in combinations(range(m),2):
  h=clocks[1]-clocks[0]
  for i,j in product(range(2),repeat=2):
   total=sum(prod(P[w[t]][w[(t+1)%m]] for t in range(m)) for w in product(range(2),repeat=m) if w[clocks[0]]==i and w[clocks[1]]==j)
   assert total==power(P,h)[i][j]*power(P,m-h)[j][i]
   bridges+=1
# 1371 tensor mismatch norm via exact PSD test of p^(d-1)I - B*B.
M=((F(3,5),F(4,5)),(-F(4,5),F(3,5)));p=F(16,25)
def psd(A):
 A=[list(row) for row in A]
 for i in range(len(A)):
  a=A[i][i]
  if a<0:return False
  if a==0:
   if any(A[i][j] for j in range(i+1,len(A))):return False
   continue
  for j in range(i+1,len(A)):
   for k in range(i+1,len(A)):A[j][k]-=A[j][i]*A[i][k]/a
 return True
for d in range(2,5):
 T=list(product(range(2),repeat=d))
 B=[[prod(M[k[j]][i[j]]*M[k[(j+1)%d]][i[j]] for j in range(d)) for i in T] for k in T]
 G=mm(list(zip(*B)),B)
 assert psd([[p**(d-1)*F(i==j)-G[i][j] for j in range(len(T))] for i in range(len(T))])
# 1372 cyclic gap list feasibility for all g in [k,2k-1]; gap translate separation logic exact small lists
lists=0
for k in range(8,100):
 s=k//8
 for g in range(k,2*k):
  assert k-2*s<=g-s<=3*(k-2*s)
for k in range(3,7):
 for d in product(range(3),repeat=k):
  H=3*k+1;m=k*H+sum(d)
  q=[a*H+sum(d[:a]) for a in range(k)]
  Q=set(q)
  for j in range(1,k):
   diffs=[sum(d[(a+i)%k] for i in range(j)) for a in range(k)]
   changes=sum(d[(a+j)%k]!=d[a] for a in range(k))
   for v in set(diffs):
    hits=len(Q.intersection({(x+j*H+v)%m for x in Q}))
    assert hits==diffs.count(v)
    assert 2*(k-hits)>=changes
   lists+=1
# 1373 finite variance identity for arbitrary real nonnormal contraction B.
B=[[F(1,4),F(1,3)],[F(0),F(-1,4)]]
v=[F(1,2),F(2,3)]
h2=v[1]/(1-B[1][1]);h1=(v[0]+B[0][1]*h2)/(1-B[0][0]);h=[h1,h2]
Bh=[sum(B[i][j]*h[j] for j in range(2)) for i in range(2)]
assert sum(x*x for x in v)+2*sum(v[i]*Bh[i] for i in range(2))==sum(x*x for x in h)-sum(x*x for x in Bh)
# 1375 Hamming Gram positive by exact PSD for all binary words length<=4.
for m in range(1,5):
 T=list(product(range(2),repeat=m))
 for w in [F(0),F(1,3),F(3,4),F(1)]:
  assert psd([[w**sum(x!=y for x,y in zip(i,j)) for j in T] for i in T])
print('1369 root-of-unity filters',count,'cyclic group module indicators',cycles)
print('1370 exact closed bridges',bridges)
print('1371 rational cycle mismatch PSD d=2..4; 1372 cyclic separation checks',lists)
print('1373 covariance identity; 1375 Hamming Gram PSD PASS')
