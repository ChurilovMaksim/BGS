#!/usr/bin/env python3
"""Finite controls for both sharp countermodels, physical N=41 and the genuine Bessel bound."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit("refusing disabled assertions")
import itertools,math,json
from collections import Counter
from fractions import Fraction as Q
import numpy as np
from sympy import nextprime
import mpmath as mp
ct=Counter();rng=np.random.default_rng(4130)
def prime(k):return int(nextprime(k))
def native_labels(n):
    T=5*41**(n-1);m=[]
    for j in range(T):
        a=j;v=0
        if not a:v=n-1
        else:
            while a%41==0:v+=1;a//=41
        m.append(8*(1+min(v,n-1))+(j==0))
    return m
def w(t): return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def sqsum(l,r):
    s=r-l+1
    return (s,(l+r)*s//2,(r*(r+1)*(2*r+1)-(l-1)*l*(2*l-1))//6)
def progression_weight(n,k,b):
    def seg(lo,hi,A,B):
        l=(lo-b+k-1)//k;r=(hi-b)//k
        if r<l:return Q(0)
        s,x,y=sqsum(l,r)
        C=A*b+B
        return Q(16*(C*C*s+2*A*k*C*x+A*A*k*k*y),n*n)
    return seg((5*n+3)//4,3*n//2,4,-5*n)+seg(3*n//2+1,7*n//4,-4,7*n)
def grid():
    for n,k in itertools.product((7,13,39,41,113),(2,3,5,7,11,17)):
        for b in range(k):
            assert progression_weight(n,k,b)==sum(w(Q(m,n)) for m in range(2*n+1) if m%k==b);ct['exact_weighted_residue_sums']+=1
    out=[]
    for level in (1,2,3,5,9,16,23,37,48,64):
        n=41**level;k=prime(int(math.log(n)));r=n%k
        mp.mp.dps=75
        tor=[mp.exp(2*mp.j*mp.pi*b/k) for b in range(k)]
        uu=[mp.mpf(1)]+[abs(sum(tor[(b*j)%k] for j in range(r)))/n for b in range(1,k)]
        ss=mp.mpf(0)
        for b in range(k):
            ww=progression_weight(n,k,b);ss+=uu[b]**2*ww.numerator/ww.denominator
        if level>=3:assert abs(k/n*ss-mp.mpf(8)/3)<mp.mpf(1e-4)
        if level<=3:
            d=native_labels(level)
            assert sum(d)==n and sum(j*j for j in d)==(42*n-37)//5
            ct['physical_rank_profile']+=len(d)
        out.append(dict(n=level,K=k,scaled_energy=mp.nstr(k*ss/n,15),all_nonreviving_trace_cap=mp.nstr(max(uu[1:]),6)))
    return out
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*np.conj(np.diag(r)/abs(np.diag(r)))
def fft_proj():
    for n,k,T in ((13,5,7),(23,7,9),(41,11,5),(79,17,13)):
        lab=np.arange(n)%T if n!=41 else np.repeat(np.arange(T),native_labels(1))
        H=haar(n);bare=np.exp(2j*np.pi*lab/T);freq=np.exp(2j*np.pi*np.arange(n)/k)
        blocks=(lab[:,None]-lab[None,:])%T
        w0=np.abs(H)**2
        # The exact participation formula for all degenerate charge sectors.
        b=np.zeros(T);bc=np.zeros(T)
        for j in range(n):
            vr=np.bincount(lab,w0[:,j],minlength=T)
            P=np.outer(H[:,j],H[:,j].conj())
            for s in range(T):
                b[s]+=np.dot(vr,np.roll(vr,s))/n;bc[s]+=np.linalg.norm(P[blocks==s])**2/n
        assert np.max(abs(b-bc))<1e-12 and max(b)<=b[0]+1e-14 and abs(sum(b)-1)<1e-13
        ct['degenerate_participation']+=T
        for h in range(1,2*k+1):
            W=(H*freq**h)@H.conj().T
            aa=np.array([np.linalg.norm(W[blocks==s])**2/n for s in range(T)])
            mx=np.max(abs(W))
            for s in range(T):
                assert aa[s]<=np.sum(blocks==s)/n*mx**2+1e-14;ct['charge_cap_from_coherent_entries']+=1
            if h%k==0:assert abs(aa[0]-1)<2e-13
            a=np.array([[np.linalg.norm(W[np.ix_(lab==s,lab==t)])**2 for t in range(T)] for s in range(T)])
            for order in (2,3,5):
                assert sum((a**order).ravel())/n<=np.max(a)**(order-1)+1e-9;ct['hard_register_all_cells']+=1
            for j in range(5):
                start=int(rng.integers(0,1000));S=range(start,start+min(k,6))
                p=lambda m: np.mean(freq**m)
                gram=np.array([[p(i-j) for j in S] for i in S]); u=np.array([p(i) for i in S])
                assert sum(abs(u)**2)<=max(np.linalg.eigvalsh(gram))+1e-10
                ct['sliding_bessel']+=1
def jackson():
    for k,H,p in ((127,10,3),(191,7,5),(257,10,5),(353,12,6)):
        # Exact positive Fourier polynomial weights computed by discrete convolution.
        base=np.arange(1,H+1).tolist()+np.arange(H-1,0,-1).tolist()
        coeff=np.array(base,dtype=float)/(H*H)
        for _ in range(p-1):coeff=np.convolve(coeff,np.array(base)/(H*H))
        cut=len(coeff)//2;yy=2*np.pi*np.arange(k)/k
        for shift in range(8):
            x=(shift+.619)/11
            rad=(yy-x+np.pi)%(2*np.pi)-np.pi
            F=(np.sinc(H*rad/(2*np.pi))/np.sinc(rad/(2*np.pi)))**(2*p)
            F/=F.sum()
            assert np.min(F)>=0 and abs(F.sum()-1)<1e-14
            f=np.fft.ifft(F)*k
            for h in range(-k//2+1,k//2+1):
                expect= (coeff[cut+h]/coeff[cut]*np.exp(1j*h*x)) if abs(h)<=cut else 0
                assert abs(f[h%k]-expect)<5e-14
                ct['jackson_exact_alias_pattern']+=1
            keep=np.abs(rad)<=2/H;lost=sum(F[~keep]);F2=F*keep/(1-lost)
            assert np.max(abs((np.fft.ifft(F2)-np.fft.ifft(F))*k))<=2*lost+2e-14
            ct['compact_cutoff_bias']+=1
    # Fourth moment with independent centered scalar coefficients: test the
    # pairing bound against exhaustive signs in genuinely nonorthogonal spaces.
    for n in range(3,8):
        for run in range(4):
            dim=n-1;z=rng.normal(size=(n,dim))+1j*rng.normal(size=(n,dim))
            ss=np.linalg.norm(z)**2;four=0
            for signs in itertools.product((-1,1),repeat=n):
                four+=np.linalg.norm(np.array(signs)@z)**4/2**n
                ct['fourth_pairing_samples']+=1
            assert four<=3*ss**2+1e-10
def polynomial():
    for k,r in itertools.product((5,7,11,17,31),(1,2,3,4)):
        for j in range(20):
            size=int(rng.integers(5,120));start=int(rng.integers(1,20000)); c=[int(rng.integers(-3000,3000)) for _ in range(r)]
            p=lambda x:sum(b*x**h for h,b in enumerate(c))+x**r
            hits=sum(p(x)%k==0 for x in range(start,start+size))
            assert hits<=r*((size+k-1)//k);ct['moving_polynomial_calendars']+=1
def native():
    n=41
    exact=sum(w(Q(m,n))*(1 if m%5==0 else Q(1,n*n)) for m in range(2*n))
    # M^5 scalar and all nonmultiples have |Tr M^h|=1; ||A||<2 and tau N
    # then bound the true raw canonical V directly, with no Taylor truncation.
    t=Q(n,10**80)
    err=sum(w(Q(m,n))*4*m*t for m in range(2*n))
    assert err<Q(1,10**73)
    for start in range(50,72):
        v=sum((1 if j%5==0 else Q(1,n*n)) for j in range(start,start+5))
        assert v==1+Q(4,n*n);ct['physical_41_five_date_budgets']+=1
    return dict(bare_full_canonical=f'{exact.numerator}/{exact.denominator}',display_decimal=float(exact),rigorous_abs_error_to_exact_rational_lt='1e-73',bare_five_date_mass='1+4/1681')
out=grid();fft_proj();jackson();polynomial()
print(json.dumps(dict(finite_tests=ct,sharp_grids=out,literal_41=native(),scope='Positive and negative controls; surrogates do not evaluate the actual large-N canonical limit.'),indent=2,sort_keys=True))
