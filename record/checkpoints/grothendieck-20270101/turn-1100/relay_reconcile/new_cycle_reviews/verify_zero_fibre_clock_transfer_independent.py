#!/usr/bin/env python3
"""Finite relative-path and matrix-state controls for zero-fibre clock transfer.
Calibrated tau tests geometric identities, not literal asymptotic error rates.
Pass the repository verification directory for its exact ordinary Weyl helper.
"""
if not __debug__: raise RuntimeError('refuse optimized mode')
import sys,json,math
from pathlib import Path
import numpy as np
from scipy.linalg import expm
if len(sys.argv)>2: raise SystemExit('usage: script [repository computations/verification path]')
sys.path.insert(0,str(Path(sys.argv[1]).resolve() if len(sys.argv)==2 else Path(__file__).resolve().parent))
from verify_native_signed_difference_level_coproduct import bare,symbol,weyl
L=np.array([[3,-4],[-2,3]],dtype=int); Li=np.array([[3,4],[2,3]],dtype=int)
lam=3+2*np.sqrt(2);rho=1/lam;Ps=(lam*np.eye(2)-L)/(lam-rho);Pu=np.eye(2)-Ps
rng=np.random.default_rng(20270101);checks=0;rows=[]
def unitary(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q

def op(X):return float(np.linalg.norm(X,2))
def tn(X):return float(np.linalg.svd(X,compute_uv=False).sum())
def fn(X):return float(np.linalg.norm(X))
def ck(b,key):
 global checks
 if not b: raise AssertionError(key)
 checks+=1

for n in [5,7,9]:
 for tau in [0,.001]:
  co=symbol();W={k:weyl(n,*k).toarray() for k in co};M=bare(n)*np.exp(2j*np.pi*(3*n-1)/8)
  def G(z):return weyl(n,-int(z[1]),int(z[0])).toarray()
  def U(x):return expm(1j*n*tau*sum((v*np.exp(2j*np.pi*np.dot(k,L@x)/n)*W[k] for k,v in co.items())))@M
  U0=U(np.zeros(2));I=np.eye(n,dtype=complex)
  def rel(x,y,forward,m=10):
   X=I.copy();Y=I.copy();xx=np.asarray(x,float);yy=np.asarray(y,float)
   for _ in range(m):
    if forward:X=U(xx)@X;Y=U(yy)@Y;xx=L@xx;yy=L@yy
    else:xx=Li@xx;yy=Li@yy;X=U(xx).conj().T@X;Y=U(yy).conj().T@Y
   return Y.conj().T@X
  def R(x):
   s=Ps@x;return rel(s,np.zeros(2),True)@rel(x,s,False)
  def H(z):
   s=Ps@z;u=-Pu@z;return rel(s,np.zeros(2),True)@G(z)@rel(u,np.zeros(2),False).conj().T
  errs=[];flat=[];wrong=[]
  for x in [np.array([.17,.23]),np.array([.61,.12]),np.array([.44,.78]),np.array([.82,.55])]:
   v=L@x;deck=np.floor(v).astype(int);xp=v-deck
   k0=op(R(v)@U(x)-U0@R(x));e=op(R(deck)@G(deck)-H(deck));lhs=U0@R(x);rhs=H(deck)@R(xp)@G(deck).conj().T@U(x);seam=op(lhs-rhs)
   polygon=op(R(xp+deck)@G(deck)-H(deck)@R(xp));wrong.append(op(lhs-R(xp)@G(deck).conj().T@U(x)))
   ck(k0<2e-6,'finite relative clock covariance');ck(e<3e-6,'true integer deck loop orientation');ck(seam<=polygon+k0+2e-12,'polygon error transfers exactly');errs.append([k0,e,seam]);flat.append(polygon)
  ck(max(wrong)>.1,'wrong seam dropping deck factor fails')
  rows.append(dict(N=n,tau=tau,max_clock_cov=max(x[0] for x in errs),max_integer_deck=max(x[1] for x in errs),max_seam=max(x[2] for x in errs),max_polygon=max(flat),max_wrong_no_deck=max(wrong)))
# Abstract finite section clock: changing bases, correlated exact frame ordinals and bounded loop error.
for n in [4,7,11]:
 for r in [1,2,min(3,n)]:
  nb=9;T=9;Q=unitary(n);R=[unitary(n) for _ in range(nb)];shift=(np.arange(nb)*2+1)%nb
  eta=.003;Hs=[]
  for i in range(nb):
   X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(X+X.conj().T)/2;Hs.append(expm(1j*eta*A/op(A)))
  U=[R[shift[i]].conj().T@Hs[i].conj().T@Q@R[i] for i in range(nb)]
  Fs=[unitary(n)[:,:r] for _ in range(nb)];Vs=[R[i]@Fs[i] for i in range(nb)];V0=[v.copy() for v in Vs];base=np.arange(nb);states=[];local=[]
  for j in range(T+1):
   sig=sum(v@v.conj().T/r for v in Vs)/nb;states.append(sig)
   ck(abs(np.trace(sig)-1)<1e-10,'state trace');ck(np.linalg.eigvalsh(sig).max()<=1/r+1e-12,'mixed frame cap')
   if j:
    ck(tn(Q@states[-2]@Q.conj().T-sig)<=2*eta+1e-10,'trace clock defect')
    ck(max(fn(np.linalg.matrix_power(Q,j)@V0[i]-Vs[base[i]])/math.sqrt(r) for i in range(nb))<=j*eta+1e-10,'frame telescope')
   if j<T:
    Fnew=[None]*nb
    for i in range(nb):Fnew[shift[i]]=U[i]@Fs[i]
    Fs=Fnew;Vs=[R[i]@Fs[i] for i in range(nb)];base=shift[base]
  avg=sum(states[:-1])/T;ck(tn(Q@avg@Q.conj().T-avg)<=2/T+2*eta+1e-10,'averaged zero-fibre stationarity')
  ck(np.linalg.eigvalsh(avg).max()<=1/r+1e-12,'average cap')
print(json.dumps(dict(status='PASS',scope='finite actual ordinary-Weyl calibrated relative orientation/deck/covariance and abstract exact frame state telescoping; no native asymptotic or entropy conclusion certified',checks=checks,actual_relative_cases=rows),indent=2,sort_keys=True))
