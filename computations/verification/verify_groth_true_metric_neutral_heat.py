"""Finite algebra tests only. No actual asymptotic native signed trace claim."""
import itertools
import numpy as np
from scipy.linalg import block_diag, solve_discrete_lyapunov, expm
rng=np.random.default_rng(202612312246)
def check(test,name):
 if not test:raise AssertionError(name)
def herm(a):return (a+a.conj().T)/2
def eigmin(a):return np.linalg.eigvalsh(herm(a))[0]
def root(a,inverse=False):
 x,v=np.linalg.eigh(herm(a));check(x.min()>0,'positive sqrt')
 return (v*(x**(-.5 if inverse else .5)))@v.conj().T
ct=0
for n in [2,3,5,9,15]:
 for z in range(20):
  n0=n//2;n1=n-n0
  def rnd(k):return rng.normal(size=(k,k))+1j*rng.normal(size=(k,k))
  K=block_diag(rnd(n0),rnd(n1));K*=rng.uniform(.4,.99)/np.linalg.norm(K,2)
  D=block_diag(rnd(n0),rnd(n1));C=D.conj().T@D*10**rng.uniform(-1,2)
  C2=C+K.conj().T@C@K;delta=10**rng.uniform(-5,-1);r=1-delta
  B=solve_discrete_lyapunov(np.sqrt(r)*K.conj().T,C2)
  L=max(1.,np.linalg.norm(B,2),np.linalg.norm(C2,2))
  G=np.eye(n)+B/(2*L);T=root(G);Ti=root(G,True);Cp=Ti@C@Ti;Kt=T@K@Ti
  a=1/(2*r*L);eps=delta/r
  lhs=(1+eps)*np.eye(n)-a*Cp-Kt.conj().T@(np.eye(n)+a*Cp)@Kt
  check(eigmin(lhs)>-1e-8,'bilateral defect')
  R=root(np.eye(n)-a*Cp/(1+eps));Q=root(np.eye(n)+a*Cp)
  V=Q@Kt@np.linalg.inv(R)/np.sqrt(1+eps)
  check(np.linalg.norm(V,2)<=1+1e-9,'bilateral contraction')
  check(np.linalg.norm(Kt-np.sqrt(1+eps)*np.linalg.inv(Q)@V@R)<1e-8,'exact factor')
  S=np.diag(np.r_[np.ones(n0),-np.ones(n1)])
  cs=np.linalg.eigvalsh(Cp)
  for h in [1,3,11,30]:
   KK=np.linalg.matrix_power(Kt,h)
   check(abs(np.trace(S@np.linalg.matrix_power(K,h))-np.trace(S@KK))<1e-8,'signed similarity')
   sv=np.linalg.svd(KK,compute_uv=False)
   cap=(1+eps)**(h/2)*((1-a*cs/(1+eps))/(1+a*cs))**(h/2)
   # Compare all fixed Schatten powers via exact product majorization.
   for p in [.5,1.,2.,4.]:
    check(np.sum(sv**p)<=np.sum(cap**p)+1e-8,'Schatten cap')
  ct+=1
print('nonnormal parity bilateral Gramian cases',ct)
def det(u,v):return int(u[0]*v[1]-u[1]*v[0])
def area(z,N):
 s=np.array([0,0],dtype=np.int64);A=0
 for a in z:
  A=(A+det(s,a))%N;s=(s+a)%N
 return A,s
ct=0
for N in [3,5,7,9,41,1681]:
 T=np.array([[3,2],[4,3]],np.int64);v=np.array([1,0],np.int64)
 Ti=np.array([[3,-2],[-4,3]],np.int64)%N
 for m in [1,2,3,5,17,50]:
  tp=[np.eye(2,dtype=np.int64)]
  for _ in range(m):tp.append(tp[-1]@T%N)
  for _ in range(10):
   u=rng.integers(0,N,m,dtype=np.int64);c=(u-6*np.roll(u,1)+np.roll(u,2))%N
   z=[c[t]* (tp[t]@v %N)%N for t in range(m)]
   A,V=area(z,N)
   R0=(u[-1]*(Ti@v%N)-u[-2 if m>1 else -1]*v)%N
   TV=tp[m]@R0%N
   check(np.array_equal(V,(TV-R0)%N),'cyclic endpoint')
   check((A-4*int(np.dot(np.roll(u,1),c))+det(R0,TV))%N==0,'cyclic area')
   # arbitrary vector cyclic relative action
   vs=rng.integers(0,N,(m,2),dtype=np.int64);cs=rng.integers(0,N,(m,2),dtype=np.int64)
   dv=np.array([(cs[t]-Ti@cs[t-1])%N for t in range(m)])
   A,V=area([tp[t]@vs[t]%N for t in range(m)],N)
   Ap,Vp=area([tp[t]@(vs[t]+dv[t])%N for t in range(m)],N)
   b=Ti@cs[-1]%N;B=tp[m]@b%N
   g=(-det(b,V)+det(V,B)-det(b,B))%N
   loc=sum(det((cs[t]+Ti@cs[t-1])%N,vs[t])+det(Ti@cs[t-1]%N,cs[t]) for t in range(m))
   check(np.array_equal(Vp,(V+B-b)%N),'vector cyclic endpoint')
   check((Ap-A-loc-g)%N==0,'vector local neutral action')
   ct+=1
print('exact modular cyclic actions',ct)
ct=0
for N in [3,5,9]:
 ib=(N+1)//2
 for k in [1,2,3,4]:
  H=-6*np.eye(k,dtype=np.int64)
  for i in range(k-1):H[i,i+1]=H[i+1,i]=1
  X=np.array(list(itertools.product(range(N),repeat=k)),dtype=np.int64)
  A=-4*H
  ker=X[np.all(X@A%N==0,axis=1)]
  for _ in range(4):
   l=rng.integers(0,N,k,dtype=np.int64)
   q=(ib*np.sum((X@A)*X,axis=1)+X@l)%N
   val=abs(np.mean(np.exp(2j*np.pi*q/N)))**2
   exp=len(ker)/N**k if np.all(ker@l%N==0) else 0
   check(abs(val-exp)<1e-10,'Gauss exact')
   ct+=1
print('composite modular flat Gauss cases',ct)
# Exact ratio Hessian vs Richardson finite difference.
def ratio(U,a,b,t):
 n=len(U);ang=np.angle(np.linalg.eigvals(U));z=ang-2*np.pi*t/n
 ca=np.cosh(2*np.pi*a/n);cb=np.cosh(2*np.pi*b/n)
 return float(np.prod((ca-np.cos(z))/(cb-np.cos(z))))
ct=0;worst=0.
for n in [3,5,7,11]:
 for _ in range(20):
  angles=2*np.pi*np.arange(n)/n+rng.uniform(-.05,.05,n);U=np.diag(np.exp(1j*angles))
  X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));B=herm(X)/n**.5
  a,b,t=.35,1.1,.17;z=angles-2*np.pi*t/n;ca=np.cosh(2*np.pi*a/n);cb=np.cosh(2*np.pi*b/n)
  dena=ca-np.cos(z);denb=cb-np.cos(z)
  g=np.sin(z)*(1/denb-1/dena)
  g2=np.cos(z)*(1/denb-1/dena)-np.sin(z)**2*(1/denb**2-1/dena**2)
  x1=np.diag(B).real;x2=np.zeros(n)
  for j in range(n):
   for k in range(n):
    if j!=k:x2[j]+=abs(B[j,k])**2/np.tan((angles[j]-angles[k])/2)
  f=ratio(U,a,b,t);want=f*((g@x1)**2-g2@(x1*x1)-g@x2)
  def second(h):return (ratio(expm(1j*h*B)@U,a,b,t)+ratio(expm(-1j*h*B)@U,a,b,t)-2*f)/h**2
  h=4e-4;obs=(4*second(h/2)-second(h))/3
  err=abs(obs-want)/max(1,abs(want));check(err<2e-6,'ratio radial Hessian')
  worst=max(worst,err);ct+=1
print('radial Hessian cases',ct,'max scaled error',worst)
