#!/usr/bin/env python3
'''Independent finite checks of the four irreducible sectors/product Haar and exact finite-Weyl high-rank countermodels.''' 
if not __debug__: raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
import math,json
import numpy as np
import scipy.linalg as la

def ck(ok,label):
 if not ok: raise ArithmeticError(label)
def swap(d):
 F=np.zeros((d*d,d*d))
 for i in range(d):
  for j in range(d): F[i*d+j,j*d+i]=1
 return F

def irrep(d):
 gs=[];I=np.eye(d)
 for i in range(d):
  u=np.zeros((d,d));u[i,i]=1;gs.append(u)
  for j in range(i):
   u=np.zeros((d,d));u[i,j]=1;u[j,i]=1;gs.append(u)
   u=np.zeros((d,d),complex);u[i,j]=1j;u[j,i]=-1j;gs.append(u)
 I2=np.eye(d*d);L=[]
 for u in gs:
  A=np.kron(u,I)+np.kron(I,u);L.append(np.kron(I2,A)-np.kron(A.T,I2));ck(la.norm(A@swap(d)-swap(d)@A)<1e-14,'swap in full Lie commutant')
 s=la.svdvals(np.vstack(L));ck(sum(s<1e-10)==2,'complete one-factor two-positive commutant dimension exactly two');return len(gs)

def haar():
 rng=np.random.default_rng(411741);counts=0;dims=[];maxmom=0
 for a,b in ((2,2),(2,3),(3,3)):
  N=a*b;K=N*N;Fa=np.kron(swap(a),np.eye(b*b));Fb=np.kron(np.eye(a*a),swap(b));I=np.eye(K);F=Fa@Fb
  P=[((I+s*Fa)@(I+t*Fb))/4 for s in (-1,1) for t in (-1,1)];d=[round(np.trace(x)) for x in P];dims.append((a,b,d));ck(d==[a*(a+s)*b*(b+t)//4 for s in(-1,1)for t in(-1,1)],'actual block ranks')
  ck(la.norm(sum(P)-I)<1e-12 and max(la.norm(x@y-(x if i==j else 0))for i,x in enumerate(P)for j,y in enumerate(P))<1e-12,'orthogonal primitive block projections')
  psi=lambda X:sum(np.trace(p@X)/r*p for p,r in zip(P,d));
  # Orthogonal residual from span{I,F}, not from full four-block commutant.
  V=np.stack([I.ravel(),F.ravel()],axis=1);Z=Fa-(V@la.lstsq(V,Fa.ravel())[0]).reshape(K,K)
  ck(la.norm(Z)>0.5 and la.norm(psi(Z)-Z)<1e-11 and max(abs(np.vdot(x,Z))for x in(I,F))<1e-10,'partial-swap invariant orthogonal to global pairings')
  # Regroup exactly physical H^2 to a^2,b^2.
  J=np.zeros((K,K))
  for i in range(a):
   for j in range(b):
    for k in range(a):
     for l in range(b):J[(i*a+k)*b*b+j*b+l,(i*b+j)*N+k*b+l]=1
  for _ in range(10):
   z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));C=z/la.norm(z,2);D=J@np.kron(C,C)@J.T
   mom=sum(la.norm(p@D@p)**2/r for p,r in zip(P,d));maxmom=max(maxmom,mom);ck(mom<=4+1e-12,'Schur normalized block fourth trace ≤4')
   r=min(3,K);X=la.qr(rng.normal(size=(K,r))+1j*rng.normal(size=(K,r)),mode='economic')[0];Y=la.qr(rng.normal(size=(K,r))+1j*rng.normal(size=(K,r)),mode='economic')[0];E=X@X.conj().T;G=Y@Y.conj().T
   ck(np.trace(G@psi(E)).real<=r*r/min(d)+1e-12,'unnormalized equal-rank overlap')
   A=la.qr(rng.normal(size=(a,a))+1j*rng.normal(size=(a,a)))[0];B=la.qr(rng.normal(size=(b,b))+1j*rng.normal(size=(b,b)))[0];T=J@np.kron(np.kron(A,B),np.kron(A,B))@J.T
   ck(max(la.norm(T@p-p@T)for p in P)<1e-10 and la.norm(T@Z-Z@T)<1e-10,'actual product unitaries preserve four sectors and residual')
   counts+=3
  ck(abs(sum(la.norm(p)**2/r for p,r in zip(P,d))-4)<1e-12,'orthogonal four-leg projection HS² exactly 4')
 return counts,dims,maxmom

def finiteweyl():
 rng=np.random.default_rng(411742);ct=0;maxnorm=0
 for n in (5,7,9,15):
  j=np.arange(n);W=[];Ts=[];J=np.zeros((n*n,n*n))
  for x in range(n):
   for y in range(n):J[((x+y)*pow(2,-1,n)%n)*n+(y-x)%n,x*n+y]=1
  for a in range(n):
   for b in range(n):
    A=np.zeros((n,n),complex);A[j,(j+b)%n]=np.exp(2j*np.pi*a*(j+b/2)/n);W.append(A)
    t=J@np.kron(A,A)@J.T;C=np.zeros((n,n),complex);C[j,(j+b)%n]=np.exp(2j*np.pi*2*a*(j+b/2)/n)
    ck(la.norm(t-np.kron(C,np.eye(n)))<2e-10,'center/relative exact ordinary Weyl action including aliases');Ts.append(C);ct+=1
  C=np.asarray(Ts);G=C.reshape(n*n,-1)@C.reshape(n*n,-1).conj().T;ck(la.norm(G-n*np.eye(n*n))<1e-8,'center doubled modulation Weyls orthogonal for odd n')
  for _ in range(10):
   f=np.exp(2j*np.pi*rng.random(n*n))*rng.random(n*n);A=np.tensordot(f,C,axes=1)/(n*n);norm=la.norm(A,2);maxnorm=max(maxnorm,math.sqrt(n)*norm);ck(norm<=1/math.sqrt(n)+1e-12,'arbitrary complex phase means (not just characters)');ct+=1
  A=np.diag([int(k==1)for k in range(n)]);inv=np.kron(np.eye(n),A);F=J@swap(n)@J.T
  Z=np.stack([np.eye(n*n).ravel(),F.ravel()],axis=1);v=inv.ravel();res=v-Z@la.lstsq(Z,v)[0];ck(la.norm(res)>1,'relative projection not in global swap span')
  for c in C:ck(la.norm(np.kron(c,np.eye(n))@inv-inv@np.kron(c,np.eye(n)))<1e-12,'entire finite Weyl family has relative invariants')
 return ct,maxnorm

if __name__=='__main__':print(json.dumps({'status':'PASS','Lie_generators':sum(irrep(d)for d in(2,3,4)), 'product_Haar':haar(),'finite_Weyl':finiteweyl(),'scope':'countermodels only, not the native fixed pin'},sort_keys=True))
