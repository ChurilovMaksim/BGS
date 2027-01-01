#!/usr/bin/env python3
"""Finite actual rank-one reflector controls for the signed Abel drop; no BGS estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,json,numpy as np
rng=np.random.default_rng(20270101);checks={};errs={}
def ck(x,n):
 if not x: raise AssertionError(n)
 checks[n]=checks.get(n,0)+1

def err(a,b,n,tol):
 e=float(np.max(np.abs(np.asarray(a)-np.asarray(b))));errs[n]=max(errs.get(n,0),e);ck(e<=tol,n)

def cot(z,N):return np.pi/N/np.tan(np.pi*z/N)
def F(z,x,w,N):return cot(np.asarray(z)[...,None]-x,N)@w
for N in (3,7,17,29):
 for mode in ('random','clock','multiplicity'):
  x=np.sort(rng.uniform(0,N,N)) if mode=='random' else (np.arange(N,dtype=float) if mode=='clock' else np.r_[np.zeros(N//2+1),np.arange(N-(N//2+1))+N/2]);om=np.exp(2j*np.pi*x/N);u=np.diag(om)
  for phi in (.31,1.57,4.2,5.9):
   w=rng.dirichlet(np.full(N,.27));v=np.sqrt(w);up=(np.eye(N)+(np.exp(1j*phi)-1)*np.outer(v,v))@u;op=np.linalg.eigvals(up);y=np.angle(op)%(2*np.pi)*N/(2*np.pi)
   h=np.pi/np.tan(phi/2)
   for R in (.23,.70,2.1):
    z=(np.arange(4096)/4096*N)+1j*R;f=F(z,x,np.ones(N),N);fm=F(z,x,N*w,N);fy=F(z,y,np.ones(N),N);der=-(np.pi/N)**2*((1/np.sin(np.pi*(z[:,None]-x)/N)**2)@(N*w))/(fm-h)
    err(fy-f,der,'actual_reflector_q_log_derivative',3e-9)
    D=-(fy-f).imag;ck(np.max(abs(D))<=1/R+1e-10,'current_bound')
    m=np.arange(1,math.ceil(N*max(8/R,2))+1,dtype=float);p=np.exp(2j*np.pi*m[:,None]*x/N).sum(axis=1);q=np.exp(2j*np.pi*m[:,None]*y/N).sum(axis=1);dec=np.exp(-4*np.pi*R*m/N)
    ax=np.sum(dec*abs(p)**2/m)/N;ay=np.sum(dec*abs(q)**2/m)/N
    id2=np.pi*np.sum(dec*abs(q-p)**2/m)/N
    rhs=id2+np.pi*(ax-ay)
    lhs=np.real(np.mean(np.conj(f+1j*np.pi)*(-1j)*(np.log(fm-h)-np.log(-1j*np.pi-h))))
    err(lhs,rhs,'exact_signed_integrated_drift',5e-9)
    err(np.mean(f.imag**2)-np.pi**2,2*np.pi**2/N**2*np.sum(dec*abs(p)**2),'trace_energy_derivative',3e-9)
    k=cot(z[:,None]-x,N);b=-k.imag;ck(np.max(abs(k+1j*np.pi/N)**2/(b+1e-300))<=1/R+1e-10,'centered_cot_variance_kernel')
# Direct mark moment covariance at finite N: positive weights normalized, multiplicity harmless.
for N in (3,9,23):
 for g in (.15,.9,4.):
  x=np.sort(rng.uniform(0,N,N));R=.65;c=cot(1j*R-x,N)+1j*np.pi/N;e=N*rng.dirichlet(np.full(N,g),size=20000);xi=(e-1)@c;var=(N*np.sum(abs(c)**2)-abs(np.sum(c))**2)/(N*g+1)
  ck(abs(np.mean(xi))<=.08*np.sqrt(var),'sample_mark_mean');ck(abs(np.mean(abs(xi)**2)/var-1)<=.12,'sample_conditional_var');ck(np.mean(abs(xi)**4)<=100*(max(var,1e-15))**2,'sample_mark_fourth_moment')
print(json.dumps({'status':'PASS','scope':'actual finite rank-one spectra incl multiplicities; exact periodic Fourier and logarithmic identities, finite normalized marks; not universal/native estimates','checks':checks,'total':sum(checks.values()),'maximum_absolute_errors':errs},sort_keys=True,indent=2))
