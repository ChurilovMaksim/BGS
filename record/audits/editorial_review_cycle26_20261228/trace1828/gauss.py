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
