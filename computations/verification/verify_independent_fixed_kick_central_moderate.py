#!/usr/bin/env python3
"""Independent central coherent-charge tests: paired reciprocal flags, short angular frame, AW and Gibbs curvature."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from scipy import linalg as la, special
import os,json
from collections import Counter
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('independent moderate-deviation check failed')
C=Counter();r=np.random.default_rng(4130201)
for n in (11,23,41):
  d=np.linspace(-1,1,n);B=np.diag(d);V=la.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0]
  # Dispersed, exactly vanishing short traces contrasted with a fully coincident bad angular frame below.
  Q=V@np.diag(np.exp(2j*np.pi*np.arange(n)/n))@V.conj().T
  for s,xi in ((.1,.2),(.56,-.1),(.21,1.31)):
   for L in (3,5,7):
    m0=2*n; ms=np.arange(m0-L//2,m0+(L+1)//2)
    T=5;H=np.zeros((n,n),dtype=complex);U0=np.eye(n)
    for j in range(T): H=H+U0.conj().T@B@U0/T;U0=U0@Q
    lam=la.eigvalsh(H)[::-1];frozen=[];realroots=[]
    for sign in (-1,1):
      z=sign*s+1j*xi; W=np.diag(np.exp(z*d/m0))@Q
      eig=la.eigvals(W);score=m0*np.log(abs(eig))/s;sv=np.sort(score)[::-1]
      target=lam if sign==1 else -lam[::-1]
      # Direct simultaneous partial-sum dominance with an explicit norm error, then call-function integral.
      err=4*s/m0+2*T*la.norm(W-Q,2)
      check(np.max((np.cumsum(sv)-np.cumsum(target))/np.arange(1,n+1))<err+2e-10)
      for c in np.linspace(-1.3,1.3,39):
        check(sum(np.maximum(sv-c,0))<=sum(np.maximum(target+err-c,0))+1e-8)
        C['whole_flag_stoploss_levels']+=1
      check(sum(np.exp(2*s*sv))<=np.exp(2*s*err)*sum(np.exp(2*s*target))+1e-8)
      v=eig/abs(eig);a=abs(eig)**m0;F=np.array([v**m for m in ms])/np.sqrt(n)
      G=F@F.conj().T;off=2*sum(abs(np.mean(v**h)) for h in range(1,L))
      check(la.norm(G,2)<=1+off+1e-10)
      approx=(F@a)/np.sqrt(n);check(sum(abs(approx)**2)<=(1+off)*np.mean(a*a)+1e-9)
      direct=[]
      for j,m in enumerate(ms):
        A=np.diag(np.exp(z*d/m))@Q; true=np.trace(np.linalg.matrix_power(A,int(m)))/n
        fix=np.trace(np.linalg.matrix_power(W,int(m)))/n
        # Exact denominator-only and radial freezing, not replacing the observed power m by m0.
        eps=abs(1/m-1/m0)*abs(z)*np.exp(abs(s)/min(m,m0))*m*np.exp(abs(s)*m/min(m,m0))
        check(abs(true-fix)<=eps+3e-12)
        rad=(abs(m/m0-1)*abs(s))*np.exp(max(1,m/m0)*abs(s))
        check(abs(fix-approx[j])<=rad+3e-12)
        direct.append(true);C['separate_nonnormal_clock_and_radius_freezes']+=1
      frozen.append(approx);realroots.append(np.array(direct))
    Wp=np.diag(np.exp((s+1j*xi)*d/m0))@Q;Wm=np.diag(np.exp((-s+1j*xi)*d/m0))@Q
    check(la.norm(Wm@Wp.conj().T-np.eye(n),2)<1e-11)
    check(sum(abs(frozen[0]*frozen[1]))<=la.norm(frozen[0])*la.norm(frozen[1])+1e-11)
    for md,val in zip(ms,np.conj(realroots[0])*realroots[1]):
       D=np.diag(np.exp((s+1j*xi)*d/md))@Q
       # Product equals trace of the adjoint-like similarity on both shores; verify (including xi signs) by direct inverse trace.
       expect=np.trace(np.linalg.matrix_power(D,int(md)))*np.trace(np.linalg.matrix_power(la.inv(D),int(md)))/n**2
       check(abs(val-expect)<2e-11);C['true_paired_reciprocal_trace_and_frame_bounds']+=1
    bad=np.ones((L,n))/np.sqrt(n);check(abs(la.norm(bad@bad.T,2)-L)<1e-10)
# Exact discrete torus positive-frame lifting for a nonseparable two-copy smooth array and scalar Jensen in an eigenbasis.
for n in (5,7,9):
    j=np.arange(n);v=np.exp(-np.pi*np.minimum(j,n-j)**2/n);v=v/la.norm(v)
    frame=np.array([np.roll(v,k)*np.exp(2j*np.pi*j*l/n) for k in range(n) for l in range(n)])
    check(la.norm(frame.conj().T@frame-n*np.eye(n))<1e-10)
    dates=np.arange(n*n)
    # Use one factor at a time to form the two-copy conjugated frame.
    V=np.array([np.kron(a,b.conj()) for a in frame for b in frame]);dim=n*n
    a=np.sin(2*np.pi*(dates//n)/n)+.2*np.cos(2*np.pi*(dates%n)/n)
    f=(a[:,None]-a[None,:]+.11*a[:,None]*a[None,:]).ravel()
    H=(V.conj().T*f)@V/dim; spec=la.eigvalsh(H)
    for s in (-2.5,-.4,.15,1.7):
        check(np.mean(np.exp(s*spec))<=np.mean(np.exp(s*f))+2e-11)
        C['full_conjugate_two_copy_AW_Jensen_ranks']+=dim
# Nonreversible three-state Gibbs input: exact modest-T mgf and doubled pressure vs the factor-two L² cost.
P=np.array([[.15,.72,.13],[.12,.24,.64],[.61,.14,.25]])
wt=la.eig(P.T)[1][:,np.argmin(abs(la.eigvals(P.T)-1))].real;wt/=wt.sum()
g=np.array([-.91,.54,1.02]);g-=wt@g
def press(t):return np.log(max(abs(la.eigvals(P*np.exp(t*g)[None,:]))))
def variance():
    z=la.solve(np.eye(3)-P+np.ones((3,1))*wt,P@g)
    return wt@(g*g+2*g*z)
var=variance();check(var>0)
for T in (8,21,51,129):
   for t in (-.11,-.03,.005,.052,.13):
       tilted=P*np.exp(t*g)[None,:];mg=(wt*np.exp(t*g))@np.linalg.matrix_power(tilted,T-1)@np.ones(3)
       check(abs(np.log(mg)-T*press(t))<=2*abs(t)+1e-9)
       psi=press(t)+press(-t);psi2=press(2*t)+press(-2*t)
       check(abs(psi-var*t*t)<3.2*t**4+1e-13)
       check(abs(psi2/2-2*var*t*t)<27*t**4+1e-13)
       C['nonreversible_Gibbs_prefactor_and_paired_pressure_curvature']+=1
print(json.dumps(dict(**C,status='PASS',scope='Finite transfer, frame and pressure tests only; no native moving-window limit inferred.'),sort_keys=True,indent=2))
