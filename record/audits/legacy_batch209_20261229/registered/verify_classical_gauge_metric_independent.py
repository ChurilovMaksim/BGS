#!/usr/bin/env python3
"""Quantum paired Schur eigenvalue and elementary finite classical Koopman quotient checks."""
import numpy as np
from scipy.linalg import expm
def need(p,msg):
 if not p:raise RuntimeError(msg)
def haar(r,n):
 a=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];return a
def quantum():
 rng=np.random.default_rng(413);count=0
 for n in (3,5,7,9):
  U=haar(rng,n);P=abs(U)**2;J=np.ones_like(P)/n;z=np.array([.37+.24j,-.17j]);w=np.array([-.31j,.29+.37j])
  A=[]
  for _ in range(2):
   V=haar(rng,n);vals=rng.normal(size=n);vals-=vals.mean();A.append((V*vals)@V.conj().T)
  h=np.diag(np.arange(n)-(n-1)/2);g=h-U@h@U.conj().T
  for s in (0,1,2):
   B=A if s==0 else [g,A[0]] if s==1 else [g,2*g]
   forms=lambda v:sum(t*M for t,M in zip(v,B))
   d=z-w.conj();b=forms(d);D=U.conj().T@b@U
   x=np.linalg.solve(np.eye(n)-P+J,np.diag(b));x=x-x.mean()
   gamma=(np.trace(D@D)/2+np.sum(np.diag(D)*x))/n
   xr=U@(D+np.diag(x))@U.conj().T;off=xr-np.diag(np.diag(xr));need(abs(gamma-np.trace(off@off)/(2*n))<3e-13,'bilinear residual identity')
   ee=3e-4
   def lam(e):
    Uz=expm(1j*e*forms(z))@U;Uw=expm(1j*e*forms(w))@U;T=Uz*Uw.conj();v=np.linalg.eigvals(T);return v[np.argmin(abs(v-1))]
   num=(2-lam(ee)-lam(-ee))/(2*ee*ee);need(abs(num-gamma)<3e-6,'complex second coefficient/left pulse orientation')
   if s==2:need(abs(gamma)<4e-13,'pure gauge not null')
   count+=1
 return count
def classical():
 # Exact discrete invertible hyperbolic-like mapping of finite torus with uniform positions; Koopman/tested gauge null.
 c=0
 for p in (5,7,11):
  def flat(a,b):return (a%p)*p+b%p
  Q=np.zeros((p*p,p*p))
  for a in range(p):
   for b in range(p):
    # F=(2a+b,a+b) with unit determinant, Koopman f o F^-1.
    Q[flat(2*a+b,a+b),flat(a,b)]=1
  P=np.kron(np.eye(p),np.ones((p,p))/p);Sh=np.kron(np.eye(p),np.ones((p,1)));B=Sh-Q@Sh
  C=P@Q@P;J=np.ones_like(Q)/(p*p);x0=np.arange(p)-(p-1)/2
  for salt in (0,1,2):
   y=Sh@x0-Q@Sh@x0 if not salt else np.sin(np.arange(p*p)*salt*1.234);y-=y.mean()
   x=np.linalg.solve(np.eye(p*p)-C+J,P@y);d=Q.T@y
   a=(d@d/2+d@x)/(p*p);b=((np.eye(p*p)-P)@Q@(d+x));d2=np.linalg.norm(y-B@np.linalg.pinv(B)@y)**2/(p*p)
   need(abs(a-b@b/(2*p*p))<2e-12 and a+1e-12>=d2/2,'classical quotient residual lower bound')
   if not salt:need(abs(a)<2e-12,'classical pure gauge')
   c+=1
 return c
if __name__=='__main__':print(f'PASS {quantum()} actual complex two-parameter noncommuting signed Schur eigenvalue comparisons incl pure gauge; {classical()} independent invertible-map finite Koopman orientation/distance/gauge kernels. No native long-time numerical extrapolation.')
