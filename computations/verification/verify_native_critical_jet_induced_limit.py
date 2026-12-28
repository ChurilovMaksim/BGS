#!/usr/bin/env python3
"""Independent finite induced-sector, central phase, marked covariance and
native first-critical controls. Does not verify an asymptotic norm theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import json
import numpy as np


def norm(a):
    return float(np.linalg.norm(a, 2))


def unit_err(a):
    return norm(a.conj().T@a-np.eye(a.shape[1]))


def shift_matrix(G, action):
    ix={g:i for i,g in enumerate(G)}
    out=np.zeros((len(G),len(G)),complex)
    for i,g in enumerate(G): out[ix[action(g)],i]=1
    return out


def heis(p):
    def mul(g,h):
        u,v,w=g; x,y,z=h
        return ((u+x)%p,(v+y)%p,(w+z+u*y)%p)
    def corr(g,a): return (g[2]+g[0]*a[1])%p
    def move(g,a): return ((g[0]+a[0])%p,(g[1]+a[1])%p)
    G=list(product(range(p),repeat=3))
    Q=list(product(range(p), repeat=2))
    ix={g:i for i,g in enumerate(G)}; iq={a:i for i,a in enumerate(Q)}
    omega=np.exp(2j*np.pi/p); ident=(0,0,0);c0=(0,0,1)
    markers=np.array([.1+.2j*(a[0]-1)+.07*(a[1]+1)**2 for a in Q])
    D=np.diag([markers[iq[g[:2]]] for g in G])
    elem=[(1,0,1),(0,1,1),(1,p-1,0),c0]
    L=[shift_matrix(G,lambda h,g=g:mul(g,h)) for g in elem]
    def polynomial(u,d):
        A,B,C,Z=u
        return np.block([[d@A+.31*Z,B-.17j*C@d.conj().T],
                         [C.conj().T@d-.43*B@A,Z@d+.2j*A.conj().T]])
    phys=polynomial(L,D)
    norms=[];inter_err=0.;gauge_err=0.
    # Integer test of the composition law for every acting pair and source.
    cases=0
    for g,h in product(G,repeat=2):
        for a in Q:
            assert corr(mul(g,h),a)==(corr(g,move(h,a))+corr(h,a))%p
            cases+=1
    assert corr(ident,(0,0))==0
    rng=np.random.default_rng(20261228+p)
    shift_z=rng.integers(0,p,size=len(Q)).tolist()
    Fourier=[]
    for k in range(p):
        J=np.zeros((len(G),len(Q)),complex)
        for j,a in enumerate(Q):
            for z in range(p): J[ix[a+(z,)],j]=omega**(-k*z)/np.sqrt(p)
        Fourier.append(J)
        assert unit_err(J)<4.e-14
        U=[];gauge=np.diag([omega**(k*h) for h in shift_z])
        for g,l in zip(elem,L):
            B=np.zeros((len(Q),len(Q)),complex)
            Bprime=B.copy()
            for j,a in enumerate(Q):
                h=iq[move(g,a)];z=corr(g,a)
                B[h,j]=omega**(k*z)
                Bprime[h,j]=omega**(k*((z+shift_z[j]-shift_z[h])%p))
            e=norm(l@J-J@B);inter_err=max(inter_err,e)
            assert e<5.e-14 and unit_err(B)<5.e-14
            e=norm(Bprime-gauge.conj().T@B@gauge)
            assert e<3.e-14;gauge_err=max(e,gauge_err);U.append(B)
        # A non-split extension: dropping the cocycle would turn this
        # commutator into I even in a nontrivial character sector.
        c=U[0]@U[1]@U[0].conj().T@U[1].conj().T
        assert norm(c-omega**k*np.eye(len(Q)))<4.e-14
        if k==1: assert norm(c-np.eye(len(Q)))>1
        PF=polynomial(U,np.diag(markers));J2=np.kron(np.eye(2),J)
        assert norm(phys@J2-J2@PF)<9.e-14
        norms.append(norm(PF))
    W=np.concatenate(Fourier,axis=1)
    assert unit_err(W)<7.e-14
    assert abs(norm(phys)-max(norms))<5.e-13
    # Character restriction, not unrestricted regular group norm: an
    # omitted central sector's spectral filter is exactly zero in all
    # chosen character fibers yet has full norm one on the full group.
    cut=1; projector=sum(omega**(-cut*z)*np.linalg.matrix_power(L[-1],z)
                         for z in range(p))/p
    excluded=[k for k in range(p) if k!=cut]
    assert abs(norm(projector)-1)<5.e-14
    assert max(norm(projector@Fourier[k]) for k in excluded)<5.e-14
    assert norm(projector@Fourier[cut]-Fourier[cut])<5.e-14
    return cases,inter_err,gauge_err


def changing_fibers():
    # Finite three-lamp model: the last layer is now normal abelian, not
    # central. Conjugation rotates its three position-evaluation characters.
    p=3;r=3
    lamps=list(product(range(p),repeat=r))
    zero=(0,)*r;Q=list(range(r));G=list(product(lamps,Q))
    ig={g:i for i,g in enumerate(G)}
    def rot(y,j): return tuple(y[(i-j)%r] for i in Q)
    def plus(y,z): return tuple((a+b)%p for a,b in zip(y,z))
    def mul(g,h): return plus(g[0],rot(h[0],g[1])),(g[1]+h[1])%r
    gs=[((1,2,0),0),(zero,1),((1,0,1),2)]
    ls=[shift_matrix(G,lambda h,g=g:mul(g,h)) for g in gs]
    f=np.array([.3+.1j,-.4+.2j,.9-.3j],complex)
    roots=np.exp(2j*np.pi*np.arange(p)/p)
    weights=[];err=0.
    for x in Q:
        J=np.zeros((len(G),r),complex)
        for a in Q:
            for n in lamps:
                # Right-coordinate central Fourier weight; sigma(a)l is
                # (rot_a(l),a), not (l,a) for this nonsplit-coordinate probe.
                J[ig[mul((zero,a),(n,0))],a]=roots[-n[x]%p]/np.sqrt(len(lamps))
        assert unit_err(J)<5.e-14
        Pi=np.diag([f[(x+a)%r] for a in Q])
        U=[]
        for g,l in zip(gs,ls):
            B=np.zeros((r,r),complex)
            for a in Q:
                b=(g[1]+a)%r
                B[b,a]=roots[rot(g[0],-b)[x]]
            e=norm(l@J-J@B);err=max(err,e)
            assert e<4.e-14
            covariance=np.diag([f[(x+a-g[1])%r] for a in Q])
            assert norm(B@Pi@B.conj().T-covariance)<5.e-14
            U.append(B)
        assert norm(U[0]-np.diag([roots[gs[0][0][(x+a)%r]] for a in Q]))<1.e-14
        # At a single base point, the distinguished-coordinate state need
        # not be a trace. Haar-base averaging restores equal diagonals.
        T=U[0]@Pi+(.2+.3j)*Pi@U[1]+.7*U[2].conj().T@Pi
        weights.append(np.diag(np.linalg.matrix_power(T.conj().T@T,3)).real)
    W=np.stack(weights)
    assert np.ptp(W[0])>.01 and np.ptp(W.sum(axis=0))<1.e-12
    return err


def native_control():
    # At t=s/N the native kick is e^(is A_N), and every phase-space
    # multiplier commutes with it in the limiting d=1 fiber model.
    # For q-position character U, exact banded finite A_N gives the
    # independent unitary Duhamel estimate ||[K,U]||<= |s| ||[A,U]||.
    s=1.4;errs=[];constants=[]
    for n in (41,83,127,193):
        x=np.arange(n);q=x/n;z=np.exp(2j*np.pi*q)
        def r(y): return (1-np.cos(14*np.pi*y))*(1+np.cos(2*np.pi*y))
        araw=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-.1
        A=np.diag(araw).astype(complex)
        A[x,(x+1)%n]+=r(q+.5+.5/n)*(-3-4j)/1000
        A[x,(x-1)%n]+=r(q+.5-.5/n)*(-3+4j)/1000
        assert norm(A-A.conj().T)<1.e-14
        e,V=np.linalg.eigh(A);K=(V*np.exp(1j*s*e))@V.conj().T
        err=norm(K*z[None,:]-z[:,None]*K)
        deriv=norm(A*z[None,:]-z[:,None]*A)
        # max r <=4, each offdiagonal <=.02, each cyclic increment <=2pi/N.
        assert err<=abs(s)*deriv+5.e-14 and n*deriv<=.08*np.pi+1.e-12
        errs.append(err);constants.append(n*err)
    assert errs[-1]<errs[0]/3 and min(constants)>.05
    return errs


def main():
    H=[heis(p) for p in (3,5)]
    print(json.dumps({'integer_induction_composition_cases':sum(h[0] for h in H),
                      'dense_central_fiber_error_max':max(h[1] for h in H),
                      'section_gauge_error_max':max(h[2] for h in H),
                      'noncentral_induction_error_max':changing_fibers(),
                      'native_critical_d1_marked_commutators':native_control(),
                      'scope':'finite kernels and native small matrices only'},
                     sort_keys=True))


if __name__=='__main__': main()
