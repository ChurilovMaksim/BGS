if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite actual bare-matrix + coherent mark controls at tiny literal coupling; no asymptotic proof."""
import json
from pathlib import Path
from math import ceil,log,sqrt
import numpy as np


def gaussian(N):
    j=np.arange(N,dtype=float)
    a=sum(np.exp(-np.pi*(j+ell*N)**2/N) for ell in range(-3,4))
    return a/np.linalg.norm(a)


def cutoff(x,outer=.13):
    y=np.abs(x)/outer
    out=np.ones_like(y)
    trans=(y>.5)&(y<1.)
    out[y>=1.]=0.
    z=2*y[trans]-1
    out[trans]=np.exp(-1/np.maximum(1-z*z,1e-300))
    out[trans]*=np.e
    return out


def mark(N):
    g=gaussian(N)
    q=np.arange(N)/N
    q=np.where(q>.5,q-1,q)
    a=cutoff(q)
    # Exact separable discrete coherent-state mark by momentum Fourier sum.
    nz=np.flatnonzero(a)
    shifts=np.stack([np.roll(g,-j) for j in nz],axis=1)
    C=(shifts*a[nz])@shifts.T
    f=np.fft.fft(a)  # real even
    idx=(np.arange(N)[:,None]-np.arange(N)[None,:])%N
    A=C*f[idx]/N
    assert np.linalg.norm(A-A.conj().T,'fro')<1e-9
    assert abs(A.trace().real-a.sum()**2/N)<1e-8
    return A


def bare_apply(N,v):
    # Raw modular midpoint finite cat kernel: exp(-2pi i inv8*(3x²-2xy+3y²)/N).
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
        # Exact linear cat matrix is within 2*N*10^-80 in norm of the
        # literal kicked unitary by the native ||A_kick||<2 bound.
        r=ceil(log(N)/log(lam))+1
        T=A.copy()
        norms=[float(np.linalg.norm(T,'fro'))]
        for j in range(1,r):
            T=A@bare_apply(N,T)
            norms.append(float(np.linalg.norm(T,'fro')))
            assert norms[-1]<=norms[-2]+1e-8
        assert norms[-1]<5
        fixtures.append({'N':N,'r':r,'HS_norms':norms,'literal_vs_bare_operator_difference_upper':2*N*1e-80,'literal_vs_bare_chronological_HS_difference_upper':(r-1)*sqrt(N)*2*N*1e-80})
    mat=np.array([[3,-4],[-2,3]],dtype=object)
    cur=np.eye(2,dtype=object)
    vals=[]
    for l in range(1,31):
        cur=mat@cur
        ratio=float(cur[0,0])/lam**l
        assert .499999<=ratio<=.6
        vals.append(ratio)
    out={'critical_mark_fixtures':fixtures,'linear_graph_jacobian_checks':len(vals),'scope':'finite numerical bare matrix with literal coupling error bound and exact linear graph arithmetic; not nonlinear asymptotic proof'}
    Path(__file__).with_name('critical_chronological_aperture_hs_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
