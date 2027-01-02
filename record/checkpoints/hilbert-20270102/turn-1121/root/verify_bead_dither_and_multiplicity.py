"""Finite conditional-rank and Gaussian dither controls; no limiting TV inference."""
import sys
if sys.flags.optimize: raise RuntimeError("Run without -O or -OO; assertions required.")
import json
import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import brentq
rng=np.random.default_rng(20270102)
minor_checks=density_checks=moment_checks=repeat_checks=0
def k(z,n):return np.cos(np.pi*z/n)/(n*np.sin(np.pi*z/n))
def kp(z,n):return -np.pi/(n*n*np.sin(np.pi*z/n)**2)
def roots(x,e,c,n):
    xx=np.r_[x,x[0]+n]
    f=lambda y:np.dot(e,k(y-x,n))-c*np.sum(e)/n
    return np.array([brentq(f,xx[j]+1e-10,xx[j+1]-1e-10,xtol=1e-12) for j in range(len(x))])
for n in (5,7,9,13):
  for rep in range(8):
    x=np.arange(n)+rng.uniform(.1,.8,n)
    for phi in (.31,1.3,np.pi,5.3):
        e=rng.uniform(.25,2.1,n); c=1/np.tan(phi/2); y=roots(x,e,c,n)
        for width in range(1,n):
            ix=np.sort(rng.choice(n,width,replace=False)); out=np.setdiff1d(np.arange(n),ix)
            M=k(y[ix,None]-x[ix][None,:],n)-c/n
            G=(k(y[ix,None]-x[out][None,:],n)-c/n)@e[out]
            recovered=-np.linalg.solve(M,G)
            assert np.max(abs(recovered-e[ix]))<2e-8
            minor_checks+=1
            r=-np.sum(e[None,:]*kp(y[ix,None]-x[None,:],n),axis=1)
            J=M/r[:,None]
            det=np.linalg.det(J)
            expected=abs(np.linalg.det(M))/np.prod(r)
            assert abs(abs(det)-expected)<1e-10*max(1.,expected)
            density=np.exp(-np.sum(e[ix]))/abs(det)
            assert np.isfinite(density) and density>0
            density_checks+=1
nodes,w=hermgauss(16);w=w/np.sqrt(np.pi)
for d in (.001,.05,.22,.61,1.):
    for amp in (0.,.04,.5,1.7,3.8):
      for ang in (0.,.7,2.1,4.6):
        a=amp*np.exp(1j*ang); nz=np.sqrt(1-d*d)*a
        z=nz+d*(nodes[:,None]+1j*nodes[None,:])
        E=abs(z)**2; weight=w[:,None]*w[None,:]
        me=np.sum(weight*E); vv=np.sum(weight*(E-me)**2)
        assert abs(me-((1-d*d)*amp*amp+d*d))<2e-11
        assert abs(vv-(d**4+2*d*d*(1-d*d)*amp*amp))<2e-10
        moment_checks+=2
# Exact cyclic grouped update: m−1 labels are dark, all new roots have
# positive separation from every old distinct pole. Repeated count
# tested with exact locked values; numerical roots only for moving part.
for mult in (2,3,4,5):
 for centers in (3,5,7):
  for rep in range(5):
    n=mult*centers
    x=np.repeat(np.arange(centers)*mult,mult).astype(float)
    for stage in range(mult):
        poles,inv,cnt=np.unique(x,return_inverse=True,return_counts=True)
        assert cnt.max()==max(1,mult-stage)
        e=rng.uniform(.4,1.6,n); group=np.bincount(inv,weights=e)
        yy=roots(poles,group,.3,n)
        assert np.min(np.abs(yy[:,None]-poles[None,:]))>1e-8
        x=np.sort(np.r_[np.repeat(poles,cnt-1),yy%n])
        assert len(x)==n
        repeat_checks+=2
print(json.dumps({"true_proper_cot_minor_inverse_checks":minor_checks,"conditional_density_jacobian_checks":density_checks,"noncentral_gaussian_moment_checks":moment_checks,"grouped_repeated_reflection_checks":repeat_checks,"scope":"finite controls only; no empirical proof of limiting TV","seed":20270102},sort_keys=True))
