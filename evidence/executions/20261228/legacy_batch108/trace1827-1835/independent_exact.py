from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError('no optimized')
# Exact dual port count incl carrier boundary and interior cell endpoints.
n=0
for q in range(5,100,2):
 T=q+1
 for a in [F(j,q*T) for j in range(q)] + [F(2*j+1,2*q*T) for j in range(q)]:
  V=sum(0<(a+F(j,T))%1<=F(1,q) for j in range(T))
  W=sum(0<(a*T/(q-1)+F(j,q-1))%1<=F(1,q) for j in range(q-1))
  assert V-W==int(a==0 or (0<a<=F(1,q*T)) or a>F(q-1,q*T))
  n+=1
# Jordan walk word exact trace through arbitrary backtracking via path range.
w=0
for m in range(1,10):
 for word in product((-1,1),repeat=m):
  walk=[0]
  for a in word:walk.append(walk[-1]+a)
  for ell in range(1,16):
   got=sum(walk[-1]==0 and all(0<=j+b<ell for b in walk) for j in range(ell))
   assert got==(max(0,ell-max(walk)+min(walk)) if walk[-1]==0 else 0)
   w+=1
# Recentered torus mesh exact factorization of R^m-I, Pell recurrence.
R=((3,4),(2,3));Ri=((3,-4),(-2,3));I=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))for j in range(2))for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2))for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
P=I
for m in range(1,200):
 P=mm(P,R);A=sub(P,I);S=sub(R,Ri if m%2==0 else I)
 X=A
 for k in range(m//2):X=mm(X,Ri)
 q=X[0][1]//S[0][1]
 assert q>0 and X==tuple(tuple(q*a for a in row)for row in S)
 assert abs(det(A))==q*q*(32 if m%2==0 else 4)
# integer time taper exact square sums.
for ell in range(1,500):
 b=[max(0,ell-abs(t-2*ell))for t in range(4*ell+1)]
 assert 3*sum(t*t for t in b)==2*ell**3+ell
 assert sum((a-c)**2 for a,c in zip(b,b[1:]))==2*ell
# finite literal marker bound and strict subcubic exponent
assert F(60,41)*41**42*F(117,100)*F(1,10**80)<F(2,10**12)
assert (F(1,2)+F(1,10**160))*(2-F(1,10**244))>1+F(1,10**161)
print('PASS',n,'exact dual-port phase checks,',w,'Jordan word checks, 199 mesh levels, 499 taper sums, literal finite marker and strict exponent')
