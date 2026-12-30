#!/usr/bin/env python3
"""Independent all-band current checks: genuine matrix perturbations, competing normalizations, degenerate bases."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os, json, math
from collections import Counter
from fractions import Fraction as F
import numpy as np
from scipy import linalg as la
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(ok):
    if not ok: raise AssertionError('canonical-current independent check failed')
C=Counter();r=np.random.default_rng(413912)
def haar(n):
    z=r.normal(size=(n,n))+1j*r.normal(size=(n,n))
    q,rr=la.qr(z);return q*np.exp(-1j*np.angle(np.diag(rr)))
def tent(x):return 16*np.maximum(0,1-4*abs(x-1.5))**2
def qvec(S,ms):
    z=la.eigvals(S);return np.mean(z[None,:]**ms[:,None],axis=1)
def diagA(V,A):return np.diag(V.conj().T@A@V).real
def current(U,A,E,roots,ms,w):
    n=len(roots); x=ms/n; Z=roots[None,:]**ms[:,None];a=diagA(E,A);v=np.mean(a*a)
    q=Z.mean(axis=1);qp=1j*x*(Z@a/n);G=x*w; Cg=Z.conj().T@(G[:,None]*Z)/n; KG=la.eigvalsh(Cg)[-1]
    vg=np.sum(G*abs(q)**2); dV=2*np.real(np.sum(w*np.conj(q)*qp));ONE=np.ones(n)
    check(abs(ONE@Cg@ONE/n-vg)<2e-10)
    check(abs(dV+2*np.imag(ONE@Cg@a/n))<3e-10)
    check(dV*dV <= max(0,4*v*vg*(KG-vg))+2e-9)
    check((abs(qp)**2<=x*x*v*(1-abs(q)**2)+2e-10).all())
    H=np.eye(n,dtype='complex128')*0; V=np.eye(n,dtype='complex128')
    for j in range(7):
        H+=V.conj().T@A@V/7;V=V@U
    check(v<=np.trace(H@H).real/n+2e-10)
    H2=Z.conj().T@((x*x*w)[:,None]*Z)/n
    check(np.sum(w*abs(qp)**2)<=la.eigvalsh(H2)[-1]*v+2e-9)
    for L in (2,3,5):
        h=np.arange(1,L);bound=1+2*np.sum(abs((roots[None,:]**h[:,None]).mean(axis=1)))
        kbound=sum(max(G[b:b+L])*bound for b in range(0,len(G),L))
        check(KG<=kbound+2e-10);C['short_frame_bounds_multiple_starts']+=1
    C['real_clock_vector_current_and_deficits']+=len(ms)
    return q,qp,dV
for n in (6,9,13,19):
    V=haar(n); A0=haar(n); y=r.normal(size=n);y-=y.mean();y/=max(abs(y));A=(A0*y)@A0.conj().T; ax,AV=la.eigh(A)
    roots=np.exp(2j*np.pi*(np.arange(n)+.23*np.sin(1.35*np.arange(n)))/n)
    # Force exact multiplicities in half the tests, allowing a truly different orthonormal basis.
    for degen in (False,True):
        z=roots.copy()
        if degen:z[1]=z[0];z[-1]=z[-2]
        U=(V*z)@V.conj().T
        ms=np.arange(n//2+2,2*n+2);x=ms/n
        for w in (tent(x),r.random(len(x))*(ms%3==0),1+(ms%2)):
            q,qp,dv=current(U,A,V,z,ms,w)
            c=((AV*ax)@AV.conj().T)
            eps=3.0e-5
            def prop(t):return (AV*np.exp(1j*t*ax/n))@AV.conj().T@U
            plus,minus=qvec(prop(eps),ms),qvec(prop(-eps),ms)
            check(max(abs((plus-minus)/(2*eps)-qp))<2e-8)
            check(abs((sum(w*abs(plus)**2)-sum(w*abs(minus)**2))/(2*eps)-dv)<2e-7)
            if degen:
                uv=V.copy();uv[:,:2]=uv[:,:2]@haar(2);uv[:,-2:]=uv[:,-2:]@haar(2)
                q2,p2,d2=current(U,A,uv,z,ms,w)
                check(max(abs(q2-q))<1e-12 and max(abs(p2-qp))<1e-12 and abs(d2-dv)<1e-11)
                C['rotated_degenerate_bases_same_current']+=1
            if np.count_nonzero(w)>len(w)//2:continue
            # Symbolic product coefficients: independent of moving eigenvectors or cumulant approximations.
            kmax=4; eye=np.eye(n,dtype='complex128');B=1j*A/n
            step=[np.linalg.matrix_power(B,k)@U/math.factorial(k) for k in range(kmax+1)]
            co=[eye]+[eye*0 for k in range(kmax)];coeff=[]
            for j in range(ms[-1]):
                co=[sum(co[k-a]@step[a] for a in range(k+1)) for k in range(kmax+1)]
                if j+1>=ms[0]:coeff.append([np.trace(vv)/n for vv in co])
            aa=np.array(coeff).T
            angles=np.arange(60)*2*np.pi/60;R=.61
            vals=np.array([qvec(prop(R*np.exp(1j*th)),ms) for th in angles])
            numer=np.fft.fft(vals,axis=0)[:5]/60 / R**np.arange(5)[:,None]
            check(max(abs((numer-aa).ravel()))<4e-10)
            cc=np.array([sum(w * sum(aa[a]*np.conj(aa[k-a]) for a in range(k+1))) for k in range(5)])
            for h in (.014,.033):
                av0=sum(w*abs(q)**2)
                symmetrical=(sum(w*abs(qvec(prop(h),ms))**2)+sum(w*abs(qvec(prop(-h),ms))**2))/2
                check(abs(symmetrical-av0-(cc[2]*h**2+cc[4]*h**4).real)<5e-9)
                C['two_sided_real_energy_quadratic_and_quartic_checks']+=1
            C['noncommutative_Taylor_vs_holomorphic_vector_Cauchy_coefficients']+=5*len(ms)
# Sharp one-clock centered variance deficiency for a two-level model, including regularized endpoint.
for phi in np.linspace(-np.pi,np.pi,101):
    for m in (1,3,5):
        x=m/2; q=np.cos(m*phi);qp=-x*np.sin(m*phi)
        check(abs(qp**2-x*x*(1-q*q))<3e-14)
        check(abs(2*q*qp)**2<=4*x*x*q*q*max(0,1-q*q)+1e-13)
        for h in (.21,1.005):
            a=np.arcsin(np.clip(abs(q),0,1));b=np.arcsin(np.clip(abs(np.cos(m*(phi+h/2))),0,1))
            check(abs(a-b)<=x*h+4e-8)
        C['arcsine_equality_critical_and_saturated_clocks']+=1
# Exact radii and current centering matter: scalar A=I and q=1 counterexample to the raw derivative inequality.
check(abs(1j*1)>math.sqrt(1-abs(1.)**2)); C['uncentered_raw_derivative_countercontrol']=1
# Exact elementary integration: w(b+t)=16(1-4|t|)^2, |t|<=1/4.
def moment(k):
    z=F(0)
    for j in range(k+1):
        if j%2:continue
        for ell in (0,1,2):
            z+=32*math.comb(k,j)*F(3,2)**(k-j)*math.comb(2,ell)*(-4)**ell * F(1,4)**(j+ell+1)/F(j+ell+1)
    return z
check([moment(k) for k in range(3)]==[F(8,3),F(4),F(361,60)]);C['exact_rational_canonical_moments']=3
print(json.dumps(dict(**C,status='PASS',scope='Independent finite frame, endpoint deficit, holomorphic derivatives, symmetric physical-energy, and exact tent tests.'),indent=2,sort_keys=True))
