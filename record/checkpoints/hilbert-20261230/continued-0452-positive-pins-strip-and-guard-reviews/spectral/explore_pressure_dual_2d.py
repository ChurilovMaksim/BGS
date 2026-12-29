"""Exploratory only; no certificate. Not an article input."""
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigs
from scipy.signal import convolve
import sys
nq=512; np_=32
q=np.arange(nq)[:,None]*2*np.pi/nq;p=np.arange(np_)[None,:]*2*np.pi/np_;u=np.cos(7*q);c=np.cos(q);ss=np.sin(q)
G=u-.1+(1-u)*(1+c)*(.1+.01*ss)+.01*(1+u)*(1-c)*(-.6*np.cos(p)+.8*np.sin(p))
H=40;P=2;K=H+P/np.sqrt(2);h=3+2*np.sqrt(2)
# exact verifier can use a slightly bigger rectangular bound or a rational relaxed set.
states=[(r,s) for r in range(-H-P,H+P+1) for s in range(-H-P,H+P+1) if abs(r+s/np.sqrt(2))<1+h/(h-1)*K and abs(r-s/np.sqrt(2))<1+K/(h-1)]
X=np.array(states); ind=np.full((2*(H+P)+1,)*2,-1);QH=H+P
ind[X[:,0]+QH,X[:,1]+QH]=np.arange(len(X));arr=[];rows=[];cols=[]
for k in range(-H,H+1):
 for l in range(-P,P+1):
  r,s=X.T;r=r+k;s=s+l;a=3*r+2*s;b=4*r+3*s;I=np.where((abs(a)<=QH)&(abs(b)<=QH))[0]; mm=ind[a[I]+QH,b[I]+QH];take=(mm>=0);rows.extend(I[take]);cols.extend(mm[take]);arr.extend([(k+H)*(2*P+1)+l+P]*sum(take))
print('states,edges',len(X),len(rows),flush=True);rows=np.array(rows);cols=np.array(cols);arr=np.array(arr)
for t in [1.625,1.72,1.77,1.8,1.84,1.9,1.95]:
 L=[]
 for sgn in [1,-1]:
  f=np.fft.fft2(np.exp(sgn*t*G))/nq/np_
  ff=np.array([[f[k%nq,l%np_] for l in range(-P,P+1)] for k in range(-H,H+1)])
  err=float(np.abs(f).sum()-np.abs(ff).sum());ff[H,P]+=err
  M=csr_matrix((np.abs(ff.ravel()[arr]),(rows,cols)),shape=(len(X),)*2)
  u=np.ones(len(X))
  for j in range(26):
   u=M@u;u/=np.max(u)
  mm=M@u;maxrat=max(mm[(u>1e-14)]/u[(u>1e-14)])
  un=np.ones(len(X))
  for j in range(1000):
   un=M@un;rr=max(un);un/=rr
   if j>50 and abs(rr-r0)<1e-13:break
   r0=rr
  L.append(rr);print(t,sgn,'radius',rr,'adjerr',err,'short ratio',maxrat,flush=True)
 print(t,'dc upper',(np.log(np.prod(L))+np.log(6)/2)/t,flush=True)
