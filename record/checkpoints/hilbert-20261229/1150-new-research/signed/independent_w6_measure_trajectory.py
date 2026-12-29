"""Noncommuting periodic edge transfers, proper-lap gaps and actual toral conditional subblocks."""
if not __debug__: raise RuntimeError("optimized Python prohibited")
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json
C=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    C[s]+=1
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1))
M=(((10,1),(3,8)),((1,10),(10,1)),((7,4),(1,10)))
def pr(A):
 R=I
 for B in A:R=mm(R,B)
 return R
def tr(A):return A[0][0]+A[1][1]
def prod0(seq):
 x=1
 for y in seq:x*=y
 return x
for n in range(2,19):
 for k in (n//4,n//2,n-1):
  for cut in (k,n-k,n):
   if cut<k:continue
   A=[M[0]]*k+[M[1]]*(cut-k)+[M[2]]*(n-cut)
   Z=tr(pr(A))
   ck(2*11**(n-1)<=Z<=2*11**n,'noncommuting-mixed-trace-inside-unrestricted-pressure-window')
   for d in range(1,n):
    if n%d:continue
    D=prod0(max(max(row) for row in m) for m in A[d:])
    E=sum(prod0(A[i][q[i%d]][q[(i+1)%d]] for i in range(n)) for q in product(range(2),repeat=d))
    T=tr(pr(A[:d]))
    ck(E<=T*D and Q(T*D,11**n)<=2*Q(10,11)**(n-d),'retained-lap-pressure-times-tail-max-no-repetition-constant')
    if n<=7:
     allz=sum(prod0(A[i][q[i]][q[(i+1)%n]] for i in range(n)) for q in product(range(2),repeat=n))
     ck(allz==Z,'true-all-root-weight-compatible-cut')
# Genuine linear toral-map finite orbits: telescoping subblock coboundaries uniformly in starting point.
for N in (5,7,11,13,17,19):
 F=lambda x:((3*x[0]-4*x[1])%N,(-2*x[0]+3*x[1])%N)
 seen=set()
 g=lambda x:(x[0]*x[1]+2*x[0]+x[1])%N
 for x in product(range(N),repeat=2):
  if x in seen:continue
  y=x;orb=[]
  while y not in seen:orb.append(y);seen.add(y);y=F(y)
  ck(y==x,'native-toral-orbit-closed')
  m=len(orb)
  for start in range(min(m,4)):
   for n in (1,max(1,m//2),m):
    ng=sum(g(F(orb[(start+i)%m]))-g(orb[(start+i)%m]) for i in range(n))
    ck(ng==g(orb[(start+n)%m])-g(orb[start]) and abs(ng)<=N-1,'all-macroblock-occupations-invariance-bound')
# Entropy is affine on genuine invariant ergodic components; unlike compressed single-site Shannon rates.
for i in range(1,10):
 for j in range(1,10):
  for k in range(1,7):
   v,w,b=Q(i,11),Q(j,11),Q(k,7);cost=lambda p:p*Q(3,5)+(1-p)*Q(2,7)
   ck(b*cost(v)+(1-b)*cost(w)==cost(b*v+(1-b)*w),'same-endpoint-invariant-decomposition-cost')
# Without positivity/gap, the periodic identity channel has exclusively fixed orbits.
for n in range(2,15):ck(tr(pr([I]*n))==2,'without-strict-max-gap-imprimitive-can-fill-partition')
print(json.dumps(dict(sorted(C.items())),indent=2))
