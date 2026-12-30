#!/usr/bin/env python3
"""Independent finite tests of hard projection, harmonic comparison, endpoint menus and logarithm."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:raise SystemExit("REFUSED: assertions disabled")
import numpy as np
from math import pi,log
from collections import Counter
import json
rng=np.random.default_rng(411460)
def fejer(x,m):
    x=np.asarray(x); return m*(np.sinc(m*x)/np.sinc(x))**2
def cp(x):return (x+.5)%1-.5
def ordcells(x,nodes,sg):
    x=np.asarray(x);out=np.full(len(x),-1,dtype=int);K=len(nodes)
    for i,a in enumerate(nodes):
        b=nodes[(i+1)%K]
        if i+1==K:inside=(x>a)|(x<b)
        else:inside=(x>a)&(x<b)
        out[inside]=2*i+1
        # sg determines arbitrary singleton/left/right allocation.
        if sg[i]==0:out[x==a]=2*i
        elif sg[i]==1:out[x==a]=2*i+1
        else:out[x==a]=2*((i-1)%K)+1
    assert min(out)>=0
    return out
def main():
    c=Counter();kernel_min=100.;max_envelope=0.;rm=0.
    # Work in position variables, integrating positive T on a high-resolution grid (no FFT convolution formula for indicator).
    for m in (5,8,13,21,34):
        L=16384;gs=np.linspace(-.5,.5,L,endpoint=False);fs=fejer(gs,m);T=fs**2/np.sum(fs**2);xx=np.unique(np.r_[np.linspace(0.,1.,777,endpoint=False),.5,1/(2*m),1/m])
        Tcum=np.r_[0,np.cumsum(T)]
        def Q(y):return fejer(cp(y),m)+fejer(cp(y+1/(2*m)),m)
        kernel_min=min(kernel_min,np.min(Q(xx)*(1+m*np.abs(cp(xx)))**2/m))
        for ell in (0.,1/L,.004,.085,1/m,.37,.721,.999):
            for start in (.0,.173,.875):
                xx2=np.unique(np.r_[xx,start,(start+ell)%1]);d=(xx2-start)%1
                J=np.zeros(len(d))
                for i,xi in enumerate(xx2):
                    # Riemann sum over the actual translated arc (including wrap).
                    off=(xi-start-gs)%1
                    J[i]=np.sum(T[(off>0)&(off<ell)])
                q=(Q(xx2-start)+Q(xx2-(start+ell)))/m
                for l in (False,True):
                    for r in (False,True):
                        near0=np.isclose(d,0.,atol=1e-13,rtol=0);near1=np.isclose(d,ell,atol=1e-13,rtol=0)
                        ind=((d>0)&(d<ell)&~near0&~near1)|(l&near0)|(r&near1)
                        rat=max(abs(ind.astype(float)-J)/q);max_envelope=max(max_envelope,rat);assert rat<3.0
                        c['independent_positive_quadrature_endpoint_tests']+=1
                c['quadrature_registered_points']+=len(d)
    assert kernel_min>.05
    # Finite collective bound (4) measured by spectral norm, genuine unistochastic matrices:
    # cut at a mixture of every site, micro-gaps and macroscopic blocks, unlike a fixed-cardinality histogram.
    for n in (13,24,49,81):
        bare=np.sort((np.arange(n)+rng.uniform(-.27,.27,n))%n/n)
        for t in (0,1,2):
            A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));W=np.linalg.qr(A)[0] if t>0 else np.eye(n)
            v=np.abs(W)**2;assert max(abs(v.sum(axis=1)-1))<2e-14
            for R in (3,7,12):
                kk=np.r_[np.arange(-R,0),np.arange(1,R+1)];M=v@np.exp(2j*pi*np.outer(bare,kk))
                eta=np.linalg.norm(M,2)/np.sqrt(n)
                for extra in (0,3,7,30):
                    nodes=np.unique(np.r_[bare[::max(1,n//5)],(bare[:extra]+1e-7)%1,rng.uniform(0,1,7),bare] if t==2 else np.r_[bare[::max(1,n//5)],(bare[:extra]+1e-7)%1,rng.uniform(0,1,7)])
                    for sk in range(3):
                        sg=rng.integers(0,3,len(nodes)) if sk==2 else np.full(len(nodes),sk)
                        bins=ordcells(bare,nodes,sg); meas=np.zeros(2*len(nodes));meas[1::2]=(np.roll(nodes,-1)-nodes)%1
                        vs=np.zeros((n,len(meas)))
                        for i,j in enumerate(bins):vs[:,j]+=v[:,i]
                        err=vs-meas; E=np.sum(err**2)/n
                        assert np.max(abs(err.sum(axis=1)))<1e-13;rate=E/(1/R+eta**2);rm=max(rm,rate)
                        assert rate<4.0;c['nonuniform_partition_actual_unitary_rms']+=1
                        if t==2 and sk==0:assert abs(np.sum(v**2)/n-np.sum(vs[:,::2]**2)/n)<1e-12
    # Direct, complex spectral calculus under a change of joint degeneracy basis.
    for n in (6,9,15):
        ev=np.exp(2j*pi*(np.arange(n)//2)/(n//2+1));eb=np.exp(2j*pi*(np.arange(n)//3)/(n//3+1))
        X=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        rotinside=np.eye(n,dtype=complex)
        for i in range(0,n-1,2):rotinside[i:i+2,i:i+2]=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
        for j in range(6):
            sel=(np.arange(n)//3)%(j%3+2)==0;P=(X*sel)@X.conj().T
            for w in (.75*np.exp(.3j),np.exp(.71j),np.exp(1.37j)):
                h=(ev+w)/(ev-w);measure=.28
                a=(np.diag(P)-measure)@h
                b=(np.diag(rotinside.conj().T@P@rotinside)-measure)@h
                direct=np.trace((P-measure*np.eye(n))@np.diag(h));assert abs(a-b)+abs(a-direct)<1e-10
                c['degenerate_basis_full_projector_readout']+=1
    # Sharpness in primitive regular-grid fibers. Weak quantile, not a few peak origins.
    for q in (65,103,127):
        n=q*q;Y=np.arange(n)/n
        for K in (32,64,128,256):
            if K>n/8:continue
            val=[]
            for j in rng.integers(0,n,80):
                for b in (.275,.4,.6,.73):
                    A=(j+b)/n;x=(np.floor(A*K)+1)/K
                    I=(Y-x)%1<.25;dist=(Y[I]-A)%1;assert len(dist)>10 and min(dist)>0 and max(dist)<.5
                    amplitude=pi/n*np.sum(1/np.tan(pi*dist)); F0=-pi/np.tan(pi*b)
                    z=.18*amplitude+((1-.18)*np.mean(I)-.25)*F0
                    assert z>.18*(log(K)-3.8)-4/n
                    # Independently via the full (signed) spectral residue vector at A.
                    residue=.18*I+((1-.18)*np.mean(I)-.25)
                    direct=np.mean(residue*pi/np.tan(pi*(Y-A)))
                    assert abs(z-direct)<1e-8;c['direct_sharp_menu_residue_and_boundary_tests']+=1;val.append(z)
            assert np.quantile(val,.2)>.14*log(K)-.6
    return dict(result='PASS',**c,min_shifted_Fejer_scaled=round(kernel_min,10),max_positive_quadrature_error_ratio=round(max_envelope,8),max_sample_partition_ratio=round(rm,8))
if __name__=="__main__":print(json.dumps(main(),indent=2))
