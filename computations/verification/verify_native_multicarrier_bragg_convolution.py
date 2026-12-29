"""Finite numerical controls of the literal spectral multi-carrier criterion.

Only analytic identities and explicitly synthetic arrays are checked.
No numerical claim about the Heisenberg traces of the fixed map is made.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json
from math import pi, sqrt
from fractions import Fraction
import numpy as np


def data(points,K,q):
    N=len(points)
    gap=np.diff(np.r_[points,points[0]+N])
    H=sum(abs(gap-1))/(2*N)
    j=np.arange(-K,K+1)
    weights=np.exp(2j*pi*q*points)
    coeff=np.exp(2j*pi*np.outer(j,points)/N)
    # Exact analytic integration of the step field using the stable sinc form.
    intervals=(gap/N)[None,:]*np.exp(1j*pi*np.outer(j,gap)/N)*np.sinc(np.outer(j,gap)/N)
    S=np.sum(intervals*coeff*weights[None,:],axis=1)
    A=np.sum(coeff*weights[None,:],axis=1)/N
    g=np.exp(1j*pi*j/N)*np.sinc(j/N)*A
    TV=sum(abs(np.roll(weights,-1)-weights))
    assert TV <= 4*pi*abs(q)*N*H+2e-10
    assert np.max(abs(g-S)) <= 2*H+2e-11
    E=4*H*sqrt(2*K+1)+4*pi*abs(q)*H*sqrt(2*K)+min(sqrt(12*pi*abs(q)*N*H/K),2*sqrt(2)*abs(q)*N*H/sqrt(K))
    tail=max(0.,1-np.vdot(S,S).real)
    assert np.vdot(S,S).real <= 1+2e-10
    assert sqrt(tail+np.vdot(A-S,A-S).real) <= E+2e-7
    assert abs(np.linalg.norm(A)-1) <= E+2e-10
    return A,S,E,H


def test_arrays():
    rng=np.random.default_rng(20261229)
    samples=checks=0
    worst=0.
    for N in (17,31,41,97,163,257):
        for k in (2,3,min(7,N//4),N//4):
            for kind in range(7):
                if kind==0: u=(np.arange(N)+0.137)%N
                elif kind==1: u=(np.arange(N)+0.137+0.001*np.sin(np.arange(N)))%N
                elif kind==2: u=(np.arange(N)+0.901+0.13*np.cos(np.arange(N)*2*pi/N))%N
                elif kind==3: u=rng.uniform(0,N,size=N)
                elif kind==4: u=np.floor(rng.uniform(0,N,size=N))
                elif kind==5: u=(np.arange(N)+rng.uniform(-0.49,0.49,size=N))%N
                else:
                    # Explicit seam hole and repeated labels.
                    u=np.arange(N,dtype=float); u[0]=0.1; u[1:4]=u[0]
                    u=(u+N-.25)%N
                u.sort()
                results={q:data(u,k,q) for q in range(-4,5)}
                samples+=1
                for q,r in [(-2,1),(1,1),(1,2),(-2,-2),(0,3),(3,-3)]:
                    A,_,E,_=results[q]; B,_,F,_=results[r]; C,_,G,_=results[q+r]
                    err=np.max(abs(np.convolve(A,B)-np.pad(C,(k,k))))
                    bound=E+F+E*F+G
                    assert err<=bound+2e-9
                    if bound>1e-10:worst=max(worst,err/bound)
                    checks+=1
                for q in (1,2,4):
                    A,_,E,_=results[q]
                    exact=np.zeros(4*k+1,dtype=complex);exact[2*k]=1
                    assert np.max(abs(np.convolve(A,np.conjugate(A[::-1]))-exact))<=2*E+E*E+2e-9
                    checks+=1
    return samples,checks,worst


def threshold():
    # One cluster with M~N^(2/3). Removed geometry computed by the closed sum,
    # inserted points are distinct with diameter tending to zero.
    result=[]
    for N in (1001,10001,100001,1000001,10000001):
        M=int(N**(2/3));K=M;start=N//3
        j=np.r_[np.arange(-K,-K//2),np.arange((K+1)//2,K+1)]
        x=2*pi*j/N
        removed=np.exp(1j*x*start)*(-np.expm1(1j*x*M))/(-np.expm1(1j*x))
        # M inserted points at i*eta/(M+1). Center q=1; omitted clock sum is zero.
        eta=1/N; y=2*pi*(1+j/N)*eta/(M+1)
        inserted=np.exp(1j*y)*(-np.expm1(1j*y*M))/(-np.expm1(1j*y))
        energy=np.sum(abs((inserted-removed)/N)**2)
        assert energy>0.4
        if N>1000000: assert 0.9<energy<1.1
        H=Fraction(M,N)
        # Exact model gaps: a single hole M, the rest zero positive excess.
        assert H*N==M
        result.append([N,M,float(energy)])
    return result


if __name__=="__main__":
    a,b,w=test_arrays()
    print(json.dumps({"arrays":a,"carrier_convolution_autocorrelation_tests":b,
                      "max_convolution_bound_ratio":w,"threshold_terminal_window":threshold(),
                      "scope":"synthetic finite spectral arrays only"},indent=2))
