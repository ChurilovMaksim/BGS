from fractions import Fraction as F
from random import Random
R=Random(261827)
C={}
def req(n,x):
 if not x:raise RuntimeError(n)
 C[n]=C.get(n,0)+1
# Exact Gaussian-rational scalars without floating point.
def c(a,b=0):return F(a),F(b)
Z=c(0);O=c(1);I=c(0,1)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def inv(a):
 n=a[0]**2+a[1]**2
 if not n:raise ZeroDivisionError
 return a[0]/n,-a[1]/n
def div(a,b):return mul(a,inv(b))
def summ(xs):
 v=Z
 for x in xs:v=add(v,x)
 return v
def dot(a,b):return summ(mul(x,y) for x,y in zip(a,b))
def mm(A,B):return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)
def plus(A,B):return tuple(tuple(add(x,y) for x,y in zip(a,b)) for a,b in zip(A,B))
def scale(a,A):return tuple(tuple(mul(a,x) for x in row) for row in A)
def minus(A,B):return plus(A,scale(c(-1),B))
def adj(A):return tuple(tuple(conj(x) for x in col) for col in zip(*A))
def eye(n):return tuple(tuple(c(i==j) for j in range(n)) for i in range(n))
def zero(n,m):return tuple(tuple(Z for _ in range(m)) for _ in range(n))
def inverse(A):
 n=len(A);m=[list(a)+list(b) for a,b in zip(A,eye(n))]
 for j in range(n):
  i=next(i for i in range(j,n) if m[i][j]!=Z);m[j],m[i]=m[i],m[j]
  x=m[j][j];m[j]=[div(a,x) for a in m[j]]
  for i in range(n):
   if i!=j:
    x=m[i][j]
    m[i]=[sub(a,mul(x,b)) for a,b in zip(m[i],m[j])]
 return tuple(tuple(row[n:]) for row in m)
def det(A):
 n=len(A);m=[list(row) for row in A];z=O
 for j in range(n):
  ii=[i for i in range(j,n) if m[i][j]!=Z]
  if not ii:return Z
  i=ii[0]
  if i!=j:m[i],m[j]=m[j],m[i];z=neg(z)
  x=m[j][j];z=mul(z,x)
  for i in range(j+1,n):
   s=div(m[i][j],x);m[i]=[sub(a,mul(s,b)) for a,b in zip(m[i],m[j])]
 return z
def rank(A):
 m=[list(row) for row in A];k=0
 for j in range(len(A[0])):
  ii=[i for i in range(k,len(m)) if m[i][j]!=Z]
  if not ii:continue
  i=ii[0];m[k],m[i]=m[i],m[k];x=m[k][j]
  for i in range(k+1,len(m)):
   s=div(m[i][j],x);m[i]=[sub(a,mul(s,b)) for a,b in zip(m[i],m[k])]
  k+=1
 return k
def diag(a,b):
 d,e=len(a),len(b)
 return tuple(tuple(row)+tuple(Z for _ in range(e)) for row in a)+tuple(tuple(Z for _ in range(d))+tuple(row) for row in b)
def rot(d,i,j,t):
 cs=(1-t*t)/(1+t*t);sn=2*t/(1+t*t)
 M=[list(row) for row in eye(d)];M[i][i]=M[j][j]=c(cs);M[i][j]=c(-sn);M[j][i]=c(sn)
 return tuple(map(tuple,M))
def phase(t):return div(c(1,t),c(1,-t))
def unitary(d):
 M=eye(d)
 for _ in range(3):
  i,j=R.sample(range(d),2)
  M=mm(rot(d,i,j,F(R.randint(1,4),R.randint(1,4))),M)
 ph=tuple(phase(F(R.randint(-4,4),5)) for _ in range(d))
 return tuple(tuple(mul(ph[i],a) for a in row) for i,row in enumerate(M))
def blocks(Q,d):
 return (tuple(row[:d] for row in Q[:d]),tuple(row[d:] for row in Q[:d]),
         tuple(row[:d] for row in Q[d:]),tuple(row[d:] for row in Q[d:]))
def W(A,B,C,D,z):
 return plus(scale(z,D),scale(mul(z,z),mm(mm(C,inverse(minus(eye(len(A)),scale(z,A)))),B)))
# Mix both ports on left and right around diagonal cosine-sine rotation.
# This guarantees ||A||,||D_c||<1 while allowing general noncommutation.
zs=[O,c(-1),I,neg(I),phase(F(1,2)),phase(F(-2,3))]
for d in (2,3):
 for trial in range(9):
  n=2*d;Q=eye(n)
  for i in range(d):Q=mm(rot(n,i,d+i,F(i+1,i+3)),Q)
  Q=mm(mm(diag(unitary(d),unitary(d)),Q),diag(unitary(d),unitary(d)))
  req('exact noncommuting unitary',mm(adj(Q),Q)==eye(n))
  A,B,K,D=blocks(Q,d);AA,BB,KK,DD=blocks(adj(Q),d)
  req('blocks genuinely noncommuting',mm(A,B)!=mm(B,A))
  for z in zs:
   w=W(A,B,K,D,z);y=W(D,K,B,A,z)
   req('exact W boundary unitarity',mm(adj(w),w)==eye(d))
   req('exact Y boundary unitarity',mm(adj(y),y)==eye(d))
   req('exact adjoint reflected W',W(AA,BB,KK,DD,z)==adj(W(A,B,K,D,conj(z))))
   req('exact adjoint reflected Y',W(DD,KK,BB,AA,z)==adj(W(D,K,B,A,conj(z))))
   req('exact complementary determinant W',det(minus(eye(n),scale(z,Q)))==mul(det(minus(eye(d),scale(z,A))),det(minus(eye(d),w))))
   req('exact complementary determinant Y',det(minus(eye(n),scale(z,Q)))==mul(det(minus(eye(d),scale(z,D))),det(minus(eye(d),y))))
   req('exact central graph nullity W',n-rank(minus(eye(n),scale(z,Q)))==d-rank(minus(eye(d),w)))
   # Interior Schur analyticity test, determinant remains exact but W not unitary.
   z0=mul(c(F(1,2)),z);w0=W(A,B,K,D,z0)
   req('exact interior Schur determinant',det(minus(eye(n),scale(z0,Q)))==mul(det(minus(eye(d),scale(z0,A))),det(minus(eye(d),w0))))
# Strict ||A||=0 but ||D_c||=1, nilpotent D_c; attach genuine dark unit
# eigenvalues. Mix via unitary within each already-reduced port.
for L in range(3,10):
 d=1;n=L
 shift=tuple(tuple(c(i==(j+1)%L) for j in range(L)) for i in range(L))
 Q=shift
 A,B,K,D=blocks(Q,d)
 req('Dc norm one witness',mm(adj(D),D)!=zero(L-1,L-1) and det(D)==Z)
 dark=tuple(tuple(phase(F(1,2)) if i==j==0 else c(-1) if i==j==1 else Z for j in range(2)) for i in range(2))
 Qfull=diag(Q,dark);Af,Bf,Kf,Df=blocks(Qfull,d)
 for z in zs+[conj(phase(F(1,2)))]:
  w=W(A,B,K,D,z);wf=W(Af,Bf,Kf,Df,z)
  req('exact dark direct summand of W',wf==diag(w,scale(z,dark)))
  req('exact dark central cancellation',n+2-rank(minus(eye(n+2),scale(z,Qfull)))==L-1+2-rank(minus(eye(L-1+2),wf)))
  req('exact reduced Y boundary despite Dc norm one',mm(adj(W(D,K,B,A,z)),W(D,K,B,A,z))==eye(1))
print('PASS independent Gaussian-rational Schur checks',sum(C.values()),C)
