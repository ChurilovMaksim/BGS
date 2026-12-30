#!/usr/bin/env python3
"""Finite Blaschke Fourier/phase, periodization, and full occupation interfaces.
These are bounded numerical identities, not an actual Heisenberg-limit test.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import pi, exp
from random import Random
import json,sys
import numpy as np


def phase(theta,r,x):
    z=r*np.exp(2j*pi*(np.asarray(x)[...,None]+theta))
    return len(theta)*np.asarray(x)-np.angle(1-z).sum(axis=-1)/pi


def pfield(theta,r,x):
    return ((1-r*r)/np.abs(1-r*np.exp(2j*pi*(np.asarray(x)[...,None]+theta)))**2).sum(axis=-1)


def fvalue(theta,r,x,shift,nu):
    n=len(theta)
    x=np.asarray(x)
    return np.exp(2j*pi*sum(k/n*phase(theta,r,x+s/n) for s,k in zip(shift,nu)))


def periodic_and_correlation():
    rng=Random(625); T=8192;grid=np.arange(T)/T; frequencies=np.fft.fftfreq(T,d=1/T)
    spectra=correlation=rounding=quadrature=0; maxerr=0.
    glx,glw=np.polynomial.legendre.leggauss(64)
    for n in (3,5,7,11,17):
        for trial in range(2):
            theta=np.array([rng.randrange(101)/101 for j in range(n)])
            for a in (.37,1.1,2.4):
                r=exp(-a/n)
                spectra+=1
                for shifts,nu in [([0],[n]),([0,.31,-.27],[1,-3,4]),([-.4,.7],[2*n+1,-n]),([.63],[0])]:
                    F=fvalue(theta,r,grid,shifts,nu)
                    coef=np.fft.fft(F)/T; prob=np.abs(coef)**2
                    assert abs(prob.sum()-1)<2e-12
                    assert np.max(np.abs(fvalue(theta,r,grid[:50]+1,shifts,nu)-F[:50]))<5e-12
                    rounding+=1
                    # Signed Fourier mean equals actual total winding.
                    assert abs((frequencies*prob).sum()-sum(nu))<1e-8
                    for t in (-1.24,-.19,0.,.42,1.31,2.19):
                        spectral=np.sum(prob*np.exp(2j*pi*t*frequencies/n))
                        direct=np.mean(fvalue(theta,r,grid+t/n,shifts,nu)*F.conjugate())
                        err=abs(spectral-direct);maxerr=max(maxerr,err)
                        assert err<2e-10
                        correlation+=1
                    # independent phase-derivative quadrature at a few origins
                    for x in (.023,.372,.97):
                        for t in (-.81,.47,1.9):
                            # split short integration intervals uniformly and integrate 64-point Gauss each.
                            width=max(1,int(abs(t)/(.12*a))+1)
                            dm=0.
                            for s,k in zip(shifts,nu):
                                integ=0.
                                for idx in range(width):
                                    u0=t*idx/width;u1=t*(idx+1)/width
                                    u=(u0+u1)/2+(u1-u0)*glx/2
                                    integ+=(u1-u0)/2*np.sum(glw*pfield(theta,r,x+(s+u)/n))/n
                                dm+=k/n*integ
                            val=np.exp(2j*pi*dm)
                            target=fvalue(theta,r,x+t/n,shifts,nu)*fvalue(theta,r,x,shifts,nu).conjugate()
                            assert abs(val-target)<2e-10
                            quadrature+=1
    return spectra,correlation,rounding,quadrature,maxerr


def periodization_semigroup():
    cases=semigroup=0
    for n in (3,7,13,21):
        for a in (.2,.5,1.1,3.):
            r=exp(-a/n)
            ell=np.arange(-12000,12001,dtype=float)*n
            for y in np.linspace(-n/2,n/2,13):
                val=np.sum(2*a/(a*a+4*pi*pi*(y+ell)**2))
                exact=(1-r*r)/(n*abs(1-r*np.exp(2j*pi*y/n))**2)
                # Explicit positive missing-tail majorant; |ell*n+y| >= n(|ell|-1/2).
                tail=4*a/(4*pi*pi*n*n*(12000-.5))
                assert val-1e-12<=exact<=val+tail+1e-12
                cases+=1
            T=4096;x=np.arange(T)/T
            def kern(z):
                rr=exp(-z/n)
                return (1-rr*rr)/np.abs(1-rr*np.exp(2j*pi*x))**2
            for b in (.8,2.2):
                conv=np.fft.ifft(np.fft.fft(kern(a))*np.fft.fft(kern(b))).real/T
                assert np.max(np.abs(conv-kern(a+b)))<1e-10
                semigroup+=1
    return cases,semigroup


def ordinary_degree_shape():
    T=8192;x=np.arange(T)/T;freq=np.fft.fftfreq(T,d=1/T);cases=diag=share=0
    for n in (3,5,7,9,13):
        for theta in (np.arange(n)/n+.01*np.sin(np.arange(n)), np.arange(n)/n):
            uj=np.exp(2j*pi*theta)
            for a in (.51,1.3,2.5):
                r=exp(-a/n);B=np.exp(2j*pi*phase(theta,r,x));prob=np.abs(np.fft.fft(B)/T)**2
                assert sum(prob[freq<0])<1e-20
                assert abs(sum(prob*freq)-n)<1e-9
                q=r*r;rat=q*uj[:,None]*uj[None,:].conjugate()
                expected=1+2*np.sum(rat/(1-rat)).real/n**2
                assert abs(np.sum(prob*(freq/n)**2)-expected)<1e-10
                # Independent finite Cauchy Gram kernel occupation diagonal.
                G=1/(1-rat.conjugate())
                # A_{j,i}=r^j u_i^j, Gram entry conj(u_i)u_l.
                inv=np.linalg.inv(G)
                for j in range(5*n):
                    row=r**j*uj**j
                    actual=(row@inv@row.conjugate()).real
                    tail=prob[freq>j].sum()
                    assert abs(actual-tail)<2e-9
                    diag+=1
                assert abs(sum(prob[freq>=0]*freq[freq>=0])-n)<1e-9
                # finite mean-defect identity for observations of arbitrary cutoff
                for M in (.2,1.1,3.8,9.):
                    y=freq[freq>=0]/n;w=prob[freq>=0]
                    assert abs(np.sum(w*np.maximum(y-M,0))-(np.sum(w*y)-np.sum(w*np.minimum(y,M))))<1e-11
                    share+=1
                cases+=1
    return cases,diag,share


def main():
    if '--negative' in sys.argv:
        # Unrounded gamma=1/2 at odd degree N=3 is not periodic.
        theta=np.array([0.,.2,.7]);r=.9
        a=np.exp(2j*pi*.5*phase(theta,r,.1));b=np.exp(2j*pi*.5*phase(theta,r,1.1))
        assert abs(a-b)<1e-12, 'deliberately omitted integer winding rounding'
    s,c,r,q,e=periodic_and_correlation();p,sg=periodization_semigroup();o,d,m=ordinary_degree_shape()
    print(json.dumps({"spectra":s,"fractional_correlation_checks":c,"rounded_winding_checks":r,"independent_phase_derivative_quadratures":q,"max_correlation_error":e,"cauchy_periodization_checks":p,"semigroup_checks":sg,"ordinary_degree_mean_variance_checks":o,"schur_projection_diagonal_checks":d,"mean_defect_checks":m,"status":"PASS"},sort_keys=True))

if __name__=='__main__': main()
