import numpy as np, math,json,random
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.hermite import hermgauss
C=0
def check(b,m):
 global C
 if not b: raise RuntimeError(m)
 C+=1
rng=np.random.default_rng(1972)
# Schur and finite bad-edge determinant rank; correlated local polynomial variance.
for d in [1,2,3,7,15,32,64]:
 B=np.eye(d)*2.1
 for i in range(d):
  j=(i+1)%d
  if i!=j:B[i,j]-=.2;B[j,i]-=.2
 S=np.linalg.inv(B)/(4*math.pi);v=np.diag(S)
 var4=np.sum(72*v[:,None]*v[None,:]*S*S+24*S**4)
 check(var4<10*d,'connected quartic variance O(d)')
 for _ in range(50):
  K=sorted(rng.choice(d,size=int(rng.integers(1,d+1)),replace=False));J=[i for i in range(d) if i not in K]
  Bj=B[np.ix_(J,J)].copy()
  affected=[i for i,a in enumerate(J) if (a+1)%d in K or (a-1)%d in K]
  for i in affected:Bj[i,i]+=.09
  changed=Bj-B[np.ix_(J,J)]
  check(np.linalg.matrix_rank(changed,tol=1e-12)<=2*len(K),'boundary rank at most 2 bad')
  ld=np.linalg.slogdet(B)[1]-(np.linalg.slogdet(Bj)[1] if J else 0)
  check(ld<=4*len(K)+1e-12,'relative determinant cost per bad vertex')
# Wick phase and direct component integral for actual local-analytic saddle structure (synthetic phase).
# Use diagonal cubic and quartic derivatives, arbitrary coupled Hessian and analytic real log amplitude.
gn,gw=hermgauss(7); gw=gw/math.sqrt(math.pi)
ln,lw=leggauss(70)
all_errors=[]
for d in [1,2,3]:
 B=np.eye(d)*2.5
 for i in range(d):
  j=(i+1)%d
  if i!=j:B[i,j]-=.13;B[j,i]-=.13
 inv=np.linalg.inv(B); T=np.linspace(.09,.15,d);V=np.linspace(.04,.11,d)
 a=np.linspace(.11,.18,d); b=np.linspace(.08,.14,d); c=np.linspace(.03,.06,d)
 # Real standard Gaussian quadrature, exact up to degree13.
 x=np.stack(np.meshgrid(*([gn]*d),indexing='ij'),axis=-1).reshape(-1,d)
 w=np.prod(np.stack(np.meshgrid(*([gw]*d),indexing='ij')),axis=0).ravel()
 G=math.sqrt(2)*x@np.linalg.cholesky(inv/(4*math.pi)).T
 Z=(1-1j)*G
 Q=(T*Z*Z)@inv.T/6
 DQ=inv[None,:,:]*(T[None,None,:]*Z[:,None,:]/3)
 L=Z@a+np.trace(DQ,axis1=1,axis2=2)
 b2=Q@a+.5*np.sum(b*Z*Z,axis=1)-.5*np.trace(DQ@DQ,axis1=1,axis2=2)
 phi4=-.5*np.einsum('ni,ij,nj->n',Q,B,Q)+.5*np.sum(T*Z*Z*Q,axis=1)+np.sum(V*Z**4,axis=1)/24
 gamma=1j*np.sum(c)+np.dot(w,b2+2j*math.pi*phi4+.5*L*L)
 check(abs(gamma.real)<1e-12,'pure imaginary Wick correction')
 for N in [71,251,801]:
  rho=min(.23,4/math.sqrt(N))
  y=np.stack(np.meshgrid(*([rho*ln]*d),indexing='ij'),axis=-1).reshape(-1,d)
  ww=np.prod(np.stack(np.meshgrid(*([rho*lw]*d),indexing='ij')),axis=0).ravel()
  u=(1-1j)*y;Q=(T*u*u)@inv.T/6;z=u+Q
  jac=np.linalg.det(np.eye(d)[None,:,:]+inv[None,:,:]*(T[None,None,:]*u[:,None,:]/3))
  phase=-.5*np.einsum('ni,ij,nj->n',z,B,z)+np.sum(T*z**3,axis=1)/6+np.sum(V*z**4,axis=1)/24
  amp=np.exp(z@a+.5*np.sum(b*z*z,axis=1))*np.prod(1+1j*c/N)
  integ=N**(d/2)*(1-1j)**d*np.dot(ww,jac*amp*np.exp(2j*np.pi*N*phase))
  principal=np.exp(-1j*np.pi*d/4)/math.sqrt(np.linalg.det(B))
  err=abs(integ/principal/np.exp(gamma/N)-1)
  all_errors.append(err*N*N/d)
  check(err*N*N/d<20,'corrected relative O(d/N²) synthetic full contour')
  if d==1:
   D=N
   total=(integ/principal)**D;target=np.exp(gamma*D/N)
   check(abs(total/target-1)<30*D/N**2,'extensive independent test at Heisenberg dimension')
# Complex Gaussian tilted polynomial identity, exact through finite Wick quadrature.
from itertools import product
for d in [2,3]:
 B=np.eye(d)*2.2+.15*np.ones((d,d))
 inv=np.linalg.inv(B); cov=inv/(4*math.pi)
 x=np.stack(np.meshgrid(*([gn]*d),indexing='ij'),axis=-1).reshape(-1,d)
 w=np.prod(np.stack(np.meshgrid(*([gw]*d),indexing='ij')),axis=0).ravel()
 G=math.sqrt(2)*x@np.linalg.cholesky(cov).T; Z=(1-1j)*G
 l=np.linspace(.1,.25,d); eps=.001
 L=Z@l; m=eps*(-2j*cov)@l
 f=lambda X:np.sum(X**4,axis=1)
 lhs=np.dot(w,np.exp(eps*L)*f(Z));rhs=np.exp(eps**2*l@(-2j*cov)@l/2)*np.dot(w,f(Z+m))
 check(abs(lhs-rhs)<1e-12,'complex polynomial Wick shift')
print(json.dumps({'status':'PASS','checks':C,'max_scaled_corrected_error':max(all_errors)},sort_keys=True))
