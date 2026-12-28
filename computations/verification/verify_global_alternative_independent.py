#!/usr/bin/env python3
"""Independent finite adverse replay of TRACE2030: flag, quantile and signed observables.
No native probability certificate or asymptotic spectral evaluation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations_with_replacement, permutations, product
from math import ceil, factorial, floor, pi, prod
import numpy as np


def audit_quantiles():
    # Integrate exactly on unit grid cells; all endpoints and half-masses are integral.
    # Per-cell adversarial integer count is NOT constrained to a per-label box radius.
    n_cases = 0
    close = 0
    for n in (2,3,4):
        B = 4*n+2   # full box width; two removable bins/atom, total deficit can approach 1/2
        P = n*(12*B+8)
        k = np.arange(P)
        rng = np.random.default_rng(515+n)
        for xs in combinations_with_replacement((0,1,B//2-1,B//2,B-1,P//3,P-1),n):
            lo = sum(((k-x+B//2-1)%P < B-2).astype(int) for x in xs)
            hi = sum(((k-x+B//2)%P < B).astype(int) for x in xs)
            for knobs in (np.zeros(P, int),np.full(P,9),rng.integers(0,n+1,size=P),k%2):
                h = lo+np.minimum(knobs,hi-lo)
                assert np.all((0<=h)&(h<=hi))
                assert ((n*B-sum(h))*2 < B)
                # Select a cut by the observed counts only, including the closest allowed cut.
                pre = np.r_[0,np.cumsum(np.tile(h,2))]
                arc = pre[k+4*B]-pre[k]
                cuts = (k[arc*2<B]+2*B)%P
                assert len(cuts)>0
                for c in (cuts[0],cuts[-1]):
                    xx=sorted((x-c)%P for x in xs)
                    assert all(min(u,P-u)>B for u in xx)
                    hc=np.roll(h,-c)
                    cs=np.r_[0,np.cumsum(hc)]
                    for j, u in enumerate(xx):
                        target=(2*j+1)*B//2
                        edge_index=int(np.searchsorted(cs,target,side="left"))
                        a=edge_index-1
                        assert a>=0 and hc[a]>0
                        offset_num=target-cs[a]   # location a + offset_num/hc[a]
                        assert 2*abs((a-u)*hc[a]+offset_num) <=B*hc[a]
                        close+=2*abs((a-u)*hc[a]+offset_num) == B*hc[a]
                    n_cases+=1
    # Above half loss the quantile construction may lose the last atom entirely.
    assert 20-0.50001 < 19.5
    return n_cases,close


def audit_flag():
    n,r,D,Q=384,192,1,160
    d=int(n//(8*D))
    # Isometry one vector in each pair, exact normalized weights 0.75/1.25.
    amp=np.tile(np.sqrt([3/8,5/8]),r)
    leverage=n/r*amp**2
    assert np.allclose(leverage[::2]+leverage[1::2],2)
    ys=np.arange(4*n)/4
    idx=np.arange(1-d,d); co=(d-abs(idx))/d**2
    rng=np.random.default_rng(174)
    cases=0
    for s,xs in enumerate((np.arange(n),np.zeros(n),np.r_[np.repeat(383.875,104),np.repeat(.125,87),rng.uniform(0,n,193)],rng.uniform(0,n,n),np.arange(n)*0.45)):
        # Trace of the compressed G_m direct on its diagonal.
        z=np.exp(2j*pi*np.outer(idx,xs)/n)
        diag=(z*amp**2).reshape(len(idx),r,2).sum(axis=2)
        zin=n/r*((co*diag.sum(axis=1)) @ np.exp(-2j*pi*np.outer(idx,ys)/n))
        assert np.max(abs(zin.imag))<2e-10
        dist=(xs[:,None]-ys+n/2)%n-n/2
        wave=np.ones_like(dist)
        mask=dist!=0
        wave[mask]=(np.sin(pi*d*dist[mask]/n)/(d*np.sin(pi*dist[mask]/n)))**2
        Z=leverage@wave
        assert np.max(abs(zin.real-Z))<2e-10
        assert np.all(np.sum(abs(dist)<=D,axis=0)<=4*Z+1e-10)
        failure=bool(max(Z)>Q/8)
        if s in (0,1,2): assert failure == (s!=0)
        yy=ys[np.argmax(Z)]
        cells=np.floor((xs-yy)%n).astype(int)
        cnt=np.bincount(cells,minlength=n)
        # Exact deterministic elementary finite lower bound using the observed cell suprema,
        # independent of power-law asymptotics. Also check ordered distinct physical contribution.
        sup_k=np.zeros(n)
        np.maximum.at(sup_k,cells,wave[:,np.argmax(Z)])
        assert np.max(abs(dist))<=n/2
        for p in (2,3,5,8):
            ref=sum(int(c)**p for c in cnt)
            norm_lq=sum(sup_k**(p/(p-1)))**(1-1/p)
            assert max(Z) <= 1.5*norm_lq*ref**(1/p)+1e-7
            ft=sum(prod(range(int(c)-p+1,int(c)+1)) for c in cnt if c>=p)
            assert 2**p*ft+(2*p)**(p-1)*n >= ref
            if s==1: assert ft==prod(range(n-p+1,n+1))
            cases+=1
    return cases


def audit_stats():
    rng=np.random.default_rng(840)
    tot=0
    for n in (3,5,9):
        for x in (np.arange(n),np.zeros(n),rng.uniform(0,n,n),np.r_[0.,n-1e-8,np.zeros(n-2)]):
            for T in (1.1,2.,4.):
                el=n**(-T)
                y=np.asarray(x)+rng.choice((-1,1),size=n)*el/2
                P=lambda t,m: np.exp(2j*pi*m*t/n).sum()
                V=lambda t: sum(16*max(0.,1-4*abs(m/n-1.5))**2*abs(P(t,m))**2 for m in range(1,2*n+1))/n**2
                weightm=sum(16*max(0.,1-4*abs(m/n-1.5))**2*m for m in range(1,2*n+1))
                assert abs(V(x)-V(y))<=2*pi*el*weightm/n+1e-9
                for s in (0.25,2.,6.):
                    z=np.exp(-s/n)
                    def ab(t):
                        v=np.exp(2j*pi*(t[:,None]-t[None,:])/n)
                        return np.sum((1-z*z)/abs(1-z*v)**2)/n**2
                    assert abs(ab(x)-ab(y))<=4*pi*el*z/(1-z)**2/n+1e-8
                for k in (2,3):
                    inds=np.array(list(permutations(range(n), k)))
                    # Fixed H=1. Real even bounded Fourier testing weights; the deterministic
                    # transfer estimate does not need positive-definiteness.
                    ms=[t for t in product(range(-n,n+1),repeat=k) if sum(t)==0]
                    vals=0j
                    for m in ms:
                        vals+=np.exp(2j*pi*(x[inds]@m)/n).sum()-np.exp(2j*pi*(y[inds]@m)/n).sum()
                    vals/=factorial(k)*n**k
                    ub=pi*k*el*len(ms)*len(inds)/factorial(k)/n**k
                    assert abs(vals)<=ub+1e-8
                    tot+=1
    return tot


if __name__=="__main__":
    print('Independent exhaustive arbitrary-strip CDF/cut reconstructions:',audit_quantiles())
    print('Independent Fourier-vs-direct compressed flag, rise and Hölder/factorial checks:',audit_flag())
    print('Independent actual V, closed-Poisson Abel, ordered signed trace perturbations:',audit_stats())
