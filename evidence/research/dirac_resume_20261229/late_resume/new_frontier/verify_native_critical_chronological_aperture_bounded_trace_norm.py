if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite chronology, analytic mixed-boundary and matrix Fourier controls; not nonlinear asymptotic proof."""
import json
from pathlib import Path
from math import ceil,log,sqrt
import numpy as np
import mpmath as mp


def gaussian(N):
    j=np.arange(N,dtype=float)
    a=sum(np.exp(-np.pi*(j+ell*N)**2/N) for ell in range(-3,4))
    return a/np.linalg.norm(a)


def cutoff(x,outer=.13):
    # Smooth sampled bump: flat at the inner and outer transition endpoints.
    y=np.abs(x)/outer
    out=np.ones_like(y)
    trans=(y>.5)&(y<1.)
    out[y>=1.]=0.
    z=2*y[trans]-1
    aa=np.exp(-1/np.maximum(z,1e-300))
    bb=np.exp(-1/np.maximum(1-z,1e-300))
    out[trans]=bb/(aa+bb)
    return out


def mark(N):
    g=gaussian(N)
    q=np.arange(N)/N
    q=np.where(q>.5,q-1,q)
    a=cutoff(q)
    nz=np.flatnonzero(a)
    shifts=np.stack([np.roll(g,-j) for j in nz],axis=1)
    C=(shifts*a[nz])@shifts.T
    f=np.fft.fft(a)
    idx=(np.arange(N)[:,None]-np.arange(N)[None,:])%N
    A=C*f[idx]/N
    assert np.linalg.norm(A-A.conj().T,'fro')<1e-9
    return A


def bare_apply(N,v):
    k=pow(8,-1,N)
    x=np.arange(N,dtype=np.int64)
    chirp=np.exp(-2j*np.pi*((3*k*x*x)%N)/N)
    p=(2*k*x)%N
    return chirp[:,None]*np.fft.ifft(chirp[:,None]*v,axis=0)[p,:]*sqrt(N)


def main():
    lam=3+2*sqrt(2)
    fixtures=[]
    for N in (41,1681):
        A=mark(N)
        r=ceil(log(N)/log(lam))+1
        T=A.copy()
        for j in range(1,r):
            T=A@bare_apply(N,T)
        sing=np.linalg.svd(T,compute_uv=False)
        tr=float(sing.sum())
        hs=float(np.linalg.norm(sing))
        assert tr<5 and hs<=tr+1e-12
        fixtures.append({'N':N,'r':r,'trace_norm':tr,'HS_norm':hs,'literal_vs_bare_trace_norm_difference_upper':(r-1)*N*2*N*1e-80})
    # Explicit symplectic nonlinear shear model in complex endpoints:
    # (u,s)->(lambda*u+eps*s^2,lambda^-1*s), q=u+s, p=(s-u)/2.
    # This is only a deterministic fixture for the mixed endpoint estimates.
    mp.mp.dps=70
    la=mp.mpf(6);eps=mp.mpf('0.01')
    mixed=[]
    for n in (1,3,8,16,30):
        Al=la**(-2*n)
        coeff=eps/la*(1-la**(-3*n))/(1-la**(-3))
        for eta,Q in ((mp.mpc('.03','.01'),mp.mpc('.02','-.02')),(mp.mpc('-.01','.02'),mp.mpc('.03','.01'))):
            # coeff*s0^2+(1+Al)*s0-(2eta+Q/la^n)=0.
            k=2*eta+Q/la**n
            s0=2*k/(1+Al+mp.sqrt((1+Al)**2+4*coeff*k))
            u0=s0-2*eta
            duQ=2/(la**n*(1+Al+2*coeff*s0))
            assert mp.mpf('.5')<abs(duQ*la**n)<3
            maxscaled=mp.mpf(0)
            for i in range(n+1):
                s=la**(-i)*s0
                u=la**i*(u0+eps/la*(1-la**(-3*i))/(1-la**(-3))*s0*s0)
                den=mp.mpf('.3')**i+mp.mpf('.3')**(n-i)
                maxscaled=max(maxscaled,(abs(s)+abs(u))/den)
            assert maxscaled<1
            mixed.append({'n':n,'scaled_derivative':float(abs(duQ*la**n)),'max_weighted_path':float(maxscaled)})
    fourier=[]
    for M in (32,128,256):
        t=np.arange(M)/M-.5
        a=cutoff(t,.22)
        kernel=(a[:,None]*a[None,:])*np.exp(1j*3*t[:,None]*t[None,:])
        scaled=kernel/M
        norm=float(np.linalg.svd(scaled,compute_uv=False).sum())
        l1=float(np.abs(np.fft.fft2(kernel)/M**2).sum())
        assert norm<=l1+1e-10
        assert norm<3
        fourier.append({'M':M,'trace_norm':norm,'fourier_l1_bound':l1})
    out={'critical_trace_norm_fixtures':fixtures,'complex_mixed_shear_fixtures':mixed,'separated_fourier_controls':fourier,'scope':'finite actual near-bare chronology and analytic toy mixed-boundary/Fourier controls only'}
    Path(__file__).with_name('critical_chronological_aperture_trace_norm_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
