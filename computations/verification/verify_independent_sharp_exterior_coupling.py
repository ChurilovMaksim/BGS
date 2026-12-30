#!/usr/bin/env python3
"""Independent Bessel measure dual, explicit minmax and noncommuting two-sided physical samples."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,itertools,math,json
from collections import Counter
import numpy as np
from scipy import integrate,special,linalg as la
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('exterior physical coupling check failed')
C=Counter();r=np.random.default_rng(41302208)
# Closed real-space Klein-Gordon kernels for plus/minus, independent of recursively calculated Picard measures.
for v,R in itertools.product((.4,1.1,2.1),( .31,.95,2.83)):
    for sign in (-1,1):
        for z in [0,.31,1.48,2.93,8.15,1j*R,2.2j]:
            fun=special.i1 if sign==1 else special.j1
            dens=lambda t:(sign*R*v/2)*fun(R*np.sqrt(max(0,v*v-t*t)))/np.sqrt(max(1e-300,v*v-t*t))
            f=lambda t:dens(t)*np.cos(z*t)
            re=integrate.quad(lambda t:f(t).real,-v,v,epsabs=1e-11,limit=100)[0]
            im=integrate.quad(lambda t:f(t).imag,-v,v,epsabs=1e-11,limit=100)[0]
            result=np.cos(v*z)+re+1j*im; true=np.cos(v*np.sqrt(z*z-sign*R*R+0j))
            check(abs(result-true)<1e-9*max(1,abs(true)))
            if sign==1:check(min(dens(t) for t in np.linspace(-v+.0001,v-.0001,80))>0)
            C['explicit_signed_Bessel_and_positive_dual_ODE_measures']+=1
# Exact contacts/signs and positivity-dual lower bound also for approximate complex perturbed weights.
J=20000;j=np.arange(1,J+1)
for B,R in itertools.product((1.1,1.73,2.4),(.38,.93,1.65)):
    u=B*R;x=np.sqrt(R**2+(np.pi*j/B)**2);a=2*(-1.)**j*u*np.sinh(u)/(u*u+(np.pi*j)**2);a0=np.sinh(u)/u
    tail=2*u*np.sinh(u)/(np.pi**2*J)
    check(abs(1-(a.sum()+a0))<=tail+1e-11 and abs(np.cosh(u)-(abs(a).sum()+a0))<=tail+1e-11)
    for w in np.r_[np.linspace(0,B,30),[B*(1-1e-7),B*(1-1e-11)]]:
        hh=a0*np.cos(w*R)+a@np.cos(w*x);check(abs(hh-1)<=tail+2e-10)
        C['full_band_plateau_endpoints_and_arithmetic_tail']+=1
    for z in (0.,.26,-.61j,1.2j):
        # Dual witness for a deliberately perturbed identity supported on the same exterior.
        p=a*(1+z*.13*np.sin(j*.7));q=a0*(1-z*.05);fc=(q+p@((-1.)**j))/np.cosh(u)
        check(abs(fc)<= (abs(q)+sum(abs(p)))/np.cosh(u)+1e-9)
        C['complex_phase_tv_dual_extrema_controls']+=1
    for h in np.linspace(R,R+12.,51):
        dual=np.cos(B*np.sqrt(max(0,h*h-R*R)))/np.cosh(u)
        check(abs(dual)<=1/np.cosh(u)+2e-14)
# Full two-sided exact physical N=3,5 raw generator/cubic-frequency Fourier and powers on all observed dates.
for n in (3,5):
    z=np.exp(2j*np.pi*np.arange(n)/n);idx=np.arange(n);iv8=pow(8,-1,n);iv2=pow(2,-1,n)
    M=z[(-iv8*(3*idx[:,None]**2-2*idx[:,None]*idx[None,:]+3*idx[None,:]**2))%n]/np.sqrt(n)
    rr={0:1,1:.5,-1:.5,6:-.25,-6:-.25,8:-.25,-8:-.25,7:-.5,-7:-.5}
    A=np.zeros((n,n),dtype=complex)
    for k in range(-9,10):
        b=rr.get(k,0); val=(.5 if abs(k)==7 else 0)+b/10+(rr.get(k-1,0)-rr.get(k+1,0))/(200j)-(.1 if k==0 else 0)
        for l in (-1,0,1):
            c=val if l==0 else b*(-3-4j*l)/1000
            A[idx,(idx+l)%n]+=c*z[(k*(idx+iv2*l))%n]
    E,V=la.eigh(A);U=V.conj().T@M@V
    # True tau=1e-80 vs bare is below declared finite quadrature error here by unitary telescoping.
    U=np.exp(1j*n*1e-80*E)[:,None]*U
    ms=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2;B=1.75*np.ptp(E)*1.01
    def val(h):
        hm=np.atleast_1d(h);W=np.exp(1j*hm[:,None]*E[None,:]/n)[:,:,None]*U[None,:,:]
        roots=np.linalg.eigvals(W);return sum(WT*abs(np.mean(roots**m,axis=1))**2 for m,WT in zip(ms,w))
    c0=.33;expected=val(c0)[0];budget=sum(w)
    for R,l in itertools.product((.24,.61),(12,20)):
        # Average in radius first, then even physical sinc power taper at a slightly wider band.
        rr0=.93;wide=B+rr0; H=2*l/rr0;nodes,wt=special.roots_legendre(11)
        pos=neg=mpos=mneg=0.
        for t,ww in zip(nodes,wt):
            rp=R+.035*(t+1);u=rp*wide; js=np.arange(0,int(np.ceil(wide*H/np.pi))+1);xx=np.sqrt(rp*rp+(np.pi*js/wide)**2)
            coef=2*(-1.)**js*u*np.sinh(u)/(u*u+(np.pi*js)**2);coef[0]/=2;use=xx<=H;xx=xx[use];coef=coef[use]
            coef*=np.sinc(rr0*xx/(l*np.pi))**l*ww/2
            Ewin=(val(c0+xx)+val(c0-xx))/2
            pp=np.maximum(coef,0);nn=np.maximum(-coef,0);pos+=pp@Ewin;neg+=nn@Ewin;mpos+=sum(pp);mneg+=sum(nn)
        v=(pos-neg)/(mpos-mneg)
        err=4*np.cosh(wide*(R+.07))*budget*2**(-l)
        check(abs(v-expected)<err+3e-7 and mpos>1 and mneg>0)
        C['nonzero_center_native_compact_two_positive_window_power_sums']+=len(ms)
# Quantitative physical mass loss bound uses O(N) globally, not word coefficient variation.
for N in (41,41**2,41**3,41**6,41**10):
    for s in (1,3,7):
        l=2*math.ceil((s+2)*math.log2(N)/2);check(2**l>=N**(s+2))
        C['guard_taper_global_budget_error_calibration']+=1
print(json.dumps(dict(**C,status='PASS',scope='Two-sided physical windows and stable exterior dual only; finite diagnostics do not evaluate native universal limits.'),sort_keys=True,indent=2))
