#!/usr/bin/env python3
"""Independent finite exact anti-root decoder and noncommuting physical chart/leaf checks; no asymptotic inference."""
import sys
if not __debug__: raise SystemExit("refuse optimized mode")
import numpy as np,itertools,math,json
rng=np.random.default_rng(202701011)
L=(3,-4,-2,3); Li=(3,4,2,3); I=(1,0,0,1)
def mm(a,b):return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def powl(n):
 a=L if n>=0 else Li; k=abs(n); x=I
 while k:
  if k%2:x=mm(x,a)
  a=mm(a,a);k//=2
 return x
def mv(a,v):return (a[0]*v[0]+a[1]*v[1],a[2]*v[0]+a[3]*v[1])
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def sub(x,y):return(x[0]-y[0],x[1]-y[1])
def center(i,d):return (i+d//2)%d-d//2
cnt={}; err=0.; dist=0.
def ck(k,t):
 if not t:raise AssertionError(k)
 cnt[k]=cnt.get(k,0)+1
def near(k,x,y,tol=2e-10):
 global err
 e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))));err=max(err,e)
 ck(k,e<tol)
def urand(n):
 v=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(v)
 return q*np.exp(-1j*np.angle(np.diag(r)))
def adj(q,x):return q@x@q.conj().T
def wmat(n,u,v):
 j=np.arange(n);return np.diag(np.exp(2j*np.pi*u*(j+v/2)/n))@np.roll(np.eye(n),-v,axis=0)
def deck(n,z):return wmat(n,-int(z[1]),int(z[0]))
def projdiff(a,b):
 z=np.vdot(b,a);return np.linalg.norm(a-b*z/abs(z))
def nearp(k,a,b):near(k,projdiff(a,b),0,3e-10)
# Exact closed dense anti-root test, no floating-point coordinates.
alph=[(-2,1),(0,0),(1,0),(0,2),(1,1),(2,-2)]
for h,ts in [(36,[0,12,24]),(48,[3,18,33]),(64,[1,17,33,49])]:
 A=powl(h);A=(A[0]+1,A[1],A[2],A[3]+1);den=A[0]*A[3]-A[1]*A[2]; Ai=(A[3],-A[1],-A[2],A[0])
 seen=set(); circ=sorted(ts+[v+h for v in ts])
 def midpoint(a,b):return (a+b)//2
 for path in itertools.product(alph,repeat=len(ts)):
  init=(0,0)
  for t,b in zip(ts,path):init=add(init,mv(powl(-t),b))
  nn=mv(Ai,init); residue=tuple(z%den for z in nn)
  ck("injective_bounded_antiroots",residue not in seen);seen.add(residue)
  ck("antiperiodic_root_equation",all(z%den==0 for z in mv(A,nn)))
  def quiet(m):return tuple(center(z,den) for z in mv(powl(m),nn))
  for j,t in enumerate(circ):
   l=circ[j-1] if j else circ[-1]-2*h
   rr=circ[j+1] if j+1<len(circ) else circ[0]+2*h
   ml,mr=midpoint(l,t),midpoint(t,rr); u,v=quiet(ml),quiet(mr)
   ck("exact_quiet_cell",max(abs(z) for z in (*u,*v))*4 < den)
   H=sub(mv(powl(t-mr),v),mv(powl(t-ml),u)); b=path[j%len(path)]
   if j>=len(path):b=tuple(-z for z in b)
   ck("exact_quiet_decoder",H==tuple(den*z for z in b))
# Genuine ordinary deck coordinates on odd finite spaces with translated finite-kick and compatible metaplectic.
# Exact covariance tested beyond mere random chart identities. Moderate diagnostic coupling exposes noncommuting terms;
# the literal 1e-80 case is checked too but does not numerically resolve a tiny spectral splitting.
N0=48; xx,yy=np.meshgrid(np.arange(N0)/N0,np.arange(N0)/N0,indexing="ij")
r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
g=np.cos(14*np.pi*xx)+r(xx)/10+r(xx)*np.sin(2*np.pi*xx)/100+r(xx+.5)*((-3/5)*np.cos(2*np.pi*yy)+(4/5)*np.sin(2*np.pi*yy))/100-.1
co=np.fft.fft2(g)/N0**2; gi=[(int(u if u<N0//2 else u-N0),int(v if v<N0//2 else v-N0),co[u,v]) for u,v in np.argwhere(abs(co)>1e-10)]
for n in (3,5,7,9):
 ii,jj=np.indices((n,n)); M=np.exp(-2j*np.pi*pow(8,-1,n)*(3*ii**2-2*ii*jj+3*jj**2)/n)/np.sqrt(n)
 def avec(y):return sum(c*np.exp(2j*np.pi*(u*y[0]+v*y[1])/n)*wmat(n,u,v) for u,v,c in gi)
 Lf=np.asarray(L).reshape(2,2)
 def Un(y,tau):
  ss,V=np.linalg.eigh(avec(Lf@y));return (V*np.exp(1j*tau*n*ss))@V.conj().T@M
 for tau in (1e-80,.031):
  for _ in range(10):
   y=rng.uniform(-.45,.45,2);z=rng.integers(-4,5,2)
   near("literal_symbol_deck_covariance",adj(deck(n,z),avec(y)),avec(y+z))
   nearp("one_step_native_deck",Un(y+z,tau),deck(n,Lf@z)@Un(y,tau)@deck(n,z).conj().T)
   zs=rng.integers(-3,4,(5,2));P=np.eye(n);Q=np.eye(n)
   for t in range(4):
    yn=(Lf@y)%1; ca=np.rint(Lf@y-yn).astype(int);z0,z1=zs[t:t+2];B=deck(n,-ca)@Un(y,tau)
    B1=deck(n,z1-ca-Lf@z0)@Un(y+z0,tau)
    nearp("physical_varying_chart_gate",B1,deck(n,z1)@B@deck(n,z0).conj().T)
    C=(np.eye(n)+urand(n))/2;P=B@C@P;Q=B1@adj(deck(n,z0),C)@Q;y=yn
   nearp("physical_whole_compensation",Q,deck(n,zs[-1])@P@deck(n,zs[0]).conj().T)
# Test exact noncommuting leaf factor rearrangement; adjoint projective equality not H_b=G_b assumed.
for n in (3,5,7,9,13):
 for _ in range(32):
  w,b=rng.integers(-4,5,(2,2));Gw=deck(n,w);Gb=deck(n,b);Gsum=deck(n,w+b)
  S,T,Sb,Tb=[urand(n) for _ in range(4)]; C=Gw@T.conj().T
  H=S@Gw@T.conj().T; Hap=Sb@Gb@adj(Gw,Tb).conj().T
  Hsum=(S@Sb)@Gsum@(T@Tb).conj().T
  nearp("noncommuting_leaf_split",Hsum,S@Hap@C)
  lhs=C.conj().T@Hap@C;rhs=H.conj().T@Hsum
  nearp("physical_relative_gate_order",lhs,rhs)
  X=urand(n);near("conjugation_loss_identity",adj(lhs,X),adj(rhs,X))
# Unbiased cover symbol checked directly for actual L stable projector on all small odd controls.
Ps=np.array([[.5,1/np.sqrt(2)],[1/(2*np.sqrt(2)),.5]])
for n,W in itertools.product((3,5,7,9,11),(12,27)):
 wr=np.array(list(itertools.product(range(-W,W+1),repeat=2))); v=wr@Ps.T
 z=(np.floor(v+1e-12).astype(int)%n);counts=np.bincount(z[:,0]*n+z[:,1],minlength=n*n)
 near("half_open_cover_histogram_mass",counts.sum(),(2*W+1)**2)
 for k in itertools.product(range(-3,4),repeat=2):
  if k==(0,0):continue
  pp=Ps.T@np.asarray(k)/n
  prod=np.prod([np.mean(np.exp(2j*np.pi*b*np.arange(-W,W+1))) for b in pp])
  near("projected_cover_Dirichlet",np.mean(np.exp(2j*np.pi*(v@k)/n)),prod)
  ix=0 if k[1] else 1; di=abs(pp[ix]-np.rint(pp[ix]))
  ck("quadratic_cover_small_divisor",di>=1/(100*n*(n+sum(abs(x) for x in k))))
print(json.dumps({"status":"PASS","seed":202701011,"counts":cnt,"max_matrix_or_scalar_error":float(f"{err:.3g}"),"scope":"finite controls only; actual temporal Sine law not estimated"},indent=2,sort_keys=True))
