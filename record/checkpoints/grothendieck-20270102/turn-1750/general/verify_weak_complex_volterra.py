#!/usr/bin/env python3
"""Complex accretive Volterra, phase regularization, and finite angular kernel."""
import json
import numpy as np
rng=np.random.default_rng(20270102)
counts={}; maxerr={}
def adj(x): return x.conj().T
def hs(x): return np.linalg.norm(x,'fro')
def upper(k,x,y,tol=4e-8):
    counts[k]=counts.get(k,0)+1; maxerr[k]=max(maxerr.get(k,0),float(np.max(np.asarray(x)-np.asarray(y))))
    if np.any(np.asarray(x)>np.asarray(y)+tol*np.maximum(1,np.abs(y))): raise RuntimeError((k,x,y))
def eq(k,x,y,tol=4e-8):
    counts[k]=counts.get(k,0)+1
    maxerr[k]=max(maxerr.get(k,0),float(np.max(np.abs(np.asarray(x)-np.asarray(y)))))
    if not np.allclose(x,y,atol=tol,rtol=tol): raise RuntimeError((k,maxerr[k]))
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
for n in range(2,7):
  I=np.eye(n)
  for T in range(1,7):
    for w in [.8+.2j, .7-1.6j,.1+1.4j]:
      As=[]; Vs=[]; roots=[]; Cs=[]; P=I.copy().astype(complex); r=120.
      for j in range(T):
        J=haar(n); c=rng.random(n);c[0]=0.;c[-1]=1.
        Bv=-np.expm1(-w*c/r); av=np.abs(Bv); vv=np.full(n,w/abs(w),dtype=complex); nz=av>0; vv[nz]=Bv[nz]/av[nz]
        A=J@np.diag(av)@adj(J); V=J@np.diag(vv)@adj(J); B=J@np.diag(Bv)@adj(J)
        As.append(A); roots.append(J@np.diag(np.sqrt(av))@adj(J)); Vs.append(V); Cs.append(J@np.diag(c)@adj(J))
        eq("factorization",V@A,B); upper("polar_acc",w.real/(2*abs(w)),np.linalg.eigvalsh((V+adj(V))/2).min())
        P=(I-B)@P
      R=np.concatenate(roots,axis=1); L=np.zeros((n*T,n*T),complex); Vbig=np.zeros_like(L); AA=np.zeros_like(L)
      for j in range(T):
        Vbig[j*n:(j+1)*n,j*n:(j+1)*n]=Vs[j]; AA[j*n:(j+1)*n,j*n:(j+1)*n]=As[j]
        for k in range(j): L[j*n:(j+1)*n,k*n:(k+1)*n]=roots[j]@roots[k]
      G=np.linalg.inv(adj(Vbig)+L)
      eq("complex_accretivity_identity",L+adj(L),adj(R)@R-AA)
      upper("complex_accretivity_lower",w.real/(4*abs(w)),np.linalg.eigvalsh((adj(Vbig)+Vbig+L+adj(L))/2).min())
      upper("complex_inverse_cap",np.linalg.norm(G,2),4*abs(w)/w.real)
      eq("complex_product",P,I-R@G@adj(R))
      eq("complex_remainder",P-I+sum(Vs[j]@As[j] for j in range(T)),R@G@L@Vbig@adj(R))
      eq("complex_remainder_alt",R@(Vbig-G)@adj(R),R@G@L@Vbig@adj(R))
# Pure phase regularization finite exact trace/Schur estimates on arbitrary U
from scipy.linalg import schur
for n in range(2,11):
  U=haar(n); J=haar(n); c=rng.random(n); r=c.sum(); t=1.6
  M=J@np.diag(np.exp(1j*t*c/r))@adj(J)@U
  for s in [.01,.1,.4]:
    D=J@np.diag(np.exp(-s*c/r))@adj(J); K=D@M
    T,Q=schur(K,output='complex'); lam=np.diag(T)
    V=Q@np.diag(lam/np.abs(lam))@adj(Q)
    for m in [n,2*n]:
      Km=np.linalg.matrix_power(K,m); Mm=np.linalg.matrix_power(M,m); Vm=np.linalg.matrix_power(V,m)
      upper("trace_telescope",np.linalg.svd(Km-Mm,compute_uv=False).sum(),m*s)
      upper("HS_telescope",hs(Km-Mm)**2,2*m*s)
      upper("Schur_energy",hs(Km)**2-np.sum(abs(lam)**(2*m)),4*s*n)
      upper("pure_phase_rounding",hs(Mm-Vm)**2,64*s*n)
# Uniform angular kernel on dense sampled microscopic/mesoscopic angles.
for N in [16,64,256,1024]:
  b=np.concatenate([np.linspace(0,40/N,1000),np.linspace(40/N,np.pi,1000)]) if 40/N<np.pi else np.linspace(0,np.pi,1000)
  kernel=np.mean(abs(1-np.exp(1j*np.arange(N,2*N+1)[:,None]*b[None,:]))**2,axis=0)
  upper("kernel_lower",.05*np.minimum(1,N*N*b*b),kernel)
print(json.dumps({"checks":counts,"maxerr":maxerr},indent=2))
