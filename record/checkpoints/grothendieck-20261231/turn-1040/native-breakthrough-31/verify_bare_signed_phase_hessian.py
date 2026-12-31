import numpy as np
import scipy.sparse as sp
from itertools import product
import math
assert __debug__
rng=np.random.default_rng(312026)
B=np.array([[3,2],[4,3]],dtype=int)
def order(n):
 c=np.eye(2,dtype=int)
 for h in range(1,10*n*n):
  c=B@c%n
  if np.array_equal(c,np.eye(2,dtype=int)%n):return h
 raise Exception('order')
def adj(n,co):
 lab=np.array(list(product(range(n),repeat=2)));d=n*n;inv2=pow(2,-1,n)
 rows=[];cols=[];vals=[]
 for c,z in co.items():
  if c==(0,0):continue
  cc=np.array(c);det=cc[0]*lab[:,1]-cc[1]*lab[:,0]
  ph=np.exp(2j*np.pi*(inv2*det%n)/n)
  ch=ph-ph.conj()
  jj=(lab+cc)%n
  rows.extend(jj[:,0]*n+jj[:,1]); cols.extend(np.arange(d)); vals.extend(1j*n*z*ch)
 return sp.csr_matrix((vals,(rows,cols)),shape=(d,d))
def seamtrace(a,sw):return a[sw,np.arange(len(sw))].sum()
def one(n,fixture):
 lab=np.array(list(product(range(n),repeat=2)));d=n*n;h=order(n);db=(lab@B.T%n);perm=db[:,0]*n+db[:,1]
 D=sp.csr_matrix((np.ones(d),(perm,np.arange(d))),shape=(d,d));D2=sp.kron(D,D,format='csr')
 sw=np.arange(d*d).reshape(d,d).T.ravel()
 co={}
 for c in [(1,0),(0,1),(1,1),(2,0),(n//3,0)]:
  c=tuple(int(i%n) for i in c);nc=tuple(int(-i%n) for i in c)
  if c==(0,0):continue
  z=rng.normal()+1j*rng.normal();co[c]=z;co[nc]=z.conjugate()
 K=adj(n,co);assert np.max(np.abs((K+K.getH()).data),initial=0)<1e-10
 L=sp.kron(K,sp.eye(d),format='csr')+sp.kron(sp.eye(d),K,format='csr')
 if fixture==0:G=set(map(tuple,lab))
 elif fixture==1:G={(0,0)}
 else:
  G={(0,0)}
  for c in lab:
   if rng.random()<fixture/6:G.add(tuple(c));G.add(tuple(-c%n))
 mask=np.array([tuple((b-a)%n) in G for a in lab for b in lab],dtype=bool)
 P=sp.diags(mask.astype(float),format='csr');C0=P@D2@P;C1=P@L@D2@P;C2=P@L@L@D2@P
 # Exact derivative recursion for the SAME finite seam, sparse native Weyl matrices.
 X=P.copy();Y=sp.csr_matrix(X.shape,dtype=complex);Z=Y.copy()
 for _ in range(h):X,Y,Z=C0@X,C1@X+C0@Y,C2@X+2*C1@Y+C0@Z
 t0=seamtrace(X,sw);t1=seamtrace(Y,sw);t2=seamtrace(Z,sw)
 assert abs(t0-d)<1e-9 and abs(t1)<1e-9
 # Independent circle component formula using interaction picture Fourier coefficients.
 al=np.zeros((h,d),complex);C=np.eye(2,dtype=int);Cinv=np.array([[3,-2],[-4,3]],dtype=int)
 allowed=np.zeros((h,d),bool)
 for t in range(h):
  # vertex t+1: inverse cat t+1 on Fourier coefficients; edge t is before next vertex.
  allowed[t]=[tuple(c) in G for c in (lab@C.T%n)]
  C=C@B%n
  IC=np.array([[C[1,1],-C[0,1]],[-C[1,0],C[0,0]]],dtype=int)%n
  for c,z in co.items():
   v=IC@np.array(c)%n;al[t,int(v[0])*n+int(v[1])]=z
 total=0.; direct=0.;wrong=0.
 for w in range(1,d):
  a=al[:,w];g=allowed[:,w]
  # edge j=1..h after kick vertex j: edge h corresponds to g[0].
  edge=np.roll(g,-1)
  if edge.all():sq=2*abs(a.sum())**2
  else:
   # start immediately after a bad edge and walk until successive bad edges.
   bad=np.flatnonzero(~edge)[0];cur=0j;sq=0.
   for off in range(1,h+1):
    v=(bad+off)%h;cur+=a[v]
    if not edge[v]:sq+=abs(cur)**2;cur=0j
   assert abs(cur)<1e-9
  total+=sq
  # Direct directed arcs on the cycle, counting BOTH incl diagonal empty/full.
  for t in range(h):
   for u in range(h):
    arc=range(t,u) if t<=u else list(range(t,h))+list(range(u))
    arc2=range(u,t) if u<t else list(range(u,h))+list(range(t))
    if t==u:arc=[];arc2=range(h)
    f=all(edge[j] for j in arc)+all(edge[j] for j in arc2)
    direct+=(a[t].conjugate()*a[u]).real*f
    wrong+=(a[t].conjugate()*a[u]).real*all(edge[j] for j in arc)
 assert abs(direct-total)<1e-8
 pred=-4*n**4*total
 assert abs(t2-pred)<=1e-7*max(1,abs(pred)),(n,fixture,h,t2,pred)
 assert t2.real<=1e-7
 return h,float(t2.real),abs(pred+4*n**4*wrong)>1e-6
adverse=0
for n in (3,5,7,9):
 for f in range(4):
  h,v,j=one(n,f);adverse+=j;print('native sparse exact Hessian',n,f,h,v)
print('PASS 16 independently propagated derivative fixtures; wrong single-arc controls',adverse)
# Exact 41-adic valuations, abstract echo support, quadratically isolated ±9 mode.
def mpow(a,k,n):
 a=[[int(x) for x in r] for r in a];r=[[1,0],[0,1]]
 def mul(x,y):return [[sum(x[i][q]*y[q][j] for q in (0,1))%n for j in (0,1)] for i in (0,1)]
 while k:
  if k&1:r=mul(r,a)
  a=mul(a,a);k//=2
 return r
cnt=0
for n in (41,41**2,41**3,41**4):
 h=5*n//41;assert mpow(B,h,n)==[[1,0],[0,1]]
 for j in [1,2,3,4,5,10,205,410,h-1,h,h+1,h*2,h*41]:
  C=np.array(mpow(B,j,n),dtype=object)-np.eye(2,dtype=object)
  m=(n if j%5==0 else 1);z=j;v=0
  while z%41==0:z//=41;v+=1
  m=min(n,41**(v+1)) if j%5==0 else 1
  assert math.gcd(n,math.gcd(*map(int,C.ravel())))==m
  assert math.gcd(n,int(round(np.linalg.det(np.array(C+2*np.eye(2,dtype=object),dtype=float)))))==1 if n<41**3 else (int((C[0,0]+2)*(C[1,1]+2)-C[0,1]*C[1,0])%41)!=0
  cnt+=1
 support={(q,p) for p in(-1,0,1) for q in range(-9+abs(p),10-abs(p))}
 assert {c for c in support if 2*c[0]**2-c[1]**2==162}=={(9,0),(-9,0)}
print('PASS 41-adic valuation/invertible plus and extremal carrier',cnt)
# Exact cyclotomic adverse control: Q(z) Laurent degree [-1,1],
# z=exp(9is) for N=3 single cosine kick. Ring integers a+b*omega,
# omega²=-1-omega; every operation below is exact integer.
def mulq(A,B):
 a,b=A;c,d=B
 return (a@c-b@d,a@d+b@c-b@d)
def addq(A,B):return (A[0]+B[0],A[1]+B[1])
def scaleq(k,A):return (k*A[0],k*A[1])
def kronq(A,B):
 a,b=A;c,d=B
 return (np.kron(a,c)-np.kron(b,d),np.kron(a,d)+np.kron(b,c)-np.kron(b,d))
def sliceq(A,idx):return (A[0][np.ix_(idx,idx)],A[1][np.ix_(idx,idx)])
n=3;d=9;lab=np.array(list(product(range(n),repeat=2)));vv=np.zeros((d,d),dtype=object);ww=vv.copy()
root=((1,0),(0,1),(-1,-1))
for c in (np.array((1,0)),np.array((-1,0))):
 for j,a in enumerate(lab):
  u=(a+c)%3;i=int(3*u[0]+u[1]);v=int(2*(c[0]*a[1]-c[1]*a[0])%3)
  vv[i,j]+=root[v][0]-root[-v%3][0];ww[i,j]+=root[v][1]-root[-v%3][1]
H=(vv,ww);H2=mulq(H,H);I=(np.eye(d,dtype=object),np.zeros((d,d),dtype=object))
# H=ad(A) has spectrum {-3,0,3} since A eigenvalues 2,-1,-1.
assert mulq(H2,H)[0].tolist()==scaleq(9,H)[0].tolist()
assert mulq(H2,H)[1].tolist()==scaleq(9,H)[1].tolist()
# Numerators over 18 for spectral projectors Pplus,Pzero.
Pp=addq(H2,scaleq(3,H));Pz=addq(scaleq(18,I),scaleq(-2,H2))
assert all(x%6==0 for M in Pp+Pz for x in M.ravel())
# Their integer-ring numerators may be reduced to denominator 3.
Pp=tuple(M//6 for M in Pp);Pz=tuple(M//6 for M in Pz)
perm=(lab@B.T%n)@np.array([n,1]);D=np.zeros((d,d),dtype=object);D[perm,np.arange(d)]=1
J=(D,np.zeros((d,d),dtype=object));Ap=mulq(Pp,J);Az=mulq(Pz,J)
G=set(map(tuple,lab))-{(0,1),(0,2)};mask=np.array([tuple((b-a)%n) in G for a in lab for b in lab]);idx=np.flatnonzero(mask)
sw=np.arange(d*d).reshape(d,d).T.ravel();ss=np.searchsorted(idx,sw[idx])
# C_2,C_1 coefficients (numerators over 9) of masked pair compression.
C2=sliceq(kronq(Ap,Ap),idx);C1=sliceq(addq(kronq(Ap,Az),kronq(Az,Ap)),idx)
# Degree 7 of fourth power: one C1 and three C2. Cyclic trace and S commute.
prodq=mulq(C1,mulq(C2,mulq(C2,C2)))
a,b=(4*sum(M[ss,np.arange(len(ss))]) for M in prodq)
assert (a,b)==(-32,0),(a,b)
print('PASS exact signed Laurent coefficient z^7 =',a,'/',9**4,'(not positive-definite)')
