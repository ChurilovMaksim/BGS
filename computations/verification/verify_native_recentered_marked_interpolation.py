#!/usr/bin/env python3
"""Finite independent controls for the native recentered marked interpolation.
No finite computation proves the asymptotic or evaluates the BGS limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction
from math import isqrt, pi
import numpy as np

R=(3,4,2,3); Ri=(3,-4,-2,3); I=(1,0,0,1)

def mul(L,Q):
    a,b,c,d=L; e,f,g,h=Q
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def pw(m):
    S=I; T=R if m>=0 else Ri
    for _ in range(abs(m)): S=mul(S,T)
    return S

def geometry(m):
    k=m//2; a,b,c,d=pw(m); A=(a-1,b,c,d-1); D=abs((a-1)*(d-1)-b*c)
    S=(0,8,4,0) if m%2==0 else (2,4,2,2); divisor=32 if m%2==0 else 4
    q=isqrt(D//divisor); assert D==divisor*q*q
    assert mul(A,pw(-k))==tuple(q*x for x in S)
    # Independent exact sum over the complete literal bounding rectangle.
    degree1=0
    for l in range(m):
        a,_,c,_=pw(l-k)
        degree1+=max(abs(u*a+v*c) for u in (-9,9) for v in (-9,9))
    assert degree1<=288*q
    return q,S,degree1


def kernel(d,N,s,j,limit=False):
    j=np.asarray(j,dtype=np.int64); x=j/float(d)
    if limit:
        return (-1.)**(j+1)*np.sinc(j/16)**2*np.sinc(j/(32*s))**(2*s)
    K=d//16; L=d//(32*s)
    def f(F): return (np.sinc(j*(F/d))/np.sinc(x))**2
    sign=(-1.)**j*(np.cos(pi*x) if d%2 else 1.)
    return -sign*f(K)*f(L)**s*f(N)


def finite_fft():
    for N,q,s in ((5,512,1),(7,513,2),(11,172,1),(5,521,3)):
        d=N*q; j=np.arange(-(d//2),(d+1)//2); assert len(j)==d; c=kernel(d,N,s,j)
        zero=np.flatnonzero(j==0)[0]; assert abs(c[zero]+1)<1e-14
        assert sum(abs(c))<=32 and np.max(abs(c[(j!=0)&(j%q==0)]))<3e-25
        K=d//40; roots=np.exp(2j*pi*j/d)
        # Nonconstant matrix unitary Laurent polynomial; compare matrices and
        # scalar intensities independently by direct sums over all nodes.
        A=np.array([[1,1j],[1j,1]],complex)/np.sqrt(2)
        B=np.array([[1,-1],[1,1]],complex)/np.sqrt(2)
        E=np.zeros((d,2,2),complex); E[:,0,0]=roots**K; E[:,1,1]=roots**(-K+2)
        F=A@E@B; Z=abs(np.trace(F,axis1=1,axis2=2)/2)**2
        assert np.linalg.norm(np.tensordot(c,F,axes=1))<2e-11 and abs(c@Z)<2e-11
        local=(abs(j)<=64*s)&(j!=0)
        tail=sum(abs(c[abs(j)>64*s])); assert tail<=32*4**(-s)
        assert np.linalg.norm(np.tensordot(c[local],F[local],axes=1)-F[zero],2)<tail+2e-11
        assert abs(c[local]@Z[local]-Z[zero])<tail+2e-11
        # Guard that the filter does NOT annihilate the Nyquist test.
        assert abs(c@np.cos(2*pi*(d//2)*j/d))>1.0
    print('PASS 4 full-grid FFT-independent matrix and squared-trace replays, off-pin cardinal zeros, L1/tail and deliberate Nyquist counterexample')


def powmod(M,k,N):
    out=I
    while k:
        if k%2: out=tuple(z%N for z in mul(out,M))
        M=tuple(z%N for z in mul(M,M)); k//=2
    return out


def checks_bare():
    for n in range(1,22):
        N=41**n; T=5*N//41; m=12*T
        # Form a finite exact native comparison bound; no giant floating matrices.
        assert powmod((3,2,4,3),m,N)==I and 5*N<=4*m<=7*N
        assert Fraction(m*N*117,100*10**80)<Fraction(2,10**12)
        # For odd N=41^n, 4j=0 mod N iff j=0 mod N; sample interior reps.
        assert all((4*j)%N for j in (1,2,N//2,N-1))
    print('PASS 21 exact native preasymptotic marker controls via modular Clifford closure + rational tau telescope; not an asymptotic estimate')


def native_linear_reply():
    # Direct native raw modulation-first formula as in TRACE1792. Test the first
    # Taylor derivative at beta=N*tau=0, not a numerically underresolved 1e-80
    # perturbation. An exact envelope for the literal beta was checked separately.
    N=41; x=np.arange(N); x0,y0=np.meshgrid(x,x,indexing='ij')
    M=np.exp(2j*pi*((-pow(8,-1,N)*(3*x0*x0-2*x0*y0+3*y0*y0))%N)/N)/np.sqrt(N)
    def DD(a,b):
        v=np.zeros((N,N),complex); v[x,(x+b)%N]=np.exp(2j*pi*((a*(x+pow(2,-1,N)*b))%N)/N)
        return v
    r={0:1,1:.5,-1:.5,7:-.5,-7:-.5,6:-.25,-6:-.25,8:-.25,-8:-.25}
    ph=(-3+4j)/5; support=[]
    for a in range(-9,10):
        for b in (-1,0,1):
            c=(.5*(abs(a)==7)+.1*r.get(a,0)-.1*(a==0)+(r.get(a-1,0)-r.get(a+1,0))/(200j)
               if b==0 else r.get(a,0)*ph**(-b)/200)
            if c: support.append((a,b,c))
    assert len(support)==32 and sum(abs(c) for _,_,c in support)<1.17
    assert np.linalg.norm(M@DD(1,0)@M.conj().T-DD(3,4))<3e-13
    assert np.linalg.norm(M@DD(0,1)@M.conj().T-DD(2,3))<3e-13
    worst=0.; worstw=0.; discrepancy=0.
    for m in (52,54,59,60,67,71):
        q,S,_=geometry(m); d=N*q; s=7; js=np.r_[np.arange(-64*s,0),np.arange(1,64*s+1)]
        c=kernel(d,N,s,js); cl=kernel(d,N,s,js,True); worstw=max(worstw,float(abs(c-cl).sum()))
        Mm=np.linalg.matrix_power(M,m); p=np.trace(Mm)/N
        coef=np.array([v*np.trace(DD(a,b)@Mm)/N for a,b,v in support])
        v0=(1j*m*coef.sum()); rows=np.zeros(len(js),complex); low=np.zeros_like(rows); low0=0j
        for l in range(m):
            A,_,C,_=pw(l-m//2)
            freq=np.array([float(Fraction(a*A+b*C,d)) for a,b,_ in support])
            wave=np.exp(2j*pi*np.outer(js,freq)); rows+=1j*wave@coef
            keep=np.abs(freq)<1/16; low+=1j*wave[:,keep]@coef[keep]; low0+=1j*coef[keep].sum()
        discrepancy=max(discrepancy,abs(c@rows-v0))
        e=abs(c@low-low0); ed=abs(c@(2*(p.conjugate()*low).real)-2*(p.conjugate()*low0).real)
        worst=max(worst,e,ed); assert e<2e-10 and ed<2e-10, (m,e,ed)
        if m==60:
            h=(S[0]%N,S[2]%N); marked=abs(np.trace(Mm)/N); unmarked=abs(np.trace(Mm@DD(-h[1],h[0]))/N)
            assert marked>1-2e-13 and unmarked<2e-13
    assert discrepancy>.1
    print('PASS 6 native N=41 canonical clocks: in-band trace/intensity first-Taylor modes, residual %.3e; finite-to-limit weight drift %.3e; whole derivative countercheck outside bandwidth gives %.3e' %(worst,worstw,discrepancy))
    # At N=41^2 all genuine *linear* coefficient frequencies are safely under the
    # notch. Test every separate harmonic, so no dense 1681x1681 trace convention
    # is needed to validate *any* matrix linear combination of those harmonics.
    N=41**2; m=(3*N)//2; k=m//2; a,b,cc,z=pw(m); q=isqrt(abs((a-1)*(z-1)-b*cc)//(32 if not m%2 else 4)); d=N*q
    s=5; js=np.r_[np.arange(-64*s,0),np.arange(1,64*s+1)]; weights=kernel(1,N,s,js,True)
    A,_,C,_=pw(-k); errors=[]; total=0
    for _ in range(m):
        f=[a*A+b*C for a,b,v in support]; assert all(16*abs(v)<d for v in f)
        t=np.array([v/d for v in f]); errors.append(float(np.max(abs(weights@np.exp(2j*pi*np.outer(js,t))-1))))
        A,C=3*A+4*C,2*A+3*C; total+=len(f)
    assert max(errors)<2e-10
    print('PASS native N=41^2, m=%d, all %d individual first-Taylor frequencies; local entire-band sampling residual %.3e'%(m,total,max(errors)))


if __name__=='__main__':
    for m in range(1,161): geometry(m)
    print('PASS 160 exact cat matrix/mesh recenterings and literal bounding-box frequency sums')
    finite_fft(); checks_bare(); native_linear_reply()
