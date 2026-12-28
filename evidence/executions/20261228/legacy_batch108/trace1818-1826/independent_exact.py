from fractions import Fraction as F
from itertools import product
if not __debug__:raise RuntimeError('optimized prohibited')
L=((3,-4),(-2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j]for k in range(2))for j in range(2))for i in range(2))
def mv(A,v):return tuple(sum(a*b for a,b in zip(row,v))for row in A)
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def norm(v):return v[0]**2-2*v[1]**2
I=((1,0),(0,1));P=I;n=0
for p in range(1,40):
 P=mm(L,P);A=tuple(tuple(P[i][j]-I[i][j]for j in range(2))for i in range(2))
 for v in product(range(-8,9),repeat=2):
  assert norm(mv(A,v))==det(A)*norm(v)
  if v!=(0,0):assert abs(norm(v))>=1
  n+=1
# Integral adjugate rotation relation C adj(C)=-D I for diverse hyperbolic SL2 matrices.
m=0
for a,b,c,d in product(range(-4,5),repeat=4):
 if a*d-b*c!=1 or a+d<=2:continue
 t=a+d;D=t*t-4;C=((t-2*a,-2*b),(-2*c,t-2*d))
 adj=((C[1][1],-C[0][1]),(-C[1][0],C[0][0]))
 assert mm(C,C)==((D,0),(0,D))
 assert mm(C,adj)==((-D,0),(0,-D))
 m+=1
# Positive trace/bad spectral budget and exact rank cap.
k=0
for d in range(2,100):
 for q in range(1,d+1):
  cov=[F(1,q)]*q+[F(0)]*(d-q)
  assert sum(cov)==1
  for bad in (0,q//2):
   assert sum(cov[bad:])>=F(1,2)
   assert q-bad>=F(q,2)
   k+=1
# Exterior-power count strict constraint in scalar rational powers.
r=F(1,2);x=0
for q in range(1,30):
 for T in range(1,10):
  for j in range(2*q+1,3*q+2):
   e=r**(2*T)
   assert e**(j-q)<r**(T*j)
   x+=1
# Explicit supercritical corridor margins, using H<=2 and H>=1.
beta=F(1,2)+F(1,10**160)
assert beta-beta*F(1,2*10**159)<F(1,2)-F(15,10**161)
assert beta*(2-F(1,10**244))>1
assert F(1,2)+F(1,10**160)>1/(2-F(1,10**244))
print('PASS',n,'Pell assigned-spacing norm identities,',m,'adjugate cases,',k,'positive rank budgets,',x,'exterior-power bounds, 3 exact critical margins')
