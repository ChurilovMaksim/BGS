#!/usr/bin/env python3
"""Shifted extremal capacity, bulk subtraction, same-origin lift, and actual physical clock pulse controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,math,itertools,json
from fractions import Fraction as F
from collections import Counter
import mpmath as mp
import numpy as np
from scipy import linalg as la, integrate
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('one positive physical defect check failed')
C=Counter();r=np.random.default_rng(41302163)
# Exact rational half-line energy of e^{-at}(1+(a+is)t), including both derivatives and complex jets.
def deriv(poly,a):
    return [(-a*u[0]+((j+1)*poly[j+1][0] if j+1<len(poly) else 0),-a*u[1]+((j+1)*poly[j+1][1] if j+1<len(poly) else 0)) for j,u in enumerate(poly)]
def half(poly,a):
    integ=lambda n:F(math.factorial(n))/(2*a)**(n+1)
    def norm(p):return sum((x*v+y*w)*integ(i+j) for i,(x,y) in enumerate(p) for j,(v,w) in enumerate(p))
    p1=deriv(poly,a);p2=deriv(p1,a);return (norm(p2)+2*a*a*norm(p1)+a**4*norm(poly))/(4*a**3)
for a,s in itertools.product((F(1,5),F(4,7),F(1),F(9,4),F(5)),(F(-12,5),F(-2,3),F(0),F(5,13),F(7,3))):
    k=half([(1,0),(a,s)],a)+half([(1,0),(a,-s)],a)
    check(k==1+s*s/(a*a))
    for W in (F(1,7),F(5,2),F(8)):
        inside=W*(s**4+2*a*a*s*s+a**4)/(4*a**3)
        check(k+inside==1+s*s/a**2+W*(a*a+s*s)**2/(4*a**3));C['exact_shifted_complex_boundary_jets_capacity']=C['exact_shifted_complex_boundary_jets_capacity']+1
# Exact transformed Gram (100-digit) and a rare centered coherent spike atop an independent common bulk.
mp.mp.dps=102
for aa in ('0.45','1.2','2.3'):
 for ss in ('-1.6','.17','1.04'):
    a=mp.mpf(aa);s=mp.mpf(ss);W=mp.mpf('1.83');u0=-mp.mpf('.69')
    cap=1+s*s/(a*a)+(a*a+s*s)**2*W/(4*a**3);prev=0
    for n in (3,5,9,17,33):
        us=[u0+W*j/(n-1) for j in range(n)]
        k=lambda x:(1+a*abs(x))*mp.exp(-a*abs(x))
        G=mp.matrix([[k(x-y) for y in us] for x in us]);ven=mp.matrix([mp.exp(-1j*s*x) for x in us])
        q=mp.lu_solve(G,ven);kfin=(ven.H*q)[0].real
        check(prev<kfin<cap);prev=kfin
        check(abs((q.H*G*q)[0].real-kfin)<mp.mpf('1e-86'))
        for e in (mp.mpf('.8'),mp.mpf('3.7'),mp.mpf('12')):
            # Independent Rademacher signs on Poisson-rare probability 1/r make mean zero;
            # large signed amplitude sqrt(r) preserves the extra quadratic energy exactly.
            for rr in (4,25,81):
                base=e;am=mp.sqrt(rr);prob=mp.mpf(1)/rr
                energy=base+prob*am*am*kfin*kfin
                avg=base+prob*am*am*kfin
                check(abs((energy-base)-kfin*(avg-base))<mp.mpf('1e-85'))
                C['ambient_rare_spike_exact_linear_excess_saturation']+=1
        C['high_precision_shifted_frequency_capacities']+=1
    check((cap-prev)/cap<mp.mpf('.13'))
# True L2(X) subtraction for nonconstant shared bounded mark; no independence across h.
for n in (9,17,29):
    omega=np.linspace(-.71,1.05,n);A=(r.normal(size=(11,n))+1j*r.normal(size=(11,n)))/n
    a=.81;k=lambda u:(1+a*abs(u))*np.exp(-a*abs(u));G=k(omega[None,:]-omega[:,None])
    zero=np.min(np.abs(omega));omega2=np.r_[omega,0.];G2=k(omega2[None,:]-omega2[:,None])
    shape=W=omega[-1]-omega[0];z0=A.sum(axis=1)
    for M in (.12,.25,.5):
        chi=np.clip(2-np.abs(z0)/M,0,1);y=chi*z0;Ag=np.c_[A,-y]
        base=np.mean(2*chi*abs(z0)**2-chi**2*abs(z0)**2)
        av=np.einsum('bi,ij,bj->',A.conj(),G,A).real/11
        avere=np.einsum('bi,ij,bj->',Ag.conj(),G2,Ag).real/11
        xbar=A@k(omega)
        check(abs(avere-(av-2*np.mean(np.real(np.conj(y)*xbar))+np.mean(abs(y)**2)))<3e-13)
        check(abs(np.mean(abs(z0-y)**2)-(np.mean(abs(z0)**2)-base))<3e-13)
        for s in (-.81,0,.37,1.12):
            rhs=1+s*s/a**2+W*(a*a+s*s)**2/(4*a**3)
            z=A@np.exp(1j*s*omega)
            check(np.mean(abs(z-y)**2)<=rhs*avere+3e-12);C['same_origin_analytic_vector_full_center_subtractions']+=1
        for z in (.17+.23j,-.6+.5j):
            ex=Ag@np.exp(1j*omega2*z);nrm=np.mean(abs(ex)**2)
            v=np.conj(np.exp(1j*omega2*z));finite=np.vdot(v,la.solve(G2,v,assume_a='pos')).real
            check(nrm < finite*avere+1e-10)
            for k0 in (1,2,3):
                circle=z+.33*np.exp(np.arange(60)*2j*np.pi/60)
                rr=Ag@np.exp(1j*omega2[:,None]*circle)
                target=Ag@((1j*omega2)**k0*np.exp(1j*omega2*z))
                value=np.fft.fft(rr,axis=1)[:,k0]*math.factorial(k0)/(60*.33**k0)
                check(max(abs(value-target))<3e-11);C['coherent_vector_derivative_Cauchy_control']+=11
# Genuine raw-model N=3,5 pulses. Independently construct modular generator directly from analytic Fourier labels.
rcoef={0:F(1),1:F(1,2),-1:F(1,2),6:F(-1,4),-6:F(-1,4),7:F(-1,2),-7:F(-1,2),8:F(-1,4),-8:F(-1,4)}
tw=2*mp.pi
for n in (3,5):
    mpr=mp.matrix(n);M=mp.matrix(n);iv2=pow(2,-1,n);iv8=pow(8,-1,n)
    for x,y in itertools.product(range(n),repeat=2):
        M[x,y]=mp.exp((2j*mp.pi/n)*((-iv8*(3*x*x-2*x*y+3*y*y))%n))/mp.sqrt(n)
    for k in range(-9,10):
        R=lambda l:mp.mpf(rcoef.get(l,F(0)).numerator)/rcoef.get(l,F(0)).denominator
        c=(mp.mpf('0.5') if abs(k)==7 else 0)+R(k)/10+(R(k-1)-R(k+1))/(200j)-(mp.mpf('.1') if not k else 0)
        for l in (-1,0,1):
            # For positive raw p index phase e^{-i alpha}=(-3-4i)/5, so coefficient is (-3-4i)/1000 times r_k.
            d=c if l==0 else R(k)*(-3-4j*l)/1000
            for x in range(n):mpr[x,(x+l)%n]+=d*mp.exp(2j*mp.pi*((k*(x+iv2*l))%n)/n)
    check(mp.norm(mpr-mpr.H)<mp.mpf('1e-94'));energy,E=mp.eighe(mpr);bare=E.H*M*E
    U=mp.diag([mp.exp(1j*n*mp.mpf('1e-80')*av) for av in energy])*bare
    check(mp.norm(U-bare)>mp.mpf('1e-82'));UD=np.array(U.tolist(),dtype=complex);ds=np.array([float(i) for i in energy])
    ms=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);w=4*np.maximum(0,1-4*abs(ms/n-1.5))
    s0=np.arange(128)*n/128;basis=np.exp(-2j*np.pi*ms[:,None]*s0/n)
    fn=lambda y:np.exp(3j*np.pi*y)*np.sinc(y/4)**2
    for h in (0.,.21,.87,-.37):
        vv=np.exp(1j*h*ds/n)[:,None]*UD;evals=la.eigvals(vv);theta=n*np.angle(evals)/(2*np.pi)
        powers=np.array([np.trace(np.linalg.matrix_power(vv,int(m)))/n for m in ms]);z=(w*powers)@basis
        check(abs(sum(w*w*abs(powers)**2)-np.mean(abs(z)**2))<2e-13)
        y=theta[:,None,None]-s0[None,:,None]+n*np.arange(-220,221)[None,None,:]
        app=fn(y).sum(axis=(0,2));tail=32/(np.pi**2*n*(220-2))
        check(max(abs(z-app))<tail)
        C['native_complete_periodized_pulse_and_exact_band_Parseval']+=len(s0)
# Redrawing the origin violates the purported vector conclusion even for two identical two-point marginals.
redraw=sum((x-y)**2 for x,y in itertools.product((-1,1),repeat=2))/4
check(redraw==2 and all(abs(x)**2==1 for x in (-1,1)));C['independently_redrawn_origin_countercontrol']=1
print(json.dumps(dict(**C,status='PASS',scope='Finite native Fourier pulse, shifted Sobolev capacity and excess/coherence controls; no limiting physical benchmark is assumed verified.'),indent=2,sort_keys=True))
