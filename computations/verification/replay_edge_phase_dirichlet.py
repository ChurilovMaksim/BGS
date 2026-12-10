#!/usr/bin/env python3
"""The Fourier phase-commutator multiplier and its jump law, synthetic controls only."""
import cmath
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import math
import mpmath as mp
import numpy as np


def ck(x,m):
    if not x:raise ArithmeticError(m)


def c(j):return {0:Q(1),1:Q(3,20),2:Q(1,20)}.get(abs(j),0)
def vv(k):return sum((k-abs(j))*c(j) for j in range(1-k,k))
def cov(a,b):return sum((a-abs(j))*c(b+j) for j in range(1-a,a))
def dd(t,n):return 2*vv(min(t,n))-2*cov(min(t,n),max(t,n))


def run():
    N=179; x=np.arange(N)/N; diff=x[:,None]-x[None,:]
    S=1+.3*np.cos(2*np.pi*diff)+.1*np.cos(4*np.pi*diff)
    mixed=[]
    for T in (1,2,7,13,31):
        K=np.abs(sum(np.exp(2j*np.pi*j*diff) for j in range(T)))**2
        for ell in (0,1,2,5,11):
            a={j:complex((5*j+1)%7-3,(9*j+2)%11-5)/(1+abs(j)) for j in range(-ell,ell+1)}
            f=sum(z*np.exp(2j*np.pi*j*x) for j,z in a.items())
            lhs=np.sum(abs(f[:,None]-f[None,:])**2*K*S)/N**2
            rhs=sum(abs(z)**2*float(dd(T,abs(j))) for j,z in a.items() if j)
            mixed.append(abs(lhs-rhs))
            ck(mixed[-1]<3e-13,'complex positive reference double sum vs time covariance')
    for a in range(1,33):
        for b in range(1,33):
            ck(2*vv(a)-2*cov(a,b)==dd(a,b)==dd(b,a) and dd(a,b)>0,'exact saturation/symmetry multiplier')
    # The independent white example f(theta)=(1+i)theta+(2+i)1_[0,1/3)+e(2theta),
    # jumps 1 and -(2+i) (sum squared 6). Use infinite rational-progression tails,
    # not a finite Fourier cutoff which could falsely flatten the logarithm.
    mp.mp.dps=35;pi=mp.pi
    def wh(w):
        a,b=mp.mpc(1),mp.mpc(2,1)
        return a-b*mp.exp(-2j*pi*(w%3)/3)
    def energy(T):
        e=0
        for n in range(1,T+1):
            for u in (-n,n):
                z=wh(u)/(2j*pi*u)+int(u==2)
                e+=2*n*abs(z)**2
        for sign in (-1,1):
            for r in range(3):
                n=T+1+(r-(T+1))%3
                e+=2*T*abs(wh(sign*n))**2/(4*pi**2)*mp.zeta(2,mp.mpf(n)/3)/9
        return float(e)
    vals=[(n,energy(n)) for n in (16,64,256,1024,4096)]
    slopes=[(b[1]-a[1])/math.log(b[0]/a[0]) for a,b in zip(vals,vals[1:])]
    ck(abs(slopes[-1]-6/math.pi**2)<1e-5,'complex multiple-jump logarithmic coefficient')
    # Classical finite-part check, same literal scalar Fourier integrals as in the proof, not a Floquet sample.
    sh=lambda j:mp.mpf(c(j).numerator)/c(j).denominator if c(j) else mp.mpf('0')
    v=mp.mpf('1.4')
    def eta(T,w):
        def cf(k):return sum(sh(j)*max(T-abs(k-j),0) for j in (-2,-1,0,1,2))
        return cf(0)*w*(1-w)-sum(2*cf(j)*(mp.sinpi(j*w)/(pi*j))**2 for j in range(1,T+2))
    def C(r):
        def b(u):
            # stable use the exact finite trigonometric identity for S(u)-v.
            csc=(mp.mpf(1)/3+(pi*u)**2/15+2*(pi*u)**4/189) if abs(u)<mp.mpf('1e-5') else 1/mp.sinpi(u)**2-1/(pi*u)**2
            return -mp.mpf('.6')-mp.mpf('.8')*mp.cospi(u)**2+v*csc
        return mp.quad(lambda u:min(u,r)*b(u),[0,r,.5])-2*v*r/pi**2
    constant=[]
    for T in (64,256,1024):
        r=mp.mpf(3)/16;y=T*r;t=2*pi*y
        G=y*(1-2*mp.si(t)/pi)+(1-mp.cos(t)+mp.euler+mp.log(t)-mp.ci(t))/pi**2
        err=eta(T,r)-v*G-C(r);constant.append([T,float(err)])
    ck(abs(constant[-1][1])<4e-7,'sublog finite part reference arithmetic')
    return dict(status='PASS',scope='reference Dirichlet form and Fourier kernels, NOT physical asymptotic verification',
                exact_time_covariance_cases=32**2,complex_angular_polynomials=len(mixed),max_mixed_grid_error=float(max(mixed)),
                two_jump_reference_rows=vals,two_jump_slopes=slopes,limiting_coefficient=6/math.pi**2,
                smooth_spectrum_boundary_finite_part_errors=constant,
                sha256_script=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
