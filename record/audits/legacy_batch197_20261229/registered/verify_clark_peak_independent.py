#!/usr/bin/env python3
"""Independent inverse Clark/curvature cross-check using direct unitary eigenspaces."""
import numpy as np
import scipy.linalg as la
from scipy.optimize import brentq

def require(c,m):
 if not c:raise RuntimeError(m)
def close(a,b,t,m):require(np.max(np.abs(np.asarray(a)-np.asarray(b)))<t,m)
def roots(x,p,phi):
 n=len(x);Y=[];v=np.sqrt(p);U=np.diag(np.exp(1j*x));V=(np.eye(n)+(np.exp(1j*phi)-1)*np.outer(v,v))@U
 z,w=np.linalg.eig(V);T=np.mod(np.angle(z),2*np.pi);o=T.argsort();t=T[o];q=np.abs(v@w[:,o])**2
 c=1/np.tan(phi/2);C=1/np.tan((t[None,:]-x[:,None])/2);close(p@C,c,3e-7,'forward');close(C@q,c,3e-7,'inverse');G=(C-c)@np.diag(q)@(C-c).T;close(G,(np.diag(1/p)-1)/np.sin(phi/2)**2,2e-6,'orthogonality');require(np.all(x<t) and np.all(t[:-1]<x[1:]),'order');return t,q

def main():
 rng=np.random.default_rng(77);counts=0;peak=0
 for n in (2,3,4,5,8):
  for k in range(10):
   x=np.r_[0,np.cumsum(rng.dirichlet(np.ones(n)*2))[:-1]*2*np.pi];p=rng.dirichlet(np.ones(n)*2)
   for phi in [.43,np.pi,5.2]:
    t,q=roots(x,p,phi);counts+=1
   t,q=roots(x,np.ones(n)/n,np.pi);K=(1/np.sin((t[None,:]-x[:,None])/2)**2).sum(axis=0)/4
   close(q,n/(4*K),5e-10,'curvature identity');
   if n==2:close(q[0],np.sin(x[1]/4)**2,1e-10,'2-point formula')
   x2=np.r_[0,np.cumsum(rng.dirichlet(np.ones(n)*1.5))[:-1]*2*np.pi];t2,q2=roots(x2,np.ones(n)/n,np.pi);dr=x2-x;lhs=np.sqrt(np.mean((dr-dr.mean())**2));rhs=2*np.sqrt(min(np.sum((q-q2)**2/q2),np.sum((q-q2)**2/q)));require(lhs<=rhs+5e-11,'uniform inversion bound');peak+=1
 print(f'PASS {counts} direct rank-one unitary spectra at N=2,3,4,5,8, including negative cot(phi/2), {peak} peak/finite-inverse comparisons and ten closed two-node calibrations.')
if __name__=='__main__':main()
