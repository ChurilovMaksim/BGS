from fractions import Fraction as F
from random import Random
from itertools import product
from gauss import *
R=Random(261828)
def phases(spec,a):
 return [((T*a+th+j)/l+F(1,2))%1-F(1,2) for l,T,th in spec for j in range(l)]
def count_root(roots,rad,sign):
 return sum(0<sign*u<=rad for u in roots)
def tentdiff(V,Wspec,a,r):
 f=lambda x:max(F(0),r-abs(x))
 return sum(map(f,phases(V,a)))-sum(map(f,phases(Wspec,a)))
for trial in range(20):
 V=[];Wspec=[];d=0
 for i in range(4):
  l=R.randint(3,8);k=0 if i==0 else R.randint(1,l//2)
  th=F(R.randint(-8,8),R.choice((5,7,11)))%1
  V.append((l,l,th));Wspec.append((l-k,l,th));d+=k
 for rad in (F(1,13),F(2,9),F(3,8)):
  cuts={F(0),F(1)}
  # Exact tent integral over carrier, tent continuous piecewise linear.
  for spec in (V,Wspec):
   for l,T,th in spec:
    for u in (-rad,0,rad):
     for k in range(T):cuts.add(((l*u-th+k)/T)%1)
  arr=sorted(cuts)
  avg=sum((a1-a0)*(tentdiff(V,Wspec,a0,rad)+tentdiff(V,Wspec,a1,rad))/2 for a0,a1 in zip(arr,arr[1:]))
  req('exact Haar expected tent',avg==d*rad*rad)
  # Sample every event endpoint and at least one interior carrier.
  for a in arr[:-1]+[(x+y)/2 for x,y in zip(arr,arr[1:])]:
   v=phases(V,a);w=phases(Wspec,a)
   req('central atoms cancel',v.count(0)==w.count(0))
   total=F(0);transport=F(0)
   for s in (-1,1):
    vx=sorted(s*x for x in v if 0<s*x<=rad)
    wx=sorted(s*x for x in w if 0<s*x<=rad)
    req('nonnegative half count',len(vx)>=len(wx))
    wx=wx+[rad]*(len(vx)-len(wx))
    req('monotone transport dominates',all(x<=y for x,y in zip(vx,wx)))
    transport+=sum(y-x for x,y in zip(vx,wx))
    rcuts=sorted({F(0),rad}|set(vx)|set(wx))
    for lo,hi in zip(rcuts,rcuts[1:]):
     mid=(lo+hi)/2
     c1=count_root(v,mid,s)-count_root(w,mid,s)
     req('nonnegative cumulative',c1>=0);total+=(hi-lo)*c1
   tent=tentdiff(V,Wspec,a,rad)
   req('exact tent equals CDF and padded W1',tent==total==transport)
# Exact arbitrary basis of nullspace for complex Gaussian rational matrices.
def ns(A):
 m=[list(row) for row in A];n=len(m[0]);piv=[];r=0
 for j in range(n):
  ii=[i for i in range(r,len(m)) if m[i][j]!=Z]
  if not ii:continue
  i=ii[0];m[r],m[i]=m[i],m[r];z=m[r][j];m[r]=[div(a,z) for a in m[r]]
  for i in range(len(m)):
   if i!=r:
    z=m[i][j];m[i]=[sub(a,mul(z,b)) for a,b in zip(m[i],m[r])]
  piv.append(j);r+=1
 cols=[]
 for j in range(n):
  if j in piv:continue
  col=[Z]*n;col[j]=O
  for k,i in enumerate(piv):col[i]=neg(m[k][j])
  cols.append(tuple(col))
 return tuple(zip(*cols)) if cols else zero(n,0)
def proj(S):
 if not S or not S[0]:return zero(len(S),len(S))
 return mm(mm(S,inverse(mm(adj(S),S))),adj(S))
def vcat(A,B):return tuple(A)+tuple(B)
# Weighted cycles with multiple stationary directions, true dark block,
# mixed within ports by exact rational block rotations.
wrongGram=0; wrongSign=0
for d in (2,3,4):
 for trial in range(6):
  # d touched cycles, one P vertex per cycle; lengths can coincide
  le=[R.randint(2,4) for i in range(d)]
  nc=sum(le);nr=nc-d;cycles=[];cur=d
  for i,l in enumerate(le):
   cy=[i]+list(range(cur,cur+l-1));cur+=l-1;cycles.append(cy)
  Q=[list(row) for row in zero(nc,nc)]
  for i,cy in enumerate(cycles):
   sg=R.choice((O,O,c(-1),I))
   for j,x in enumerate(cy):Q[cy[(j+1)%len(cy)]][x]=sg if j==0 else O
  Q=tuple(map(tuple,Q))
  Pmix=unitary(d);Rmix=unitary(nr);S0=diag(Pmix,Rmix)
  Q=mm(mm(S0,Q),adj(S0));A,B,K,D=blocks(Q,d)
  dark=((O,Z),(Z,c(-1)));Qfull=diag(Q,dark)
  req('exact coupled unitary',mm(adj(Q),Q)==eye(nc))
  total=zero(d,d)
  # Roots of unity represented by Gaussian rationals are ±1, ±i. Thus
  # selected central projections, not all eigenangles unless spectrum is such.
  for z in (O,c(-1),I,neg(I)):
   Y=W(D,K,B,A,z); Rz=inverse(minus(eye(nr),scale(z,D)))
   X=scale(z,mm(Rz,K));G=plus(eye(d),mm(adj(X),X))
   Xprime=scale(I,mm(Rz,X))
   Yprime=plus(scale(I,Y),scale(z,mm(B,Xprime)))
   req('exact graph derivative angular sign',scale(neg(I),mm(adj(Y),Yprime))==G)
   wrongSign+=int(scale(I,mm(adj(Y),Yprime))!=G)
   for w in (O,I,phase(F(1,2)),c(F(1,2))):
    Yw=W(D,K,B,A,w);Xw=scale(w,mm(inverse(minus(eye(nr),scale(w,D))),K))
    req('exact two-point Schur kernel identity',minus(eye(d),mm(adj(Y),Yw))==
        scale(sub(O,mul(conj(z),w)),plus(eye(d),mm(adj(X),Xw))))
   S=ns(minus(eye(d),Y))
   J=ns(minus(eye(nc+2),scale(z,Qfull)))
   Efull=proj(J);Ptop=tuple(row[:d] for row in Efull[:d])
   if S[0]:
    GG=mm(mm(adj(S),G),S);GS=mm(adj(S),S)
    weights=mm(mm(S,inverse(GG)),adj(S))
    speed=mm(inverse(GS),GG);recip=mm(inverse(GG),GS)
    req('exact visible reciprocal matrices',mm(speed,recip)==eye(len(GG)))
    for x in (F(1,3),F(-2,3),F(2)):
     req('exact reciprocal determinant relation',
         det(plus(eye(d),scale(c(x),Ptop)))==det(plus(eye(len(GG)),scale(c(x),recip))))
    req('graph formula independent of basis',Ptop==weights)
    wrongGram+=int(Ptop!=proj(S))
    total=plus(total,weights)
   else:req('zero visible S dark atom',Ptop==zero(d,d))
  # Complete projected mass over subset of distinct stationary phases ≤I;
  # validate via all sampled positive quadratic forms, not eigenvalues.
  for _ in range(12):
   x=tuple(c(R.randint(-3,3),R.randint(-3,3)) for _ in range(d))
   v=dot(tuple(map(conj,x)),tuple(dot(row,x) for row in minus(eye(d),total)))
   req('projected atom total subset bounded',v[1]==0 and v[0]>=0)
req('negative wrong angular sign',wrongSign>0)
req('negative missing Gram inverse',wrongGram>0)
print('negative derivative sign / missing inverse',wrongSign,wrongGram)
print('PASS independent exact transport and graph controls',sum(C.values()),C)
