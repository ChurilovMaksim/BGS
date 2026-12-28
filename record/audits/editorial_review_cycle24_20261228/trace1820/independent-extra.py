from fractions import Fraction as F
from random import Random
from itertools import product
R=Random(241820)
C={}
def req(n,x):
 if not x:raise RuntimeError(n)
 C[n]=C.get(n,0)+1
def dot(x,y):return sum((a*b for a,b in zip(x,y)),F(0))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def eye(d):return tuple(tuple(F(i==j) for j in range(d)) for i in range(d))
def T(A):return tuple(zip(*A))
def M(A,B):return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)
def v(A,x):return tuple(dot(row,x) for row in A)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def n2(x):return dot(x,x)
def outer(x):return tuple(tuple(a*b for b in x) for a in x)
def scale(a,A):return tuple(tuple(a*x for x in row) for row in A)
def plus(A,B):return tuple(add(a,b) for a,b in zip(A,B))
def proj(d,inds):return tuple(tuple(F(i==j and i in inds) for j in range(d)) for i in range(d))
def rot(d,i,j,t):
 a=(1-t*t)/(1+t*t);b=2*t/(1+t*t)
 m=[list(r) for r in eye(d)];m[i][i]=m[j][j]=a;m[i][j]=-b;m[j][i]=b
 return tuple(map(tuple,m))
# Non-diagonal actual orthogonal masks and fixed Haar complement via conjugation.
for d in (4,5,6):
 for trial in range(12):
  B=eye(d);Q=eye(d)
  for _ in range(3):
   i,j=R.sample(range(d),2); B=M(rot(d,i,j,F(R.randint(1,4),R.randint(1,4))),B)
   i,j=R.sample(range(2,d),2);Q=M(rot(d,i,j,F(R.randint(1,4),R.randint(1,4))),Q)
  Q=M(M(B,Q),T(B))
  P=M(M(B,proj(d,range(d-1))),T(B))
  Pi=M(M(B,proj(d,range(2))),T(B))
  E=tuple(sub(a,b) for a,b in zip(P,Pi))
  req('orthogonal E',M(E,E)==E and T(E)==E)
  req('fixed Haar',M(Q,Pi)==Pi and M(P,Pi)==Pi)
  A=M(M(P,Q),P)
  for _ in range(3):
   z=tuple(F(R.randrange(-4,5),7) for i in range(d))
   x=v(E,z);f=m=x;loss=F(0);free=F(0)
   for k in range(1,7):
    f=v(Q,f);qm=v(Q,m);m=v(P,qm)
    req('monitored E invariant',v(E,m)==m)
    loss+=n2(sub(qm,m));free+=n2(sub(f,v(P,f)))
    req('exact loss',loss==n2(x)-n2(m))
    req('true free comparison',n2(sub(f,m))<=min(k*loss,k*free))
    req('Haar exterior vanishes',v(P,v(Q,v(Pi,z)))==v(Pi,z))
    # explicit x=Y−PiY−(I−P)Y for arbitrary Y
    req('true initial projection identity',v(E,z)==sub(sub(z,v(Pi,z)),sub(z,v(P,z))))
# Nonorthogonal positive covariance conditioned on partial cells of two orthogonal rotated bases.
# Exact unconditioned identity/d; selected positive sum dominates neither norm nor
# grid marginal individually. Establish trace, cap as residual positive sum directly.
for d in range(3,9):
 for trial in range(6):
  B=eye(d)
  for _ in range(4):
   i,j=R.sample(range(d),2);B=M(rot(d,i,j,F(R.randint(1,9),R.randint(1,9))),B)
  vecs=list(eye(d))+list(T(B));w=F(1,2*d)
  full=scale(F(0),eye(d));keep=full;rest=full;p=F(0)
  for u in vecs:
   a=F(R.randrange(13),12);p+=w*a;P=outer(u)
   full=plus(full,scale(w,P));keep=plus(keep,scale(w*a,P));rest=plus(rest,scale(w*(1-a),P))
  req('exact full covariance',full==scale(F(1,d),eye(d)))
  req('exact positive decomposition',plus(keep,rest)==full)
  if p:
   Omega=scale(1/p,keep);req('conditional covariance trace',tr(Omega)==1)
   for _ in range(12):
    y=tuple(F(R.randint(-7,7),7) for _ in range(d))
    norm=n2(y);q=dot(y,v(Omega,y));r=dot(y,v(rest,y))
    req('conditional cap with partial cells',p*q+r==norm/d and 0<=q<=norm/(d*p) and r>=0)
# α near half-Ehrenfest rational bounds: ensure rounded margin and βκ/H.
b=1/(1+F(1,10**70));Dmin=2-F(1,10**244)
beta=F(1,2)+F(1,10**160);kap_gap=F(1,10**159)
for i in range(1,101):
 H=1+F(i,101)
 req('signed strict prefix spare',beta*(H-kap_gap)/H < F(1,2)-F(15,10**161))
 req('short prefixes margin',3*F(1,100)*beta/H<F(1,4))
req('rounding',beta/b-1<0)
req('matching range inside lower corridor',beta*Dmin>1)
# Orthogonal singular-loss spectral projection budget tested with
# noncommuting PSD covariance built as mixture of rotated orthonormal bases.
for d in range(3,8):
 for trial in range(20):
  B=eye(d)
  for _ in range(3):
   i,j=R.sample(range(d),2);B=M(rot(d,i,j,F(R.randint(1,5),R.randint(1,5))),B)
  weights=[F(R.randrange(10),10) for _ in range(d)]
  Cov=scale(F(0),eye(d))
  for u,w0 in zip(T(B),weights):Cov=plus(Cov,scale(w0,outer(u)))
  cap=max(weights);loss=[F(R.randrange(21),20) for _ in range(d)];eta=F(R.randrange(1,20),20)
  good=[i for i,val in enumerate(loss) if val<=eta]
  diagonal=[Cov[i][i] for i in range(d)]
  gm=sum(diagonal[i] for i in good);lm=dot(diagonal,loss)
  req('positive spectral Markov',tr(Cov)-gm<=lm/eta)
  req('rank cap',gm<=cap*len(good))
  req('positive retained dimension budget',tr(Cov)-lm/eta<=cap*len(good))
print('PASS independent additional exact controls',sum(C.values()),C)
