"""Global radial bounds, Wick covariance, heavy-origin overlap, exact finite filtered trace readout."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from scipy.special import j0,roots_laguerre
from scipy.linalg import dft
from fractions import Fraction as Q
from math import factorial,comb,prod
from itertools import permutations
from collections import Counter
import json
c=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 c[k]+=1
# Exact angular/Gaussian polynomial gap; direct J0 independent of Taylor truncation.
for m in range(9):
 for z in [Q(i,7) for i in range(78)]+[Q(100),Q(1600)]:
  def P(k):return sum((-z)**r/factorial(r)**2 for r in range(k+1))
  lo,hi=P(2*m+1),P(2*m);v=j0(2*np.sqrt(float(z)));ck(float(lo)-1e-12<=v<=float(hi)+1e-12,'global-Bessel-sandwich')
  ck(hi-lo==z**(2*m+1)/factorial(2*m+1)**2,'exact-odd-angular-gap')
for j in range(1,5):
 for k in range(1,5):
  for va,vb,rho in [(Q(1),Q(1),Q(1)),(Q(2),Q(4),Q(1,2)),(Q(2),Q(3),Q(0)),(Q(0),Q(3),Q(0))]:
   s=0
   for perm in permutations(range(j+k)):
    t=sum(z>=j for z in perm[:j]);s+=rho**(2*t)*va**(j-t)*vb**(k-t)
   exact=factorial(j)*factorial(k)*sum(comb(j,t)*comb(k,t)*rho**(2*t)*va**(j-t)*vb**(k-t) for t in range(1,min(j,k)+1))
   ck(s-factorial(j)*factorial(k)*va**j*vb**k==exact,'mixed-balanced-pairing-covariance')
nodes,weights=roots_laguerre(90)
for v in np.arange(0,18,.125):ck(abs(np.dot(weights,j0(2*np.sqrt(v*nodes)))-np.exp(-v))<2e-13,'Gaussian-J0-Laplace-radial')
# Periodized field evaluated with the finite forward clock polynomial. Covers all
# eigenvalues coincident and an eigenvalue atlas crossing the torus seam.
for n in (5,11,17,29):
 L=16*n;xx=np.arange(L)*n/L;h=np.arange(1,n+1);coef=np.sin(np.pi*h/(n+1))**4*np.exp(.37j*h);xgrid=np.arange(n)*n/L
 for ix in [np.zeros(n,dtype=int),np.arange(n)*16, np.array([(i*i+3*i)%L for i in range(n)])]:
  x=ix*n/L;Y=dft(n,scale='sqrtn');mark=np.diag(Y);T=(np.exp(2j*np.pi*h[:,None]*x/n)*mark).sum(1)
  A=np.exp(-2j*np.pi*xx[:,None]*h/n)@(coef*T)/np.sqrt(n)
  K=np.exp(2j*np.pi*(x[:,None,None]-xx[None,:,None])*h/n)@coef/n
  ck(np.max(np.abs(A-np.sqrt(n)*mark@K))<1e-11,'native-fourier-amplitude-factor')
  v=(abs(K)**2).sum(0);ck(abs(v.mean()-(abs(coef)**2).sum()/n)<1e-11,'periodized-single-origin-budget')
  ov=np.abs(K.conj().T@K).mean();up=(np.abs(K).mean(axis=1)**2).sum();ck(ov<=up+1e-12 and abs(up-n*np.abs(K[0]).mean()**2)<1e-12,'two-origin-overlap-with-crowding')
  for M in (.1,.5,1,2):ck(np.mean(v>M)<=v.mean()/M+1e-14,'rare-origin-not-imputed-to-design')
print(json.dumps(dict(sorted(c.items())),indent=2))
