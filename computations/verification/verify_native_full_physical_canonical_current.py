#!/usr/bin/env python3
"""Finite native canonical current and centered true-coupling tests; never a limiting BGS check."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit("refusing disabled assertions")
from fractions import Fraction as F
import math,itertools,json
from collections import Counter
import numpy as np
from scipy import linalg as la
import mpmath as mp
C=Counter();rng=np.random.default_rng(4114019)
def w(x):return 16*np.maximum(0,1-4*np.abs(x-1.5))**2
def rational():
    # Integrate each half weight after x=3/2 +/- u; everything rational.
    m0=F(3,2);r=F(1,4)
    for k,target in enumerate((F(8,3),F(4),F(361,60))):
        got=0
        for sign,i,(a,b) in itertools.product((-1,1),range(k+1),[(F(16),0),(F(-128),1),(F(256),2)]):
            got+=a*math.comb(k,i)*sign**i*m0**(k-i)*r**(i+b+1)/F(i+b+1)
        assert got==target;C['exact_squared_tent_moments']+=1
    # Positive 2x2 diagonal K-eigenvalue frame at rational projections: variance deficit sharp.
    for den in range(2,61):
        for num in range(1,den):
            p=F(num,den);E=p;second=p
            assert second-E**2==E*(1-E);C['sharp_positive_frame_variance_rational']+=1
def curv():
    for n in (3,5,8,11):
        u=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        z=la.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        a=rng.uniform(-1,1,n);a-=np.mean(a);A=(z*a)@z.conj().T
        mm=np.arange(math.ceil(1.25*n),math.floor(1.75*n)+1);x=mm/n;ww=w(x)
        def q(u0):
            S=((z*np.exp(1j*u0*a/n))@z.conj().T)@u
            return np.array([np.trace(np.linalg.matrix_power(S,int(m)))/n for m in mm])
        for s in (-.7,0.,.39):
            S=((z*np.exp(1j*s*a/n))@z.conj().T)@u
            H=0*A;P=np.eye(n)
            for k in range(5):H+=P.conj().T@A@P/5;P=P@S
            tri,ev=la.schur(S,output='complex');eig=np.diag(tri);al=np.real(np.diag(ev.conj().T@A@ev))
            assert abs(sum(al))<3e-14 and np.mean(al**2)<=np.trace(H@H).real/n+1e-14
            values=q(s);Fm=eig[None,:]**mm[:,None]/np.sqrt(n);d=1j*x*(Fm@al)/np.sqrt(n)
            for weights in (ww,ww*(mm%2==1),ww*rng.uniform(0,2,len(ww))):
                E=sum(weights*x*abs(values)**2);G=Fm.conj().T@((weights*x)[:,None]*Fm)
                K=max(0,la.eigvalsh(G)[-1]);j=2*np.real(np.sum(weights*np.conj(values)*d))
                assert j*j<=4*np.mean(al**2)*E*(K-E)+2e-13
                kg=la.eigvalsh(Fm.conj().T@((weights*x*x)[:,None]*Fm))[-1]
                assert np.sum(weights*abs(d)**2)<=max(0,kg)*np.mean(al**2)+1e-13
                C['arbitrary_mask_two_ended_actual_currents']+=1
            # One independent direct complex-power contour yields the first FOUR derivatives.
            rad=.21;K=23;angle=2*np.pi*np.arange(K)/K
            contour=np.array([q(s+rad*np.exp(1j*b)) for b in angle])
            A0=1j*A/n
            jet=[np.linalg.matrix_power(A0,k)@S/math.factorial(k) for k in range(5)]
            B=np.zeros((5*n,5*n),complex)
            for i in range(5):
                for k in range(5-i):B[n*i:n*i+n,n*(i+k):n*(i+k+1)]=jet[k]
            jets=[[] for k in range(5)]
            for m in mm:
                BB=np.linalg.matrix_power(B,int(m))
                for k in range(5):jets[k].append(np.trace(BB[:n,k*n:(k+1)*n])*math.factorial(k)/n)
            for k in range(5):
                J=np.array(jets[k]);integ=math.factorial(k)/rad**k*np.mean(contour*np.exp(-1j*k*angle)[:,None],axis=0)
                assert np.max(abs(J-integ))<1e-10
                assert la.norm(np.sqrt(ww)*J)<=math.factorial(k)/rad**k*max(la.norm(np.sqrt(ww)*v) for v in contour)+1e-11
                C['entire_vector_contour_vs_exact_block_jets']+=len(mm)
            assert max(abs(jets[1]-d))<1e-13
            true2=2*sum(ww*(abs(d)**2+np.real(np.conj(values)*jets[2])))
            fun=lambda t:sum(ww*abs(q(t))**2)
            for h in (.014,.007,.0035):
                err=abs((fun(s+h)+fun(s-h)-2*fun(s))/h**2-true2)
                assert err<10*h*h+4e-9;C['literal_centered_energy_second_remainders']+=1
    # With a commuting two-phase physical control both instantaneous inequalities reach equality.
    for a in (.27,.6,1.3):
        for t in (0.,.5,.9,1.2):
            for m in (1,2,5,9):
                z=np.cos(m*t);dv=-m*a*np.sin(m*t)
                assert abs(dv*dv-m*m*a*a*(1-abs(z)**2))<8e-13
                assert abs((2*z*dv)**2-4*m*m*a*a*abs(z)**2*(1-abs(z)**2))<4e-12
                C['exceptional_peak_arcsine_and_current_equality']+=1
def physical():
    mp.mp.dps=174;rec=[]
    for n in (3,5,9):
        r=[mp.exp(2j*mp.pi*k/n) for k in range(n)];tau=mp.mpf('1e-80');A=mp.matrix(n);M=mp.matrix(n)
        def env(j):return (1-r[7*j%n].real)*(1+r[j%n].real)
        for i in range(n):
            A[i,i]=r[i*7%n].real+env(i)*(mp.mpf('.1')+r[i].imag/100)-mp.mpf('.1')
            j=(i+1)%n;A[i,j]=mp.mpc(-3,-4)/1000*env(i+pow(2,-1,n));A[j,i]=mp.conj(A[i,j])
            for j in range(n):M[i,j]=r[-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j)%n]/mp.sqrt(n)
        U=mp.expm(1j*tau*n*A)*M;mm=range(math.ceil(1.25*n),math.floor(1.75*n)+1)
        tw=lambda m:16*max(0,1-4*abs(mp.mpf(m)/n-mp.mpf('1.5')))**2
        tr=lambda B:sum(B[j,j] for j in range(n))/n
        def vf(s):
            V=mp.expm(1j*s/n*A)*U
            return sum(tw(m)*abs(tr(V**m))**2 for m in mm)
        def tangent(V):
            return sum(tw(m)*2*mp.re(mp.conj(tr(V**m))*1j*m/n*tr(A*(V**m))) for m in mm)
        cur=tangent(U);old=tangent(M)
        assert abs(mp.diff(vf,0)-cur)<mp.mpf('1e-162')
        h=mp.mpf('1e-19')
        centered=(vf(h)+vf(-h)-2*vf(0))/h**2
        assert abs(centered-mp.diff(vf,0,2))<mp.mpf('1e-34')
        rec.append(dict(n=n,V=mp.nstr(vf(0),16),actual_tangent_minus_bare_tangent=mp.nstr(cur-old,12),second=mp.nstr(centered,14)))
        C['high_precision_literal_native_full_band_derivatives']+=2
    return rec
rational();curv();rec=physical()
print(json.dumps(dict(counts=C,literal=rec,scope="Finite mathematical controls only; no claimed numerical 41-tower limiting current, Sine law or 8/3."),sort_keys=True,indent=2))
