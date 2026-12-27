#!/usr/bin/env python3
"""Finite diagnostics: arbitrary U(N) mixed rep full affine fibre Fourier
trace INCLUDING specified scalar phases; unequal harmonic Bell and Lie
normality/covariance. Synthetic finite matrices, not native large-N dynamics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm,block_diag
rng=np.random.default_rng(20261227)
tol=3e-10

def kron_all(xs):
 z=np.ones((1,1),complex)
 for x in xs:z=np.kron(z,x)
 return z

def rho(u,p,q):return kron_all([u]*p+[u.conj()]*q)
def diff(a,p,q):
 N=a.shape[0];l=p+q;I=np.eye(N);ret=np.zeros((N**l,N**l),complex)
 for j in range(l):ret+=kron_all([(a if j<p else -a.T) if i==j else I for i in range(l)])
 return ret

def randU(N):
 z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,r=np.linalg.qr(z)
 return q*np.exp(-1j*np.angle(np.diag(r)))

def norm(a):return float(np.linalg.norm(a,2)) if min(a.shape,default=0)>0 else 0.

def insert(N,p,q,i,j):
 l=p+q;E=np.zeros((N**l,N**(l-2)))
 for col,v in enumerate(itertools.product(range(N),repeat=l-2)):
  L=list(v[:p-1]);R=list(v[p-1:])
  for a in range(N):
   x=L.copy();y=R.copy();x.insert(i,a);y.insert(j,a)
   E[np.ravel_multi_index(tuple(x+y),(N,)*l),col]=1/np.sqrt(N)
 return E

# Unequal mixed differential, exact scalar charge and polar lower degree.
for N,p,q in [(2,1,0),(3,1,2),(3,2,1),(2,3,1),(2,3,2)]:
 l=p+q;u=randU(N);w=randU(N);C=diff(w,p,q);U=rho(u,p,q)
 assert norm(C@C.conj().T-C.conj().T@C)<tol
 assert norm(C.conj().T-diff(w.conj().T,p,q))<tol
 assert norm(U@C@U.conj().T-diff(u@w@u.conj().T,p,q))<tol
 a=(w+w.conj().T)/2
 assert norm(rho(expm(.23j*a),p,q)-expm(.23j*diff(a,p,q)))<tol
 phase=np.exp(2j*np.pi/N);assert norm(rho(phase*np.eye(N),p,q)-phase**(p-q)*np.eye(N**l))<tol
 # Synthetic bare unitary with nontrivial scalar period, conjugation exact.
 P=5;bare=np.exp(.17j)*np.diag(np.exp(2j*np.pi*np.arange(N)/P));d=rho(bare,p,q)
 assert norm(np.linalg.matrix_power(d,P)-np.exp(.17j*P*(p-q))*np.eye(N**l))<tol
 assert norm(np.linalg.matrix_power(d,P)@C@np.linalg.matrix_power(d,P).conj().T-C)<tol
 if p and q:
  Es=[insert(N,p,q,i,j) for i in range(p) for j in range(q)]
  R=np.column_stack(Es);a,s,b=np.linalg.svd(R,full_matrices=True);rank=np.count_nonzero(s>1e-10);Qh=a[:,rank:];Ph=Qh@Qh.conj().T;J=b[:rank,:].conj().T@a[:,:rank].conj().T
  assert norm(J.conj().T@J-(np.eye(N**l)-Ph))<tol
  assert max(norm(E.conj().T@Qh) for E in Es)<tol
  lower=rho(u,p-1,q-1)
  assert norm(J@U-block_diag(*([lower]*p*q))@J)<tol
  assert norm(Ph@C-C@Ph)<tol
  assert norm(Ph@U-U@Ph)<tol
  # Rectangular zero-Bell pair sum on homogeneous harmonic complement.
  S=sum(E@E.conj().T for E in Es)
  assert norm(S@Qh)<tol
  assert np.linalg.eigvalsh(S)[-1]<=min(p,q)+p*q/N+tol
  print(f'charge {p-q}, N={N}, slots={p},{q}, harmonic rank={Qh.shape[1]} exact polar/normality/covariance PASS')
 else:print(f'pure unequal slots {p},{q}, N={N} derivative/charge PASS')

# Full torus finite-fibre partial trace including all scalar phases with
# synthetic B(x)=diag(integer Fourier phases)*M and explicit phased deck.
T=((3,2),(4,3));R=((3,4),(2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mp(A,k):
 z=((1,0),(0,1))
 for _ in range(k):z=mm(z,A)
 return z

def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def fibre(m,h,N):
 U=mp(R,m);A=((U[0][0]-1,U[0][1]),(U[1][0],U[1][1]-1));det=A[0][0]*A[1][1]-A[0][1]*A[1][0];adj=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));Delta=abs(det);S=set()
 for a,b in itertools.product(range(Delta),repeat=2):
  v=(F(h[0],N)+a,F(h[1],N)+b);x=tuple((u/det)%1 for u in mv(adj,v));S.add(x)
 assert len(S)==Delta
 return sorted(S)
N=3;bare=np.exp(.37j)*randU(N);freqs=[(0,0),(1,0),(0,1)]
def B(x):return np.diag([np.exp(2j*np.pi*float(sum(a*b for a,b in zip(v,x)))) for v in freqs])@bare

def tensor_coeff(p,q):
 out={};D=rho(bare,p,q)
 for row,labels in enumerate(itertools.product(range(N),repeat=p+q)):
  v=(0,0)
  for j,i in enumerate(labels):v=add(v,freqs[i] if j<p else tuple(-a for a in freqs[i]))
  if v not in out:out[v]=np.zeros_like(D)
  out[v][row,:]=D[row,:]
 return out

def coeff_product(p,q,m):
 C=tensor_coeff(p,q);A={(0,0):np.eye(N**(p+q),dtype=complex)}
 for j in range(m):
  U=mp(T,j);next={}
  for a,v in A.items():
   for b,w in C.items():
    z=add(a,mv(U,b));next[z]=next.get(z,0)+v@w
  A=next
 return A

mx=0.; phase_sensitive=0; cases=0
for p,q in [(1,0),(0,1),(2,1),(1,2),(1,1)]:
 for m in [1,2]:
  coeff=coeff_product(p,q,m);U=mp(T,m);D=((U[0][0]-1,U[0][1]),(U[1][0],U[1][1]-1));det=D[0][0]*D[1][1]-D[0][1]*D[1][0];adj=((D[1][1],-D[0][1]),(-D[1][0],D[0][0]))
  for h in [(0,0),(1,0),(1,2),(2,2)]:
   phi=.19+.13*h[0];W0=np.diag(np.exp(2j*np.pi*h[0]*np.arange(N)/N))@np.roll(np.eye(N),h[1],axis=0);W=np.exp(1j*phi)*W0
   direct=np.zeros((N**(p+q),N**(p+q)),complex);pts=fibre(m,h,N)
   for x in pts:
    Z=np.eye(N,dtype=complex)
    for j in range(m):Z=Z@B(mv(mp(R,j),x))
    direct+=rho(Z@W,p,q)/len(pts)
   part=np.zeros_like(direct);endpoint=rho(W,p,q)
   # Use l=(T^m-I)k, then k→−k is the exact diagonal sum sign convention.
   for v,A in coeff.items():
    num=mv(adj,v)
    if all(x%abs(det)==0 for x in num):
     k=tuple(x//det for x in num);phase=np.exp(2j*np.pi*sum(a*b for a,b in zip(k,h))/N);part+=A@endpoint*phase
   err=norm(direct-part);mx=max(mx,err);assert err<tol
   if p!=q and norm(part)>1e-7:
    # Omitting the endpoint scalar changes the matrix moment in this gauge.
    wrong=part*np.exp(-1j*phi*(p-q));assert norm(wrong-part)>1e-8;phase_sensitive+=1
   cases+=1
print('full arbitrary mixed-rep Fourier/fibre cases',cases,'max residual',mx,'phase-sensitive unequal cases',phase_sensitive)
assert phase_sensitive>0
print('PASS: all finite unequal harmonic and scalar-safe chosen-gauge diagnostics.')
