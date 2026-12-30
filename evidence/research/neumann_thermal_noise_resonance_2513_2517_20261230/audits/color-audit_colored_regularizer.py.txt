#!/usr/bin/env python3
"""Independent direct physical coefficient-space/realized-matrix controls. No imports from author."""
import json,itertools
from collections import Counter
import numpy as np
from scipy.linalg import expm
rgen=np.random.default_rng(814697); counts=Counter(); errors={}
def ok(b,k):
 if not b: raise AssertionError(k)
 counts[k]+=1
def err(x,k,t=1e-8):
 errors[k]=max(abs(float(x)),errors.get(k,0));ok(abs(x)<t,k)
for n in [5,7,9,13]:
 ix=np.arange(n); X=np.array(list(itertools.product(ix,repeat=2))); phase=X[:,0:1]*X[:,1]-X[:,1:2]*X[:,0]; F=np.exp(2j*np.pi*phase/n)/n
 g=np.exp(-np.pi*(ix[:,None]+n*np.arange(-6,7))**2/n).sum(1); g/=np.linalg.norm(g); W=np.array([np.diag(np.exp(2j*np.pi*v*ix/n))@np.roll(np.eye(n),u,axis=0) for u,v in X]); G=W@g
 a=np.abs(G@g)**2
 err(np.max(abs(F@F-np.eye(n*n))),'symplectic_F_involution');err(np.max(abs(F@a-a)),'actual_seed_selfdual')
 def K(t):
  return np.exp(-np.pi*t*(X[:,:,None]+n*np.arange(-7,8))**2/n).sum(2).prod(1)
 for rho in [.25,.8]:
  kd=K(rho); ev=n*kd.copy();ev[0]=0; C=(F*ev)@F; err(np.max(abs(C.imag)),'real_covariance');C=C.real
  err(np.max(abs(C.sum(1))),'traceless_label_covariance');err(np.max(abs(F@K(1+rho)-K(1/(1+rho))/(1+rho))),'thermal_Poisson');ok(np.min((F@K(1+rho)).real-K(1)/(1+rho))>-1e-12,'thermal_inequality')
  for typ in range(3):
   if typ==0: U=np.eye(n,dtype=complex)
   elif typ==1: U=np.linalg.qr(rgen.normal(size=(n,n))+1j*rgen.normal(size=(n,n)))[0]
   else: U=np.linalg.qr(np.column_stack([g,W[(n//2)*n+n//2]@g,rgen.normal(size=(n,n-2))+1j*rgen.normal(size=(n,n-2))]))[0]
   th=np.arange(n)*np.sqrt(2); M=(U*np.exp(1j*th))@U.conj().T
   for r in sorted(set([2,3,n//2,n])):
    Y=U[:,:r]; WY=np.einsum('ij,xjk,kl->xil',Y.conj().T,W,Y); tr=np.trace(WY,axis1=1,axis2=2); mu=(abs(WY)**2).sum((1,2));nu=abs(tr)**2;T=mu-nu/r
    err(np.max(abs(F@mu-nu)),'projector_Weyl_duality');ok(np.min(T)>-1e-12,'traceless_Pythagoras');err(T.sum()-n*(r*r-1),'complete_sum'); t=G@Y.conj(); E=np.einsum('xi,xj->xij',t,t.conj())/n;E=E-np.einsum('x,ij->xij',np.trace(E,axis1=1,axis2=2),np.eye(r)/r);flat=E.reshape(n*n,-1)
    lhs=(flat.conj()*(C@flat)).sum().real;rhs=(kd*a)@T/n;err(lhs-rhs,'physical_trace_covariance_vs_fourier');ok(lhs>=(1-rho)/(2*(1+rho))*r*r/n-0.01,'rank_uniform_trace_floor')
    cov=(flat.conj().T@C@flat);ok(np.linalg.eigvalsh(cov).max().real>=lhs/(r*r-1)-1e-10,'real_Hermitian_largest_direction')
    if r<n:ok(abs(lhs-(kd*a)@mu/n)>1e-3,'must_subtract_scalar_direction')
   z=F.conj().T@(np.sqrt(ev)*(F@rgen.normal(size=n*n)));err(np.max(abs(z.imag)),'real_field');z=z.real; H=np.einsum('x,xi,xj->ij',z,G,G.conj())/n;err(np.trace(H).real,'physical_H_traceless'); H0=U.conj().T@H@U;h=np.diag(H0).real
   B1=U[:,0]; Sq=max(2,int(np.ceil(np.sqrt(2*n)))); diff={(i%n,j%n) for i in range(-Sq+1,Sq) for j in range(-Sq+1,Sq)}-{(0,0)};qd=abs(np.einsum('i,xij,j->x',B1.conj(),W,B1))**2
   ok(sum(qd[i*n+j] for i,j in diff)>=Sq**2/n-1-1e-10,'centered_Welch_near_square')
   r0=np.exp(-.4/n);s=np.sqrt(.23/n)
   for Tm in [1,2,7]:
    Ht=sum((np.exp(1j*j*th)[:,None]*H0)*np.exp(-1j*j*th)[None,:] for j in range(Tm))/Tm;err(np.max(abs(np.diag(Ht)-h)),'same_diagonal_all_T')
    for i in [0,n//2,n-1]:
     zz=r0*np.exp(-1j*th[i]);A=np.diag(1/(1-zz*np.exp(1j*th))); dR=1j*zz*A@Ht@np.diag(np.exp(1j*th))@A
     err(abs(dR[i,i]/A[i,i]-1j*r0*h[i]/(1-r0)),'exact_marked_relative_derivative')
     V=expm(1j*s*Ht)@np.diag(np.exp(1j*th));rv=np.linalg.inv(np.eye(n)-zz*V);ratio=((rv.conj().T@rv)[i,i].real)*(1-r0)**2;ok(ratio<=1+1e-10,'every_unitary_old_peak_upper')
     exact=(1-r0)**2/abs(1-r0*np.exp(1j*s*h[i]))**2;form=(1-r0)**2/((1-r0)**2+4*r0*np.sin(s*h[i]/2)**2);err(exact-form,'true_pinched_scalar_nonlinear')
print(json.dumps({'counts':dict(counts),'max_error':errors,'scope':'independent exact finite physical frame, projected Weyl duality and resolved true unitary controls; not nonlinear gap repulsion'},indent=2))
