#!/usr/bin/env python3
"""Finite exact interpolation and numerical constrained near-native completion fixtures.
Does not simulate the actual asymptotic native spectrum or prove its BGS limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import combinations
import numpy as np


def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sample(t):return F(1-t*t,1+t*t),F(2*t,1+t*t)
def column(z,L):
    p=(F(1),F(0));out=[F(1)]
    for _ in range(L):p=mul(p,z);out.extend(p)
    return out

def det(A):
    A=[list(row) for row in A];n=len(A);out=F(1)
    for i in range(n):
        p=next((j for j in range(i,n) if A[j][i]),None)
        if p is None:return F(0)
        if p!=i:A[i],A[p]=A[p],A[i];out=-out
        v=A[i][i];out*=v
        for j in range(i+1,n):
            c=A[j][i]/v
            for k in range(i+1,n):A[j][k]-=c*A[i][k]
    return out

def exact_vandermonde():
    points=[sample(k) for k in range(-4,7)];assert len(set(points))==len(points);c=0
    for L in (1,2,3):
        for ix in combinations(range(len(points)),2*L+1):
            assert det(list(zip(*(column(points[j],L) for j in ix))))!=0;c+=1
    assert det([[1,1,1],[0,0,1],[1,1,0]])==0 # duplicate angle columns fail
    return c


def wgt(t):return 16*np.maximum(0,1-4*np.abs(t-1.5))**2

def energy(theta):
    n=len(theta);ans=0.
    for m in range(5*n//4,7*n//4+1,128):
        ks=np.arange(m,min(m+128,7*n//4+1));ans+=np.sum(wgt(ks/n)*abs(np.exp(1j*ks[:,None]*theta).mean(axis=1))**2)
    return ans


def fit(theta0,theta,L):
    k=np.arange(1,L+1);E=np.exp(-1j*k[:,None]*theta0);base=np.exp(1j*k[:,None]*theta0);target=np.exp(1j*k[:,None]*theta).mean(axis=1)
    u=np.zeros(L,complex)
    for _ in range(100):
        b=2*(u@E).real;phi=b-b.mean()
        err=(target-(base*np.exp(1j*k[:,None]*phi)).mean(axis=1))/(1j*k)
        u=u+err
        if np.max(abs(err))<1.e-14:break
    else:raise AssertionError('fit failed')
    b=2*(u@E).real;phi=b-b.mean();new=theta0+phi
    assert np.max(abs(np.exp(1j*k[:,None]*new).mean(axis=1)-target))<2.e-12
    assert abs(np.sum(phi))<2.e-12 and abs(np.sum(new-theta))<5.e-10
    assert np.min(np.diff(np.sort(new%(2*np.pi))))>0
    D=2*np.sum(k*abs(u));assert D<1
    # Difference-only kernel estimate C*N*D checked on actual fitted spectra.
    assert abs(energy(new)-energy(theta0))<50*len(theta)*D+1.e-9
    return new,D


def rounder(theta,M,rng):
    n=len(theta);s=theta*M/(2*np.pi);lo=np.floor(s);out=(lo+(rng.random(n)<s-lo))*2*np.pi/M
    # Distinct tiny offsets and exact total-angle centering.
    out+=np.arange(n)*n**(-3)/(n+1);out-=np.mean(out-theta);return out


def kernel_adversary():
    n=121;x=np.linspace(0,n/2,1200);ks=np.arange(5*n//4,7*n//4+1);w=wgt(ks/n)
    K=np.cos(2*np.pi*x[:,None]*ks/n)@w/n
    Kd=-np.sin(2*np.pi*x[:,None]*ks/n)@(w*2*np.pi*ks/n)/n
    assert np.max((1+x*x)*(abs(K)+abs(Kd)))<128
    phi=np.array([.002]*30+[2*np.pi-.001]*30+[1.7]*61);D=1.e-4
    new=phi+D*np.sin(phi)
    assert abs(energy(new)-energy(phi))<80*n*D
    return len(x),n


def numerical():
    rng=np.random.default_rng(2061);cases=[]
    for N in (401,1001,1601):
        x=2*np.pi*np.arange(N)/N
        theta=x+.001*np.sin(x)+.0001*np.cos(2*x) # nonzero empirical short prefix
        L=3
        pp=rounder(theta,3*N//2,rng);peak,D=fit(pp,theta,L)
        mm=3*N//2;res=abs(np.exp(1j*mm*peak).mean());assert res>.95
        T=int(N**.82);dd=rounder(theta,T,rng);high,Dh=fit(dd,theta,L)
        multiples=[m for m in range((11*N+7)//8,(13*N)//8+1) if m%T==0]
        high_res=min((abs(np.exp(1j*m*high).mean()) for m in multiples),default=1.)
        for m in multiples:
            assert abs(np.exp(1j*m*high).mean())+1.e-10>=1-m*(np.max(abs(high-dd))+N**(-3))
        q=int(16*np.log(N));jitter=theta+2*np.pi/N*rng.uniform(-.5,.5,(N,q)).sum(axis=1);jitter-=np.mean(jitter-theta);low,Dl=fit(jitter,theta,L)
        values=(energy(peak),energy(high),energy(low));assert values[0]>13 and values[2]<6
        cases.append((N,len(multiples),res,high_res,values,(D,Dh,Dl)))
    return cases

if __name__=='__main__':
    print('PASS exact unit-circle trig Vandermonde subsets and duplicate-angle negative:',exact_vandermonde())
    print('PASS three empirical nonzero-prefix/determinant fits for peak, divergent rounding and jitter; diagnostics:',numerical())
    print('PASS kernel derivative envelope and seam-crowding energy control:',kernel_adversary())
