#!/usr/bin/env python3
"""Finite checks for the exact-prefix clustered W6 information barrier.

The spectral-density fixture is synthetic. It checks the constructive finite
moment equations and Fejér bounds; it does not enumerate native W6 monodromies
or replace the proof's previously audited exact native realization mechanism.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
from math import pi, log, ceil

def kernel(H,z):
    # stable periodic distance and sine quotient, including exactly diagonal
    z=(z+pi)%(2*pi)-pi
    out=np.full(z.shape,H+1.,dtype=float)
    nz=np.abs(z)>1e-14
    out[nz]=(np.sin(.5*(H+1)*z[nz])/np.sin(.5*z[nz]))**2/(H+1)
    return out

def test(N,q,K):
    Q=q+K; m=np.arange(1,Q)
    t=np.zeros(Q-1,dtype=complex)
    t[:q-1]=.16*np.exp(.88*(m[:q-1]-q)+.7j*m[:q-1]**2)
    J=4*Q; M=2*(J+Q)+1
    a=2*pi*np.arange(M)/M
    trig=np.exp(-1j*m[:,None]*a)
    # A strictly positive representing density, including a nonprescribed
    # high Fourier mode to exercise the exact grid no-alias condition.
    f0=1+2*np.real(np.sum(t[:,None]*(1-m[:,None]/(J+1))*trig,axis=0))
    f0+=.06*(1-(Q+1)/(J+1))*np.cos((Q+1)*a+.1)
    f=f0+2*np.real(np.sum(t[:,None]*(m[:,None]/(J+1))*trig,axis=0))
    assert np.min(f)>.4
    mass=f/M
    assert abs(np.sum(mass)-1)<1e-13
    assert np.max(np.abs(trig.conj()@mass-t))<2e-13
    n=np.floor(N*mass).astype(np.int64)
    frac=N*mass-n
    n[np.argsort(-frac)[:N-int(np.sum(n))]]+=1
    assert np.sum(n)==N and np.max(np.abs(n-N*mass))<=1+1e-12
    # Choose the tiny common displacement so the specified determinant phase
    # is exact, with the lift preserved during correction.
    desired=.713
    omega=(desired-n@a+pi)%(2*pi)-pi
    center=a+omega/N
    w=n/N
    # A larger tiny internal width than required allows a resolvable double-
    # precision finite stress check. The theorem uses width <=N^-10.
    delta=min(1e-10,1e-3/(N*M))
    # Mean of e^(im*zeta) over symmetric equally spaced offsets, obtained by
    # the normalized Dirichlet ratio. It is well-conditioned at tiny spacing.
    step=2*delta/np.maximum(n-1,1)
    def internal(mm):
        xx=mm[:,None]*step/2
        # sinc(n*x/pi)/sinc(x/pi); n=1 also gives exactly one
        return np.sinc(n[None,:]*xx/pi)/np.sinc(xx/pi)
    internal_m=internal(m)
    y0=center.copy()
    def fval(y):
        z=(np.exp(1j*m[:,None]*y)*internal_m)@w/m
        out=np.empty(1+2*len(m)); out[0]=y@w
        out[1::2]=z.real;out[2::2]=z.imag
        return out
    def jac(y):
        z=np.exp(1j*m[:,None]*y)*internal_m*w[None,:]*1j
        out=np.empty((1+2*len(m),M));out[0]=w
        out[1::2]=z.real;out[2::2]=z.imag
        return out
    target=fval(y0); target[1::2]=t.real/m;target[2::2]=t.imag/m
    B=jac(y0)
    S=B@B.T
    eig=np.linalg.eigvalsh(S)
    assert eig[0]>0
    R=B.T@np.linalg.inv(S)
    u=np.zeros(len(target))
    history=[]
    for _ in range(25):
        resid=target-fval(y0+R@u)
        history.append(np.linalg.norm(resid))
        if history[-1]<2e-14:break
        u+=resid
    assert history[-1]<1e-12
    y=y0+R@u
    err=target-fval(y)
    assert np.max(np.abs(err[1::2]*m+1j*err[2::2]*m))<2e-12
    assert abs((n@y-desired+pi)%(2*pi)-pi)<2e-7
    spacing=float(np.min(np.r_[np.diff(y),y[0]+2*pi-y[-1]]))
    assert spacing>pi/M and np.min(n)>=2
    # The exact Fejér identity in the structural-angle convention.
    ms=np.arange(1,2*M+1)
    p=np.exp(1j*ms[:,None]*y)@n
    lhs=N*N+2*np.sum((1-ms/(2*M+1))*np.abs(p)**2)
    dist=y[:,None]-y[None,:]
    rhs=np.sum(n[:,None]*n[None,:]*kernel(2*M,dist))
    assert abs(lhs-rhs)<2e-11*rhs and lhs>=2*N*N
    actual=(np.exp(1j*ms[:,None]*y)*internal(ms))@n
    E=np.sum(np.exp(-2*ms/N)*np.abs(actual)**2/ms**2)
    # This is only a positive lower subtotal, not the entire Planck energy.
    E_scaled=E*M*M/N**2
    assert E_scaled>.05
    # Genuine canonical *subband* centred at 1.5N, all w bounded below.
    H=N//12;b=3*N//2
    mat=kernel(H,dist)
    gram=n[:,None]*n[None,:]*mat*np.cos(b*dist)
    diag=(H+1)*float(n@n)
    off_bound=float(np.sum(np.abs(gram-np.diag(np.diag(gram)))))
    C=float(np.sum(gram))/N**2
    assert C>0 and off_bound<diag
    # (This checks the collapsed-center Fejér identity, plus its tiny-split
    # perturbation estimate; no giant block of all frequencies is allocated.)
    split_error_bound=N*(b+H)*delta
    assert split_error_bound*np.sqrt(2*H+1) < .001*np.sqrt(diag)
    print("N,q,M",N,q,M,"Gram scale",f"{M*eig[0]:.4f}",
          "moment residual",f"{history[-1]:.3g}","E_lower_scaled",f"{E_scaled:.4f}",
          "canonical_lower_scaled",f"{C*M/N:.5f}","offdiag/diag",f"{off_bound/diag:.4g}")
    return history[-1]

def main():
    for N,q in ((41**2,4),(41**3,8),(41**4,12)):
        test(N,q,3)
    # False shortcut: using q quadrature nodes and then changing only q angles
    # cannot generally solve the (2q-1)-dimensional real exact moment system.
    assert 4<2*4-1
    # Grid alias trap at equality rather than strict oversampling.
    for M in (9,17):
        z=2*pi*np.arange(M)/M
        assert abs(np.mean(np.exp(1j*M*z))-1)<1e-13
    # Point-mass spectra show why an a priori local arc mass bound is needed
    # in the universal upper proof; raw unitarity alone is far weaker.
    N=20
    assert np.sum(np.full(4,N**2))>N**2
    print("PASS: positive/grid-exact weights, integer rounding, determinant-preserving exact-center correction, Fejer lower orders, alias countercheck.")

if __name__=="__main__":
    main()
