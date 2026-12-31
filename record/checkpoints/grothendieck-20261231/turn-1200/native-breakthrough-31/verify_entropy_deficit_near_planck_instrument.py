import numpy as np
from fractions import Fraction as Q
from itertools import product
counts=0;err=0.; norms=[]; tails=[]
for n in (11,17,31,41,61):
 j=np.arange(n); jj=np.minimum(j,n-j); psi=np.exp(-np.pi*jj*jj/n);psi/=np.linalg.norm(psi)
 for wscale in (.75,1.,1.5):
  rows=[];weights=[];dist=[]
  for u,v in product(range(n),repeat=2):
   y=np.exp(2j*np.pi*u*(j+v/2)/n)*psi[(j+v)%n];rows.append(y)
   z2=min(u,n-u)**2+min(v,n-v)**2;weights.append(np.exp(-z2/(2*n*wscale*wscale)));dist.append(z2/n)
  Y=np.array(rows).T; w=np.array(weights); dist=np.array(dist)
  assert np.linalg.norm(Y@Y.conj().T/n-np.eye(n),2)<1e-12
  A=(Y*w)@Y.conj().T/n; hs=np.vdot(A,A).real/n; norms.append(n*hs)
  assert 0<np.linalg.eigvalsh(A)[-1]<=1+1e-12
  for R in (1.,2.,3.):
   Z=Y[:,dist>R*R]; D=Z@Z.conj().T/n
   rat=np.trace(A@D@A).real/np.trace(A@A).real
   assert -1e-12<=rat<=1+1e-12
   tails.append(rat)
   rr=np.trace(A@D).real; mineig=np.linalg.eigvalsh(rr*A-A@D@A).min();assert mineig>-1e-11
   counts+=1
  coeff=[];freq=[]
  for u,v in product(range(n),repeat=2):
   W=np.zeros((n,n),complex);W[j,(j+v)%n]=np.exp(2j*np.pi*u*(j+v/2)/n)
   coeff.append(abs(np.vdot(W,A)/n)**2);freq.append((min(u,n-u)**2+min(v,n-v)**2)/n)
  coeff=np.array(coeff);freq=np.array(freq);err=max(err,abs(coeff.sum()-hs));assert abs(coeff.sum()-hs)<1e-12
  assert np.dot(coeff,freq)/hs<2
for exponent in (2,10,70,155,300):
 d=Q(1,10**exponent);kap=1-d/2; eps=rho=sigma=d/100
 assert rho+sigma+kap*(Q(1,2)+eps)<Q(1,2)
 assert sigma+(Q(1,2)+eps)*Q(101,100)<Q(2,3)
print('PASS Planck Gaussian frame normalization/positive tails/Fourier concentration',counts,'norm N*HS² range',min(norms),max(norms),'max Parseval err',err)
print('PASS 5 exact entropy-deficit feasibility scales down to 1e-300')
