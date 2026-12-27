#!/usr/bin/env python3
"""Finite synthetic controls for sharp exact-prefix bounded-occupancy comparator.
Targets are deterministic synthetic small traces, NOT actual native traces.
"""
if not __debug__:
    raise RuntimeError("Assertions required; disable -O/-OO and PYTHONOPTIMIZE.")
import numpy as np
from math import pi
import json

def replay(N,d,q):
    k=N//d
    assert d*k==N and 2*q<d
    j=np.arange(1,q+1)
    h=np.arange(d);t=2*pi*h/d
    B=np.mean(np.exp(1j*pi*np.outer(j,np.arange(k))/N),axis=1)
    target=0.07*N**(-.75)*np.exp(1j*j*.739)
    zeta=target/B
    A=zeta/(1j*j)
    e=np.exp(1j*np.outer(j,t))
    u=np.zeros(q,complex)
    for it in range(100):
        shift=2*np.real(np.conj(e).T@u)
        G=np.mean(e*(np.exp(1j*np.outer(j,shift))-1),axis=1)/(1j*j)
        v=A-(G-u)
        if np.linalg.norm(v-u,1)<1e-16:
            u=v;break
        u=v
    shift=2*np.real(np.conj(e).T@u)
    actual=np.mean(e*np.exp(1j*np.outer(j,shift)),axis=1)*B
    assert np.max(np.abs(actual-target))<2e-14
    assert abs(np.sum(shift))<1e-13
    phases=(t[:,None]+shift[:,None]+pi*np.arange(k)[None,:]/N)%(2*pi)
    bins=np.floor(phases.ravel()*N/(2*pi)).astype(int)
    binmax=np.max(np.bincount(bins,minlength=N))
    sortedp=np.sort(phases.ravel())
    assert np.min(np.diff(np.r_[sortedp,sortedp[0]+2*pi]))>0 and binmax<=3
    # Geometric factor evaluated analytically; no assumption of d-periodicity after shifts.
    def p(m):
        assert np.all(m>0) and np.all(m<2*N)
        b=np.sin(pi*m/(2*d))/np.sin(pi*m/(2*N))
        centers=np.sum(np.exp(1j*np.outer(m,t+shift)),axis=1)
        return b*centers
    m=np.arange(1,(N+3)//4); P=np.sum(abs(p(m))**2/m)
    md=p(np.array([d]))[0]
    assert abs(md)>=.6*N and P>=abs(md)**2/d
    # Literal Fejer consequence for bounded occupancy yields universal constant
    # C_N=<=3, so test the stronger exact finite mass against the loose bound.
    assert np.sum(abs(p(m))**2)<=12*N*N
    mm=np.arange((5*N+3)//4,(7*N)//4+1)
    w=16*np.maximum(0,1-4*np.abs(mm/N-1.5))**2
    V=np.sum(w*abs(p(mm))**2)/N**2
    assert V<=10*d*d/N
    # Negative control: replacing pure rigid cell shifts by a merged cluster
    # destroys the occupancy assumption.
    merged=(t[:,None]+np.zeros((d,k)))%(2*pi)
    c=np.bincount(np.floor(merged.ravel()*N/(2*pi)).astype(int),minlength=N)
    assert c.max()>=k
    return dict(N=N,d=d,q=q,max_planck_bin=int(binmax),
                relative_d=float(abs(md)/N),prefix_scaled=float(P*d/N**2),
                normalized_canonical=float(V),normalized_prefix_error=float(np.max(abs(actual-target))))
if __name__=="__main__":
    print(json.dumps([replay(41**2,41,7),replay(41**3,41,10)],indent=2))
