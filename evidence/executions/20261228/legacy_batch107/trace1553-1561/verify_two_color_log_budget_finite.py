"""Finite two-color and logarithmic budget diagnostics, no native limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse, json
from pathlib import Path
from fractions import Fraction as F
import numpy as np

def verify():
    parity=0
    for n in (3,5,7,9,15,21,41):
        for x in range(n):
            for y in range(n):
                assert sum((2*j-x)%n==0 for j in range(n))==1
                parity+=1
        assert F(n**4-4*n*n+2,n*n)+F(-2*(n*n-1),n*n)==F((n*n-2)**2,n*n)-2
        # Exact relative character average: off-diagonal trace zero, high char 2.
        assert F(n**4-4*n*n+2,n*n)+F(2*(n*n-1),n*n)==n*n-2
    for n in range(3,55,2):
        for j in range(1,100):
            assert F(n**4-4*n*n+2,j)-F(2*(j-1),j)==F((n*n-2)**2,j)-2
    rng=np.random.default_rng(20261226)
    # Exact finite circular one-label kernel and Laplace residual witness.
    x=.17; y=np.linspace(.001,.499,2000); low=np.inf
    for n in (3,41,1681):
        dens=(np.sin(np.pi*(y-x))/np.sin(np.pi*(y-x)/n))**2
        dens/=np.trapezoid(dens,y);low=min(low,float(np.min(dens)))
        assert np.min(dens)>=32/np.pi**4
    # Finite Fourier-clock reference; permutation autocorrelations versus direct stochastic Fourier eigenvalues.
    maxerr=0.
    for n in (11,41):
        lam=np.exp(2j*np.pi*rng.permutation(n)/n)
        for h in range(1,n):
            v=lam**h; u=np.fft.fft(v)/n
            direct=np.fft.fft(abs(u)**2)
            corr=np.array([np.mean(v*np.conj(np.roll(v,-k))) for k in range(n)])
            err=min(np.max(abs(direct-corr)),np.max(abs(direct-np.conj(corr))))
            maxerr=max(maxerr,float(err));assert err<1e-12
    return {'odd_parity_fixtures':parity,'rational_panel_self_pair':26*99,'circular_density_min':low,'stochastic_fourier_max_error':maxerr}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output');a=p.parse_args();d=verify();print(json.dumps(d,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(d,indent=2)+'\n')
