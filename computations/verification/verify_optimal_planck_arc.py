if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite author controls for positive physical Gram, rank-one saturation and asymptotic correction."""
import math,json,itertools
from collections import Counter
import numpy as np
rng=np.random.default_rng(4113);C=Counter();M={}
def ck(k,v):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
def measure(n,base):
 x=np.arange(n);labels=list(itertools.product(range(n),repeat=2));g=sum(np.exp(-np.pi*(x+k*n)**2/n) for k in range(-4,5)); g/=np.linalg.norm(g)
 ws=np.array([np.diag(np.exp(2j*np.pi*a*x/n))@np.roll(np.eye(n),b,axis=0) for a,b in labels]);G=ws@g;gram=abs(G.conj()@G.T)**2
 if base: EV=np.eye(n,dtype=complex);al=2*np.pi*x/n
 else: EV=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0];al=rng.uniform(-np.pi,np.pi,n)
 p=abs(G.conj()@EV)**2;w=p.T@gram@p/n**2;z=(al[:,None]-al).ravel()
 beta=(gram**2).sum()/n**3;ck('genuine-Bell-two-copy-positive-weight',abs(w.sum()-n)<3e-13 and np.trace(w)>=beta-1e-14)
 return z,w.ravel(),beta
for n in [3,5,7,9]:
 for base in (True,False):
  ang,weight,beta=measure(n,base)
  for L in range(2,min(n,8)):
   j=np.arange(L);F=np.exp(1j*ang[:,None]*j);T=(F.conj().T*weight)@F
   for centered in (True,False):
    G=T-beta if centered else T.copy()
    for theta in np.linspace(-2.77,3.04,11):
     v=np.exp(-1j*theta*j);a=np.linalg.solve(G,v);cap=1/(v.conj()@a).real
     ck('exact-point-Christoffel-quadratic',abs((a*cap).conj()@G@(a*cap)-cap)<1e-12 and abs(v.conj()@(a*cap)-1)<1e-13)
     R=G-cap*np.outer(v,v.conj());r,vec=np.linalg.eigh(R)
     ck('residual-PSD-rank-loss',r[0]>-1e-12 and abs(r[0])<1e-12 and r[1]>1e-9)
     ck('any-excess-point-weight-indefinite',np.linalg.eigvalsh(G-cap*(1+1e-4)*np.outer(v,v.conj()))[0]<-1e-8)
     roots=np.roots(vec[:,0][::-1])
     ck('extremal-residual-boundary-atoms',max(abs(abs(roots)-1))<2e-8)
     Z=np.vander(roots,N=L,increasing=True)
     b=np.linalg.lstsq(Z.T,R[0,:],rcond=None)[0];err=np.max(abs((Z.conj().T*b.real)@Z-R))
     peak('residual-atomic-realization',err);ck('positive-realization-with-all-complex-moments',max(abs(b.imag))<3e-8 and min(b.real)>-1e-8 and err<7e-8)
     width=.2/n;offs=np.linspace(-width,width,13);trial=abs(np.exp(1j*np.outer(offs,j)).mean(axis=1))**2
     ck('actual-arc-polynomial-majorant',min(trial)>1-(L*width)**2/2 and (v.conj()@G@v/L**2).real/min(trial)>=cap-1e-13)
# Exact second-order shape and scale for a nonzero symmetric periodic-root test profile.
for L in (3,6,12,25,48):
 N=1e5*L**2;beta=.49;j=np.arange(L);m=j[:,None]-j[None,:]
 E=np.where(abs(m)==1,.21,np.where(abs(m)==2,-.08,0.))
 for center in (0.,.01/L,1.3/L,.39,1.51,-2.27):
  v=np.exp(-1j*center*j)
  for isbell in (0,1):
   G=(N-beta)*np.eye(L)+E+isbell*beta*np.ones((L,L))
   cap=1/(v.conj()@np.linalg.solve(G,v)).real
   g0=2*.21*np.cos(center)-2*.08*np.cos(2*center);g1=2*.21*np.cos(center)-4*.08*np.cos(2*center)
   expct=(N-beta)/L+isbell*beta*abs(v.mean())**2+g0/L-g1/L**2
   ck('explicit-second-order-Bell-and-classical-correction',abs(cap-expct)<2*L/N+2e-7)
print(json.dumps({'source':'9d6232d5c4b308bf23469255982e3344445a45c62431c5db456eea7d2b4b6aee','checks':dict(C),'maxima':M,'scope':'finite true Gabor spectral mark, extremal Toeplitz measures and perturbation algebra; no microscopic unheated bound'},sort_keys=True,indent=2))
