if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in tr(B)] for row in A]
def sub(A,B):return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]
def scale(c,A):return [[c*x for x in row] for row in A]
def inv(A):
 n=len(A);B=[list(r)+e for r,e in zip(A,eye(n))]
 for j in range(n):
  k=next(i for i in range(j,n) if B[i][j])
  B[j],B[k]=B[k],B[j];v=B[j][j];B[j]=[x/v for x in B[j]]
  for k in range(n):
   if k!=j:
    v=B[k][j];B[k]=[a-v*b for a,b in zip(B[k],B[j])]
 return [r[n:] for r in B]
# TRACE761 exact resolvent formulas and difference across generic contractions.
U=[[F(3,5),F(-4,5)],[F(4,5),F(3,5)]]
count=0
for V in [scale(F(k,7),[[F(5,13),F(-12,13)],[F(12,13),F(5,13)]]) for k in range(1,8)]:
 for z in [F(i,9) for i in range(0,9)]:
  for j in range(2):
   Q=eye(2);Q[j][j]=0
   def f(A):
    G=inv(sub(eye(2),scale(z,mm(Q,A))))
    return z*mm(A,G)[j][j]
   GU=inv(sub(eye(2),scale(z,U)))
   assert f(U)==1-1/GU[j][j]
   assert f(V)-f(U)==z*mm(mm(inv(sub(eye(2),scale(z,mm(V,Q)))),sub(V,U)),inv(sub(eye(2),scale(z,mm(Q,U)))))[j][j]
   count+=1
print('exact monitored resolvents',count)
# TRACE762 complete selector moments and doubled transfer on rational contraction.
H=[[F(1,4),F(1,3),F(0)],[F(-1,5),F(1,2),F(1,9)],[F(1,7),F(0),F(1,4)]]
checks=0
for labels in ([0],[1],[2],[0,1],[0,2],[1,2]):
 E=[[F(i==j and i in labels) for j in range(3)] for i in range(3)]
 A=eye(3);X=E
 for s in range(12):
  q=sum(A[i][j]**2 for i in labels for j in labels)/len(labels)
  assert sum(X[i][i] for i in labels)/len(labels)==q
  A=mm(H,A);X=mm(mm(H,X),tr(H));checks+=1
print('exact killed squared-moment identity',checks)
# TRACE763 force equality exact, degree-one moduli and norm squared.
T=[[3,2],[4,3]]; R=[[1,0],[0,-1]]
C=sub(T,mm(mm(R,T),R))
assert C==[[0,4],[8,0]]
checks=0
for N in range(3,81,2):
 for x,y in product(range(-9,10),repeat=2):
  b=(y*pow(8,-1,N)%N,x*pow(4,-1,N)%N)
  assert (4*b[1]%N,8*b[0]%N)==(x%N,y%N);checks+=1
# single degree linear term squared / pi² = 2*(96^2)*(1/40²+1/400²).
assert 2*96**2*(F(1,40**2)+F(1,400**2))==F(36*202,25**2)
print('exact reflected force and coefficient',checks)
# TRACE764 drifting phase parity at odd modular rebase.
checks=0
for N in (3,5,7,9,11):
 for a0,a1,c0,c1,w0,w1 in product(range(-2,3),repeat=6):
  q=a0+c0;p=a1+c1
  ap=((q+N//2)%N-N//2,(p+N//2)%N-N//2)
  t=((q-ap[0])//N,(p-ap[1])//N)
  def eps(a,w):return (-1)**((a[0]*w[1]+a[1]*w[0]+N*w[0]*w[1])%2)
  # sine rebase sign exponent Omega(c,w) mod2.
  om=c0*w1-c1*w0
  assert (-1)**(om%2)*eps(ap,(w0+t[0],w1+t[1]))==eps((a0,a1),(w0,w1))*eps(ap,t)
  checks+=1
print('exact drifting alias signs',checks)
# TRACE765 finite jets counts, noncoboundary coefficient; TRACE766 bare Hessian.
assert len([(a,k) for a in range(2) for k in range(1,4,2)])==4
assert len([(a,k) for a in range(3) for k in range(0,7,2) if (a,k)!=(0,0)])==11
assert 1+2*(4+11)==31
assert 4322-F(12,1000)*((49-F(1,2))**2-(1-F(1,2))**2)==F(536722,125)
L=[[3,-4],[-2,3]]
P=eye(2);Jminus=[[0,-1],[1,0]]
for m in range(1,31):
 P=mm(L,P);a=P[0][0];B=-P[1][0]
 hess=mm(sub(inv(sub(eye(2),P)),scale(F(1,2),eye(2))),Jminus)
 assert hess==[[B/(a-1),F(0)],[F(0),-B/(2*(a-1))]]
 assert mm(mm(R,hess),R)==hess
print('exact feedback dimension, fixed-point contrast, crossed Hessians',30)
