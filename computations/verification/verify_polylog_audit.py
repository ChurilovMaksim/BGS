"""Independent finite checks of the fourth-moment frame inputs and signed block readout."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import product
from math import ceil, log, pi

import numpy as np


def exact_phase_moments():
    values=((1,0),(0,1),(-1,0),(0,-1))
    for u in (((1,0),(0,1),(1,1)),((2,1),(-1,0),(1,-2),(0,2))):
        q=sum(a*a+b*b for a,b in u); m=0; four=0
        for line in product(values,repeat=len(u)):
            re=sum(a*c+b*d for (a,b),(c,d) in zip(u,line))
            im=sum(a*d-b*c for (a,b),(c,d) in zip(u,line))
            m+=re*re+im*im
            four+=(re*re+im*im)**2
        assert Fraction(m,4**len(u)*q)==1
        assert Fraction(four,4**len(u)*q*q)==2-Fraction(sum((a*a+b*b)**2 for a,b in u),q*q)
    assert (Fraction(1,4)-Fraction(1,4)**2)**2/Fraction(3)>Fraction(1,100)


def finite_readout():
    rng=np.random.default_rng(41319)
    N=27; r=18; T=1.16; L=4; D=N/(2*pi*L)
    d=N**(-T)/2; eta=N**(-2*T); threshold=N**(-4*T)
    l=ceil(4*N/D); s=ceil((4*T+5)*log(N)/(2*log(8)))
    loc=np.array([0,0,0,.24,.68,1.14, 3.2,3.2,3.2,4.59,5.17,6.12,8.75,9.3,
                  10.,10.,10.,12.4,14.1,15.2,16.9,18.3,20.1,21.3,22.4,24.7,26.8])
    V=(1j**rng.integers(0,4,(N,r)))/np.sqrt(N)
    # A hostile coherent eigenbasis, fixed independently of the phase table.
    q,_=np.linalg.qr(np.arange(1,N+1)[:,None]**0 * np.exp(2j*pi*np.arange(N)[:,None]*np.arange(N)/N))
    W=np.sqrt(N/r)*(q.conj().T@V)
    def circ(z): return (z+N/2)%N-N/2
    probes=np.unique(np.concatenate([loc,loc+d,loc-d,loc+d-eta,loc-d+eta,loc+d-eta/2,
                                     loc-d+eta/2,loc+d/3,np.linspace(0,N,63,endpoint=False)]))
    def filt(z):
        den=l*np.sinc(z/N)
        G=l*np.sinc(l*z/N)/den
        return -2*N*N*np.sin(pi*(z+d)/N)*np.sin(pi*(z-d)/N)*abs(G)**(2*s)
    # Unit-mass nonnegative Fourier coefficients of the denominator-free filter.
    coeff=1/l**2*np.convolve(np.ones(l),np.ones(l))
    qk=np.array([1.0])
    for _ in range(s): qk=np.convolve(qk,coeff)
    c=np.convolve(qk,N*N*np.array([.5,-np.cos(2*pi*d/N),.5]))
    freqs=np.arange(-len(c)//2+1,len(c)//2+1)
    assert len(freqs)==len(c) and abs(c).sum()<=2*N*N
    gram=1e10; minmargin=1e10; above=0; below=0
    for y in probes:
        z=circ(loc-y); near=(abs(z)<=D)
        if near.any():
            sub=W[near]; gram=min(gram,np.linalg.eigvalsh(sub@sub.conj().T)[0])
        F=filt(z)
        H=W.conj().T@(F[:,None]*W)
        # Within the manuscript's normalized operator-noise budget.
        H+=np.eye(r)*((-1)**above)*N**(-4*T-2)
        h=int(np.sum(np.linalg.eigvalsh(H)>threshold))
        lower=np.sum(abs(z)<d-eta-1e-12); upper=np.sum(abs(z)<d+1e-12)
        assert lower<=h<=upper
        above+=int(h>0); below+=int(h==0)
        if y in probes[:10]:
            scalar=c@np.exp(2j*pi*freqs[:,None]*z/N)
            assert np.max(abs(F-scalar))<2e-10
    assert gram>1e-4 and above and below
    # Independence cannot be replaced by copying a single column:
    # at exact repeated triple each measured signed compression is rank ≤1.
    Wbad=np.repeat(W[:,0:1],r,axis=1)
    bad=Wbad.conj().T@(filt(circ(loc))[:,None]*Wbad)
    assert np.sum(np.linalg.eigvalsh(bad)>threshold)<=1<np.sum(abs(circ(loc))<d-eta)
    print(f"PASS {len(probes)} exact/end/tail/circular centers; sampled min local Gram={gram:.5g}; "
          f"signed width/noise and direct Fourier fit; identical-column counterexample.")


if __name__=="__main__":
    exact_phase_moments(); finite_readout()
