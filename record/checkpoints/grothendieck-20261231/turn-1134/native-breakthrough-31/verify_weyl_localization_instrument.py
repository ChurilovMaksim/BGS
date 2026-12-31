import numpy as np
import math
from itertools import product
from scipy.linalg import expm
assert __debug__
rng=np.random.default_rng(20261231)
def W(n,u,v):
 j=np.arange(n);A=np.zeros((n,n),complex);A[j,(j+v)%n]=np.exp(2j*np.pi*u*(j+v/2)/n);return A
def unitary(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return expm(1j*(x+x.conj().T)/2)
def hs(x):return np.vdot(x,x).real/x.shape[0]
maxerr=0
for n in (3,5,7,9,13):
 ww=[W(n,u,v) for u,v in product(range(-(n-1)//2,(n-1)//2+1),repeat=2)]
 for _ in range(8):
  x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=x@x.conj().T;A/=np.linalg.norm(A,2);T=unitary(n)
  Ks=[H@A@H.conj().T/(n*np.sqrt(hs(A))) for H in ww]
  assert np.linalg.norm(sum(K.conj().T@K for K in Ks)-np.eye(n),2)<1e-12
  assert np.linalg.norm(sum(K@K.conj().T for K in Ks)-np.eye(n),2)<1e-12
  comm=[T@K-K@T for K in Ks];a=np.array([np.trace(H.conj().T@A)/n for H in ww]);left=sum(hs(C) for C in comm);right=sum(abs(z)**2*hs(T@H-H@T) for z,H in zip(a,ww))/np.sum(abs(a)**2)
  assert abs(left-right)<1e-10;maxerr=max(maxerr,abs(left-right))
  S=sum(C.conj().T@C for C in comm);assert np.linalg.eigvalsh(S).max()<=4+1e-12
print('PASS exact Weyl localization budgets and square-sum commutator identity 40 fixtures max',maxerr)
# Tensor telescopes and aggregate near-flat marginals on entangled vectors.
n=3;d=n**4;ww=[W(n,u,v) for u,v in product(range(n),repeat=2)]
# maximally entangled across endpoints 1,3 and 2,4, each marginal I/n.
X=np.zeros((n,n,n,n),complex)
for i in range(n):
 for j in range(n):X[i,j,i,j]=1/n
X=X.ravel();Ks=[];Ts=[]
for i in range(4):
 A=np.diag(rng.uniform(.1,1,n));Ks.append([H@A@H.conj().T/(n*np.sqrt(hs(A))) for H in ww]);Ts.append(unitary(n))
kron=lambda M:np.kron(np.kron(M[0],M[1]),np.kron(M[2],M[3]))
T=kron(Ts);left=0.;state_mass=0.;marg=[np.zeros((n,n),complex) for _ in range(4)]
for idx in product(range(n*n),repeat=4):
 K=kron([Ks[i][idx[i]] for i in range(4)]);Y=K@X;state_mass+=np.vdot(Y,Y).real
 left+=np.linalg.norm((T@K-K@T)@X)**2
 for j in range(4):
  a=np.moveaxis(Y.reshape([n]*4),j,0).reshape(n,-1);marg[j]+=a@a.conj().T
right=4*sum(sum(hs(Ti@K-K@Ti) for K in KI) for Ti,KI in zip(Ts,Ks))
assert abs(state_mass-1)<1e-10 and left<=right+1e-10
assert max(np.linalg.norm(r-np.eye(n)/n,2) for r in marg)<1e-10
print('PASS four-endpoint actual tensor instrument aggregate marginals/commutator,',n**8,'outcomes')
# Exact scalarization of physical loss trace for arbitrary positive A,B: localization tail algebra.
for n in (3,5,7):
 ww=[W(n,u,v) for u,v in product(range(n),repeat=2)];A=np.diag(rng.uniform(.1,1,n));B=np.diag(rng.uniform(0,1,n));R=sum((H@A@H.conj().T).conj().T@(H@B@H.conj().T)@(H@A@H.conj().T)/(n*n*hs(A)) for H in ww)
 assert np.linalg.norm(R-np.trace(A@B@A)/np.trace(A@A)*np.eye(n),2)<1e-12
print('PASS localization loss scalarization 3 fixtures')
