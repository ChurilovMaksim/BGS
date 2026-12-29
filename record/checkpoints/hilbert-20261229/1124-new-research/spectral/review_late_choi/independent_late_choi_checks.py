#!/usr/bin/env python3
if not __debug__: raise RuntimeError('optimized Python disables verification')
import math, json, numpy as np
from scipy.linalg import qr
rng=np.random.default_rng(2026122906);cross=wrong=polars=tests=0
for n in (7,11,15):
 ii=np.arange(n);om=np.exp(2j*np.pi/n)
 def W(a,b):
  x=np.zeros((n,n),complex);x[ii,(ii+a)%n]=om**((b*(ii+a*pow(2,-1,n)))%n);return x
 Ws=[W(a,b) for a in range(n) for b in range(n)];U=qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];long=qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];Y=[long];steps=[]
 for _ in range(5):
  G=Ws[int(rng.integers(n*n))]@U;Y.append(G@Y[-1]);steps.append(G)
 ts=(1,3,5);D=[np.column_stack([(Wj.conj().T@Y[t]).ravel()/np.sqrt(n) for Wj in Ws]) for t in ts];mu=0.
 for i,t in enumerate(ts):
  assert np.linalg.norm(D[i].conj().T@D[i]-np.eye(n*n),2)<2e-12
  for j in range(i):
   s=ts[j];Z=np.eye(n)
   for G in steps[s:t]: Z=G@Z
   Gij=D[j].conj().T@D[i];mu=max(mu,float(np.max(abs(Gij))))
   for a in (0,2,n+4):
    for b in (1,n+1,n-1):
     source=np.trace(Ws[a]@Ws[b].conj().T@Z)/n;wrongexpr=np.trace(Ws[a]@Ws[b].conj().T@(Y[s].conj().T@Y[t]))/n
     assert abs(source-Gij[a,b])<1.5e-13;wrong+=int(abs(source-wrongexpr)>1e-4);cross+=1
 v=rng.normal(size=n*n)+1j*rng.normal(size=n*n);v/=np.linalg.norm(v);ss=[np.argsort(abs(d.conj().T@v))[-3:] for d in D]
 cap=sum(np.sum(abs(d[:,s].conj().T@v)**2) for d,s in zip(D,ss)); assert cap<=1+mu*(sum(map(len,ss))-1)+1e-13;tests+=1
 J=np.column_stack([d[:,s[-1]] for d,s in zip(D,ss)]);gr=J.conj().T@J;ga=np.linalg.norm(gr-np.eye(3),2);assert ga<=2*mu+1e-12 and ga<1
 ev,B=np.linalg.eigh(gr);J0=J@B@np.diag(ev**(-.5))@B.conj().T;d=np.linalg.norm(J-J0,2);assert d<=(ga/(1+np.sqrt(1-ga)))+1e-12
 assert max(1-abs(np.diag(J0.conj().T@J))**2)<d*d+1e-12;polars+=1
assert wrong==cross
n=41;ii=np.arange(n);om=np.exp(2j*np.pi/n);a,b=17,1;i2=pow(2,-1,n);i8=pow(8,-1,n);R=lambda t: om**((-pow(2*t,-1,n)*ii*ii)%n)/np.sqrt(n);psi=R(a);P=np.outer(psi,psi.conj());Z=np.eye(n,dtype=complex);M=om**((-i8*(3*ii[:,None]**2-2*ii[:,None]*ii[None,:]+3*ii[None,:]**2))%n)/np.sqrt(n);assert np.linalg.norm(P@M-M@P)<1e-12;badp=np.outer(R(a+1),R(a+1).conj());assert np.linalg.norm(badp@M-M@badp)>.1;tested=0
for t in range(1,9):
 Z=M@Z;vec=Z@psi
 # Tr(P W^* M^t)=<W psi,M^t psi>; direct physical test rather than trace enumeration.
 for h in range(n):
  for k in range(n):
   wpsi=(om**((k*(ii+h*i2))%n))*psi[(ii+h)%n]; value=abs(np.vdot(wpsi,vec))**2/n
   assert abs(value-(1/n if (h-a*k)%n==0 else 0))<1e-12;tested+=1
r=17;N=41;lift=0
for j in range(1,8):
 assert (r*r-2)%N==0 and math.gcd(2*r+3,N)==1 and (3*r+4-(2*r+3)*r)%N==0;lift+=1
 r+=N*((-(r*r-2)//N)*pow(2*r,-1,41)%41);N*=41
print(json.dumps({'status':'PASS','late_cross_grams':cross,'wrong_reverse_products_detected':wrong,'time_adaptive_topk':tests,'polar_chanel_codes':polars,'native_raw_stabilizer_weyl_probabilities':tested,'explicit_p_adic_line_dimensions':lift,'wrong_aligned_stabilizer_negative':True},sort_keys=True,indent=2))
