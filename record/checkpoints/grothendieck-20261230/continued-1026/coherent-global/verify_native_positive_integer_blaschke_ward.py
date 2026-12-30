#!/usr/bin/env python3
"""Finite cubic Fourier moments, integer Blaschke products, Schur diagonal
occupation moments, harmonic conditioning and actual high-precision pin checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import math,json
import numpy as np
import mpmath as mp
from fractions import Fraction as Q
rng=np.random.default_rng(411211)

def Bvals(theta,a,N,x,shifts=(0,),d=(1,)):
    r=np.exp(-a/N);F=np.ones(len(x),complex);X=np.zeros(len(x))
    for s,k in zip(shifts,d):
        if k==0:continue
        z=np.exp(2j*np.pi*(x+s/N));u=np.exp(2j*np.pi*theta)
        V=np.prod((z[:,None]-r*u[None,:].conj())/(1-r*z[:,None]*u[None,:]),axis=1)
        F*=V**k;X+=k*np.sum((1-r*r)/np.abs(1-r*z[:,None]*u[None,:])**2,axis=1)/N
    return F,X

def moments_and_clock():
    cases=clock=harmonic=defect=integer=polar=0;worst=0.
    L=16384;x=np.arange(L)/L;k=np.fft.fftfreq(L)*L
    for N in (3,5,8,11):
        for a in (.5,1.2,2.7):
            for i in range(5):
                theta=np.arange(N)/N if i==0 else rng.random(N)
                B,X=Bvals(theta,a,N,x);b0=np.prod(-np.exp(-a/N)*np.exp(-2j*np.pi*theta));R=np.exp(-a)
                assert np.max(abs(abs(B)-1))<2e-11
                g=np.abs(B-b0)**2/(1-R**2)
                cubic_clk=(1+4*R*R+R**4)/(1-R*R)**2
                err=abs(np.mean(X**3)-cubic_clk-np.mean((X-g)**2*(X+2*g)));worst=max(worst,err)
                assert err<1e-8 and np.mean(X**3)>=cubic_clk-1e-9;defect+=1
                assert abs(np.mean(X**2)-np.mean(g**2)-np.mean((X-g)**2))<1e-10
                for l in range(1,8):
                    assert abs(np.mean(B**l)-b0**l)<1e-9
                    assert abs(np.mean(X*B**l))<1e-9
                    assert abs(np.mean((X-g)*B**l))<1e-9
                    harmonic+=1
                if i==0:
                    assert abs(np.mean(X**3)-cubic_clk)<1e-9;clock+=1
                for ds in ((1,0,0),(1,2,1),(3,2,4)):
                    F,Z=Bvals(theta,a,N,x,(-.27,.41,.88),ds)
                    q=abs(np.fft.fft(F)/L)**2
                    assert q[k<0].sum()<1e-24
                    kn=k[k>=0];prob=q[k>=0]
                    for m in (1,2,3):
                        spec=np.sum((kn/N)**m*prob);phys=np.mean(Z**m)
                        assert abs(spec-phys)<1e-7*max(1,phys)
                        cases+=1
                    # K_{ll} = tail(k>l), exact finite truncated sum relation.
                    K=np.cumsum(prob[::-1])[::-1][1:];l=np.arange(len(K));h2=np.sum(l*l*K)/N**3
                    rhs=np.mean(Z**3)/3-np.mean(Z**2)/(2*N)+np.mean(Z)/(6*N*N)
                    assert abs(h2-rhs)<1e-7*max(1,rhs)
                    integer+=1
                # Nonnegative integer third moment polarization with fixed shifts.
                vals={}
                for ds in product((0,1),repeat=3):
                    _,Z=Bvals(theta,a,N,x,(-.27,.41,.88),ds);vals[ds]=np.mean(Z**3)
                Xs=[Bvals(theta,a,N,x,(s,),(1,))[1] for s in (-.27,.41,.88)]
                diff=sum((-1)**(3-sum(ds))*v for ds,v in vals.items())
                assert abs(diff-6*np.mean(Xs[0]*Xs[1]*Xs[2]))<1e-7*max(1,abs(diff));polar+=1
    return cases,clock,harmonic,defect,integer,polar,worst

def rational_kernels():
    checks=polar=0
    for k in range(1000):
        assert 6*sum(i*i for i in range(k))==k*(k-1)*(2*k-1);checks+=1
    for _ in range(500):
        x,y,z=[Q(int(rng.integers(-15,16)),int(rng.integers(1,8))) for _ in range(3)]
        assert (x+y+z)**3-(x+y)**3-(x+z)**3-(y+z)**3+x**3+y**3+z**3==6*x*y*z
        assert x**3-y**3-3*y*y*(x-y)==(x-y)**2*(x+2*y);polar+=1
    return checks,polar

def positive_halfplane():
    cases=0;b=.31
    for _ in range(300):
        y=rng.uniform(-50,50);z=rng.uniform(-2,2)+1j*rng.uniform(0,2)
        F=(z+y-1j*b)/(z+y+1j*b)*(y+1j*b)/(y-1j*b)
        assert abs(F)<=1+1e-12
        assert abs(F-1-2j*b*z/((z+y+1j*b)*(y-1j*b)))<1e-12
        t=z.real;x=np.linspace(0,t,10001);integr=np.trapezoid(b/np.pi/(b*b+(x+y)**2),x)
        L=(t+y-1j*b)/(t+y+1j*b)*(y+1j*b)/(y-1j*b)
        assert abs(L-np.exp(2j*np.pi*integr))<1e-6;cases+=1
    return cases

def native_actual():
    mp.mp.dps=112;tol=mp.mpf('1e-92');checks=0
    for N in (3,5):
        A=mp.matrix(N);M=mp.matrix(N);tau=mp.mpf('1e-80');ii=mp.j;pi=mp.pi
        def f(q):return (1-mp.cos(14*pi*q))*(1+mp.cos(2*pi*q))
        for j in range(N):
            q=mp.mpf(j)/N
            A[j,j]=mp.cos(14*pi*q)+f(q)/10+f(q)*mp.sin(2*pi*q)/100-mp.mpf('.1')
            for ell in (-1,1):A[j,(j+ell)%N]=f(q+mp.mpf(ell)/(2*N)+mp.mpf('.5'))*(-3-4*ii*ell)/1000
            for k in range(N):M[j,k]=mp.exp(2*pi*ii*((-pow(8,-1,N)*(3*j*j-2*j*k+3*k*k))%N)/N)/mp.sqrt(N)
        U=mp.expm(ii*tau*N*A)*M;assert mp.norm(U-M)>tau and mp.norm(U.H*U-mp.eye(N))<tol
        u=mp.eig(U,left=False,right=False);assert len(u)==N
        assert max(abs(abs(v)-1) for v in u)<tol
        a=mp.mpf(4);r=mp.exp(-a/N);R=mp.exp(-a);b0=mp.fprod(-r*mp.conj(v) for v in u)
        # Analytic periodic functions here allow very fast equispaced quadrature.
        Q=512;cube=mp.mpf(0);gap=mp.mpf(0);weighted=mp.mpf(0)
        for j in range(Q):
            z=mp.exp(2*pi*ii*j/Q)
            B=mp.fprod((z-r*mp.conj(v))/(1-r*v*z) for v in u)
            X=mp.fsum((1-r*r)/abs(1-r*v*z)**2 for v in u)/N
            g=abs(B-b0)**2/(1-R*R)
            cube+=X**3/Q;gap+=(X-g)**2*(X+2*g)/Q;weighted+=(X-g)*g*g/Q
        clk=(1+4*R*R+R**4)/(1-R*R)**2
        assert abs(cube-clk-gap)<tol and abs(weighted)<tol and cube>=clk-tol
        # Full combined split-join series at finite precision, truncating only
        # after geometrically tiny tails at the stated width.
        K=360;p=[mp.mpc(N)]+[mp.fsum(v**m for v in u) for m in range(1,K+1)]
        diag=mp.fsum(r**(2*m)*N*(abs(p[m])**2-m) for m in range(1,K+1))
        split=mp.fsum(r**(2*m)*mp.re(mp.conj(p[m])*mp.fsum(p[k]*p[m-k] for k in range(1,m))) for m in range(1,K+1))
        # Tail bound at |p_m|≤N, ≤ const_N ∑_{m>K}(1+m)r^{2m}.
        z=r*r;tail=(N**3+N)*(z**(K+1))*((K+2)/(1-z)+z/(1-z)**2)
        assert tail<tol
        assert abs((diag+split)/N**3-((cube-1)/6-r*r/(N*N*(1-r*r)**2)))<tol
        checks+=1
    return checks

if __name__=='__main__':
    a,b,c,d,e,f,g=moments_and_clock();h,i=rational_kernels();j=positive_halfplane();k=native_actual()
    print(json.dumps({'status':'PASS','positive_integer_fourier_moments':a,'clock_saturation_cases':b,'harmonic_conditional_moment_cases':c,'cubic_conditional_defect_cases':d,'schur_squared_position_moments':e,'mixed_cubic_polarizations':f,'max_cubic_defect_error':g,'exact_integer_squares':h,'exact_rational_polarizations':i,'halfplane_factor_bounds':j,'literal_pin_high_precision_cubic_ward_checks':k,'scope':'finite algebra and high-precision actual pin; no limit evaluation'},indent=2,sort_keys=True))
