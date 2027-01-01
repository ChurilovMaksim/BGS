"""Finite diagnostics of the complete same-port readout, not tests of sine convergence."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math
import cmath
import json
from fractions import Fraction as F
from itertools import product
import numpy as np


def main():
    rng=np.random.default_rng(20270101)
    tests={}
    # The full cyclic moment criterion, checked over all signed coefficients (including maximal powers).
    for ax in product(range(-8,9),repeat=4):
        assert (sum(a*17**k for k,a in enumerate(ax))==0)==(ax==(0,0,0,0))
    tests['four_digit_full_range']=17**4
    assert sum(a*8**k for k,a in enumerate((-8,1)))==0 # false for too-small base
    # Orthogonal, non-flat, rational change of eigenbasis. Exact finite phase group.
    D=np.array([[float(F(1,3)),float(F(2,3)),float(F(2,3))],
                [float(F(2,3)),float(F(1,3)),float(F(-2,3))],
                [float(F(-2,3)),float(F(2,3)),float(F(-1,3))]])
    assert np.max(abs(D@D.T-np.eye(3)))<1e-14
    # Exhaustive 9-th root grid: fourth of Y has coordinate exponents at most 8.
    xis=np.exp(2j*np.pi*np.array(list(product(range(9),repeat=3)))/9)
    P=abs(D)**2; r=abs(xis@D.T)**2-1
    assert np.max(abs(r.T@r/len(r)-(np.eye(3)-P@P.T)))<3e-14
    # One-dimensional rule: Nyquist exact for 8*(1+17+289).
    q=2*8*(1+17+289)+1
    sx=np.exp(2j*np.pi*np.arange(q)[:,None]*np.array([1,17,289])[None,:]/q)
    diag_check=0; fourier_check=0; maxerr=0.
    for rep in range(8):
        theta=np.array([.037,.237,.617]) if rep%2 else np.array([.013,.013,.712])
        t=rng.integers(-80,91,size=5); w=rng.integers(0,8,size=5)/7
        if not w.any(): continue
        vals=np.exp(2j*np.pi*t[:,None]*theta)
        H=((vals.T*w)@vals.conj()).real/3
        V=float(w@(abs(vals.sum(axis=1))**2))/9; W=w.sum()/3
        diag=float(w@((abs(vals@P)**2).sum(axis=1)))/9
        Y=(abs((r+1)@vals.T)**2)@w/9
        Ys=(abs(abs(sx@D.T)**2@vals.T)**2)@w/9
        Yc=np.einsum('bi,ij,bj->b',r+1,H,r+1)/3
        assert np.max(abs(Y-Yc))<1e-13
        assert abs(Y.mean()-(V+W-diag))<3e-14 and abs(diag-np.trace(H@P@P.T)/3)<3e-14
        for k in range(1,5):
            v0=np.mean((Y-V-W)**k); v1=np.mean((Ys-V-W)**k)
            maxerr=max(maxerr,abs(v0-v1));assert abs(v0-v1)<1e-10
            fourier_check+=1
        # All cumulative windows, no smooth cutoff assumption.
        for cut in sorted(t):
            a=np.where(t<=cut,w,0.); Q=((vals.T*a)@vals.conj()).real/3
            assert np.linalg.eigvalsh(H-Q).min()>-1e-13
            diag_check+=1
    tests.update(phase_grid=len(xis),scalar_seed_rule=q,moments=fourier_check,ordered_gram=diag_check,max_moment_difference=maxerr)
    # Adverse: a uniform clock diagonal in position reveals all powers exactly, bias must be W, not 0.
    for n in (3,5,7,41):
        tv=np.arange(n//2+1,2*n); ww=np.maximum(0,1-abs(tv/n-1.5)/.25)**2*16
        vv=np.exp(2j*np.pi*tv[:,None]*np.arange(n)[None,:]/n)
        assert abs((ww@(abs(vv)**2).sum(axis=1))/n**2-ww.sum()/n)<5e-14
    tests['adverse_position_diagonal']=4
    # Literal N=3,5,7,41: raw modular midpoints, exact f Fourier convolution, explicit M normalization.
    # Small-N exponent is <1e-77 so IEEE cannot resolve kick in U at unit scale. Test its generator and
    # Hermiticity separately, and state this limit, not a purported non-bare macroscopic certificate.
    ms=[3,5,7,41]; true_errors=[]
    for n in ms:
        pts=np.arange(n); j,k=np.meshgrid(pts,pts,indexing='ij'); inv=lambda a:pow(a,-1,n)
        U=np.exp(2j*np.pi*((-inv(8)*(3*j*j-2*j*k+3*k*k))%n)/n)/np.sqrt(n)
        alpha=(-3+4j)/5
        # r=(1-cos7q)(1+cos q) in turns q
        vals={}
        rcoef={}
        for a,t in [(0,1),(7,-.5),(-7,-.5)]:
            for b,u in [(0,1),(1,.5),(-1,.5)]: rcoef[a+b]=rcoef.get(a+b,0)+t*u
        def add(a,b,z): vals[(a,b)]=vals.get((a,b),0)+z
        add(7,0,.5); add(-7,0,.5); add(0,0,-.1)
        for a,z in rcoef.items():
            for b,c,tv in [(0,0,.1),(1,0,1/(200j)),(-1,0,-1/(200j)),(0,1,alpha.conjugate()/200),(0,-1,alpha/200)]: add(a+b,c,z*tv)
        A=np.zeros((n,n),dtype=complex)
        for (fq,fp),z in vals.items(): A[pts,(pts+fp)%n]+=z*np.exp(2j*np.pi*((fq*(pts+inv(2)*fp))%n)/n)
        assert np.max(abs(A-A.conj().T))<1e-12 and np.linalg.norm(A,2)<2
        kick=(1j*n*1e-80*A)@U
        assert np.linalg.norm(kick)>0
        M=U.copy();U=U+kick # first Taylor remainder < 1e-153 for all four examples in exact arithmetic
        angles=np.arange(n);ph=rng.uniform(-np.pi,np.pi,n);v=np.exp(1j*ph)/np.sqrt(n)
        Y=V=Dsum=W=0.
        for t in range(int(1.25*n),int(1.75*n)+1):
            h=16*max(0.,1-4*abs(t/n-1.5))**2; Mpow=np.linalg.matrix_power(U,t)
            Y+=h*abs(np.vdot(v,Mpow@v))**2
            V+=h*abs(np.trace(Mpow)/n)**2; Dsum+=h*np.sum(abs(np.diag(Mpow))**2)/n**2;W+=h/n
            # Independent phase average calculation in the position basis.
            cyclic=abs(np.trace(Mpow))**2+sum(abs(Mpow[i,j])**2 for i in range(n) for j in range(n) if i!=j)
            predicted=abs(np.trace(Mpow))**2+n-np.sum(abs(np.diag(Mpow))**2)
            assert abs(cyclic-predicted) < 3e-10
        true_errors.append({'N':n,'V':float(V),'W':W,'D':float(Dsum),'one_observed_Y':float(Y),'norm_of_iNtauAM':float(np.linalg.norm(kick))})
    tests['literal_finite_position_controls']=true_errors
    print(json.dumps(tests,sort_keys=True,indent=2))
if __name__=='__main__': main()
