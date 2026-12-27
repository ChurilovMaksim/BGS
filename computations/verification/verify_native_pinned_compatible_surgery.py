#!/usr/bin/env python3
"""Finite guards for the compatible pin interpolation and its regularity boundary.

Uses integer mesh checks, separate synthetic unitary-matrix/complex-spectrum
fixtures and deterministic controls. Does NOT compute the literal kicked pin,
verify an asymptotic by simulation, or formalize the analytic theorems.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import floor, isqrt, pi, sqrt
from fractions import Fraction
import numpy as np


def mul(L, R):
    a,b,c,d=L; e,f,g,h=R
    return a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h


def apply(L, x):
    a,b,c,d=L; p,q=x
    return a*p+b*q, c*p+d*q


def power(m):
    S=(1,0,0,1)
    for _ in range(m): S=mul(S,(3,4,2,3))
    return S


def mesh(m):
    a,b,c,d=power(m); A=(a-1,b,c,d-1); D=abs((a-1)*(d-1)-b*c)
    C=32 if m%2==0 else 4; q=isqrt(D//C)
    assert C*q*q==D and all(v%q==0 for v in A)
    return A,D,q


def exact_mesh_and_filter():
    for m in range(1,81): mesh(m)
    for q in range(16,257):
        J=q//8; k=q//2
        # Triangular coefficients have numerator J-|d| and denominator J².
        numer=[(k+d,J-abs(d)) for d in range(1-J,J)]
        assert sum(a for _,a in numer)==J*J and 0<J<q and q<=16*J
        assert all(q<=4*h<=3*q and a>0 for h,a in numer)
        # Exhaust *all* low harmonics: the weighted discrete sum is zero
        # iff no shifted Fourier mode is zero modulo q (all weights positive).
        for n in range(-((q-1)//4),(q-1)//4+1):
            assert all((n+h)%q for h,_ in numer)
        # Independent sampled L1 computation rather than frequency formulas.
        j=np.arange(q)[:,None]; u=np.arange(J)[None,:]
        f=abs(np.exp(2j*pi*j*u/q).sum(axis=1)/J)**2
        assert abs(f.sum()-q/J)<2e-12 and abs(f[0]-1)<1e-14
    print('PASS integer parity mesh: 80 clocks; guarded high-pass support, L1 and low harmonics: all 16<=q<=256')


def literal_grid_fixture(N,m,word=False):
    # Enumerate physical points directly; never generate primitive grid representatives
    # via the multiplicity to be tested. Then take *all* N² lifts into genuine decks.
    R=(3,4,2,3); A,D,_=mesh(m); deck=[(h,i) for h in range(N) for i in range(N)]
    physical=[(s,t) for s in range(D) for t in range(D) if all(b%D==0 for b in apply(A,(s,t)))]
    assert len(physical)==D
    kappa={h:0 for h in deck}
    for j in deck: kappa[tuple(a%N for a in apply(A,j))]+=1
    pts={h:[] for h in deck}
    for p in physical:
        base=apply(A,p)
        for j in deck:
            h=tuple((a//D+b)%N for a,b in zip(base,apply(A,j)))
            pts[h].append(tuple(t+D*s for t,s in zip(p,j)))
    assert all(len(rr)==D for rr in pts.values())
    GD=N*D
    for h,rr in pts.items():
        c=0; raw=[0,0]; u,v,r=4,7,5
        for x in rr:
            assert tuple(a%GD for a in apply(A,x))==tuple(D*z for z in h)
            p=tuple(a%D for a in x); central=p==(0,0); c+=central
            orb=p
            for _ in range(m):
                assert (orb==(0,0))==central
                orb=tuple(a%D for a in apply(R,orb))
            assert orb==p
            off=1+(p[0]+2*p[1])%11
            raw[0]+=(u if central else off)**r; raw[1]+=(v if central else off)**r
        assert c==kappa[h]
        assert Fraction(raw[0]-raw[1],D)==Fraction(kappa[h]*(u**r-v**r),D)
    if not word: return
    # Genuine projective Weyl transports and completely independent dense matrix-word
    # multiplication. Interior one-step fibres are synthetic, *not* the native kick.
    ix=np.arange(N); F=np.exp(2j*pi*np.outer(ix,ix)/N)/sqrt(N)
    def W(a,b):
        return np.diag(np.exp(2j*pi*a*ix/N))@np.roll(np.eye(N,dtype=complex),b,axis=0)
    WJ={(v,w):W(-w,v) for v,w in deck}
    pin=[np.diag(np.exp(1j*s*(ix-(N-1)/2))) for s in (0.32,1.1)]
    H={}
    def one(spec,z):
        p=tuple(a%D for a in z); j=tuple(a//D for a in z); key=(spec,p,j)
        if key in H: return H[key]
        if p==(0,0): val=pin[spec]
        else: val=np.diag(np.exp(1j*(.27+p[0]/D+2*p[1]/D)*ix))@F
        jr=tuple(a%N for a in apply(R,j)); H[key]=WJ[j]@val@WJ[jr].conj().T
        return H[key]
    X=[abs(np.trace(np.linalg.matrix_power(U,m)))**2 for U in pin]
    for h,rr in pts.items():
        sums=np.zeros((2,3))
        for x in rr:
            out=[]
            for i in (0,1):
                z=x; mat=np.eye(N,dtype=complex)
                for _ in range(m):
                    mat=mat@one(i,z); z=tuple(a%GD for a in apply(R,z))
                out.append(mat@WJ[h]); intensity=abs(np.trace(out[-1]))**2
                sums[i,:]+=np.array([intensity**r for r in (1,2,3)])
                if all(a%D==0 for a in x): assert abs(intensity-X[i])<3e-12
            if any(a%D for a in x): assert np.array_equal(*out)
        for r in (1,2,3):
            assert abs((sums[0,r-1]-sums[1,r-1])/D-kappa[h]*(X[0]**r-X[1]**r)/D)<3e-10


def synthetic_spectrum():
    N=41**3; M=41; K=3; alpha=.37/N; jv=np.arange(1,K+1); s=np.arange(M)
    target=np.array([.12+.08j,-.18+.1j,.16-.09j])
    roots=alpha+2*pi*np.arange(N)/N; reserve=np.arange(M)*(N//M); theta=roots[reserve]
    eplus=np.exp(2j*pi*jv[:,None]*s[None,:]/M); eminus=eplus.conj()
    profiles=[]; wconst=[]
    clocks=np.arange((5*N+3)//4,7*N//4+1); w=16*np.maximum(0,1-4*abs(clocks/N-1.5))**2
    for b in (.0,.7,1.1):
        k=floor(sqrt(b*N)); idx=np.arange(1,k+1); assert not np.intersect1d(idx,reserve).size
        tmp=roots.copy(); t0=(roots[idx].mean() if k else 0.)
        if k: tmp[idx]=t0+np.linspace(-.9,.9,k)*N**-3
        p0=np.exp(1j*jv[:,None]*tmp[None,:]).sum(axis=1)
        a=(target-p0)*np.exp(-1j*jv*alpha)/(1j*jv*M)
        z=np.zeros(K,dtype=complex)
        for it in range(60):
            d=2*(z@eminus).real
            G=(eplus*np.expm1(1j*jv[:,None]*d[None,:])).sum(axis=1)/(1j*jv*M)
            nz=a-G+z
            if np.linalg.norm(nz-z,1)<2e-16: z=nz; break
            z=nz
        else: raise AssertionError('Fourier reserve correction did not converge')
        d=2*(z@eminus).real; tmp[reserve]+=d
        assert abs(d.sum())<8e-15 and abs((tmp-roots).sum())<3e-13
        low=np.exp(1j*jv[:,None]*tmp[None,:]).sum(axis=1)
        assert max(abs(low-target))<3e-11
        # Evaluate the entire canonical band in batches using only the altered sites;
        # separately check five direct full-N matrix spectra sums as an anti-alias control.
        def high(ms):
            u=ms[:,None]; reserve_delta=(np.exp(1j*u*theta)*np.expm1(1j*u*d)).sum(axis=1)
            if not k: return reserve_delta
            # Replace subtractive enumeration of the removed k-string with its
            # independent geometric-series expression centered at the mean.
            removed=np.exp(1j*ms*t0)*np.sin(pi*ms*k/N)/np.sin(pi*ms/N)
            assert max(abs(removed))<=sqrt(2)+2e-10
            added=np.exp(1j*u*tmp[idx]).sum(axis=1)
            return added-removed+reserve_delta
        v=np.concatenate([high(clocks[a:a+192]) for a in range(0,len(clocks),192)])
        for j in np.linspace(0,len(clocks)-1,5,dtype=int):
            assert abs(np.exp(1j*clocks[j]*tmp).sum()-v[j])<2e-6
        assert max(abs(abs(v)-k))<=sqrt(2)+2*M+k/N**2*2
        profiles.append(float(np.dot(w,abs(v)**2)/N**2)); wconst.append(max(abs(low-target)))
    print('PASS synthetic N=41^3; exact-prefix construction numerically replayed on 3 band levels, 3 complex prefix degrees, all %d high clocks; direct prefix residual max %.2e' %(len(clocks),max(wconst)))
    print('Synthetic finite canonical values for b=0,.7,1.1: '+', '.join('%.7f'%x for x in profiles)+' (illustration only)')


if __name__=='__main__':
    exact_mesh_and_filter()
    for n in (3,5,7):
        for m in (1,2,3): literal_grid_fixture(n,m,word=n==3)
    print('PASS exhaustive exact integer compatible grids: N=3,5,7; m=1,2,3; all decks. Independent dense Weyl word contrasts: N=3, m=1,2,3, degrees 1,2,3.')
    synthetic_spectrum()
