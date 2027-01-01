if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product
from collections import Counter
import numpy as np
import json
rng=np.random.default_rng(2027010158);C=Counter();r=.5;M=np.sqrt((1+r)/(1-r));maxerr=0.
def randU(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def a(g,alpha):return np.sqrt(1-r*r)*g/((1-r*np.exp(-1j*alpha))-1j*(1+r*np.exp(-1j*alpha))*g)
def func(G,alpha):
 e,U=np.linalg.eigh(G);return (U*a(e,alpha))@U.conj().T
for n in (3,4,5):
 for k in range(2,min(n,4)+1):
  inds=list(permutations(range(n),k));d=len(inds)
  for trial in range(3):
   th=rng.uniform(-np.pi,np.pi,n);V=randU(n);A=V@np.diag(np.exp(1j*th))@V.conj().T
   # Direct transfer with transpose anchor in physical distinct-sector basis.
   X=np.array([[np.prod([V[x[j],i[j]] for j in range(k-1)])*V[x[-1],i[-1]].conjugate() for x in inds] for i in inds]).conjugate()
   # For generic U, X is R|Q in spectral coordinates, conjugate arrangement
   # irrelevant for common congruence: use exact Vandermonde multipliers.
   z=np.exp(1j*th);det=np.array([np.prod([z[i[j]]-z[i[l]] for j in range(k) for l in range(j+1,k)]) for i in inds]);X=det[:,None]*X
   H=X.conj().T@X;ev,Vec=np.linalg.eigh(H);assert ev.min()>1e-14
   ih=(Vec/np.sqrt(ev))@Vec.conj().T;Y=X@ih;assert np.linalg.norm(Y.conj().T@Y-np.eye(d))<1e-5;C['distinct_transfer']+=1
   G=[];exact=[]
   for j in range(k-1):
    g=np.array([-1/np.tan((th[i[j]]-th[i[-1]])/2)/n for i in inds]);exact.append(g);G.append(Y.conj().T@np.diag(g)@Y)
   al=rng.uniform(0,2*np.pi,k-1);Z=np.eye(d,dtype=complex);vals=np.ones(d)
   for j in range(k-1):
    Z=Z@func(G[j],al[j]);vals*=abs(a(exact[j],al[j]))**2
    c=(1+1j*exact[j])/(1-1j*exact[j]);q=exact[j]**2/(1+exact[j]**2);p=(1-r*r)/abs(1-r*np.exp(-1j*al[j])*c)**2
    assert np.max(abs(abs(a(exact[j],al[j]))**2-q*p))<1e-13;C['sensor_scalar']+=d
   full=np.linalg.norm(Z,'fro')**2/n;err=abs(full-sum(vals)/n);assert err<2e-6*max(1,full);maxerr=max(maxerr,float(err));C['joint_marked_response']+=1
   for b in sorted({1,min(3,d-1),d//2}):
    J=randU(d)[:,:d-b];Z2=np.eye(d-b,dtype=complex);GG=[]
    for j in range(k-1):
     Gp=J.conj().T@G[j]@J;GG.append(Gp);Z2=Z2@func(Gp,al[j])
    cmp=np.linalg.norm(Z2,'fro')**2/n
    ub=(8*(k-1)+1)*M**(2*(k-1))*b/n;assert cmp>=0 and abs(full-cmp)<=ub+1e-8;C['positive_compressed_rank']+=1
    if k>2 and d-b>1:assert np.linalg.norm(GG[0]@GG[1]-GG[1]@GG[0])>1e-8;C['noncommuting_compression_adverse']+=1
# Product Poisson Fourier multiplier: exact quadrature on increasingly fine meshes.
for rr in (.2,.5,.75):
 u=np.arange(1024)*2*np.pi/1024;P=(1-rr**2)/abs(1-rr*np.exp(1j*u))**2
 for j in range(-10,11):assert abs(np.mean(P*np.exp(1j*j*u))-rr**abs(j))<1e-12;C['Poisson_multiplier']+=1
print(json.dumps({'status':'PASS','counts':dict(C),'total':sum(C.values()),'maximum_response_error':maxerr},sort_keys=True))
