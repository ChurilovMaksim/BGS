#!/usr/bin/env python3
"""Independent finite flux, low-weight and Wishart aggregate controls.
Not a proof of native all-moment uniform integrability."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import factorial
import json
import numpy as np


def haar(n,rng):
    W=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q,R=np.linalg.qr(W)
    return Q*(np.diag(R)/abs(np.diag(R))).conj()[None,:]


def harm_mass(root,l,r):
    # Primitive at the endpoints, with no numerical integration or
    # crossing-angle phase unwrap. Re(1-conj(root)*exp(i theta))>0.
    return (r-l-2*(np.angle(1-root.conjugate()*np.exp(1j*r))-
                    np.angle(1-root.conjugate()*np.exp(1j*l))))/(2*np.pi)


def flux():
    rng=np.random.default_rng(1282038)
    worst=0.;vecworst=0.;cases=0;rootchecks=0
    for n,d in [(13,1),(23,2),(31,3),(44,4)]:
        for mode in range(3):
            # In a closed eigenbasis, impose dark coordinates and repeated
            # closed phases separately. Active compression formed literally.
            ndark=mode*2;na=n-ndark
            phases=np.sort(rng.uniform(0,2*np.pi,n))
            if mode==2: phases[:3]=phases[0]
            vals=np.exp(1j*phases)
            V=np.eye(n,dtype=complex)
            V[:na,:na]=haar(na,rng)
            U=V.conj().T@np.diag(vals)@V
            A=U[d:,d:]
            known_dark=vals[na:]
            if mode==2:
                # A closed triple can contribute extra dark roots when
                # d=1 or 2. Here algebraic d=1 case can be counted too.
                pass
            eig=np.linalg.eigvals(A)
            dark=eig[abs(eig)>=1-5.e-13]
            interior=eig[abs(eig)<1-5.e-13]
            assert len(dark)>=ndark
            for z in known_dark:
                assert min(abs(dark-z))<2.e-13
            xd=np.angle(dark)%(2*np.pi)
            for _ in range(80):
                l,r=np.sort(rng.uniform(0,2*np.pi,2))
                nc=np.count_nonzero((phases>=l)&(phases<r))
                nd=np.count_nonzero((xd>=l)&(xd<r))
                f=d*(r-l)/(2*np.pi)+sum(harm_mass(z,l,r) for z in interior)
                assert abs(f-(nc-nd))<=d+2.e-11
                worst=max(worst,abs(f-(nc-nd)));cases+=1
                # Independent matrix-log argument difference.
                def log_arg(t):
                    z=np.exp(1j*t)
                    G=np.linalg.inv(np.eye(n)-z*U.conj().T)[:d,:d]
                    zeta=np.linalg.eigvals(np.linalg.inv(G))
                    return float(np.sum(np.angle(zeta)))
                assert abs((log_arg(r)-log_arg(l))/np.pi-(f-(nc-nd)))<2.e-9
            for z in interior:
                y=-n*np.log(abs(z))
                if not .007<y<8: continue
                phi=np.angle(z)%(2*np.pi)
                i=int(phi*n/(2*np.pi))
                ids=np.floor(phases*n/(2*np.pi)).astype(int)==i
                E=V[:,:d]
                Z=n*(E[ids].conj().T@E[ids])
                G=np.linalg.inv(np.eye(n)-z*U.conj().T)[:d,:d]
                _,_,vh=np.linalg.svd(G-np.eye(d));v=vh[-1].conj()
                err=np.linalg.norm(G@v-v)
                assert err<1.e-8;vecworst=max(vecworst,float(err))
                if np.any(ids):
                    p=(1-abs(z)**2)/abs(vals[ids]-z)**2
                    alpha=float(np.min(p))/n
                    assert np.real(v.conj()@Z@v)<=1/alpha+1.e-7
                    assert np.min(np.linalg.eigvalsh(Z))<=1/alpha+1.e-7
                rootchecks+=1
    return cases,worst,rootchecks,vecworst


def aggregate():
    rng=np.random.default_rng(6382038)
    # Finite normalizer algebra checked over heterogeneous bins, including
    # empty bins and a block of size linear in ambient dimension.
    errors=[];controls=0
    for n in (71,127,241):
        for d in (1,3):
            ranks=[0,1,2,3,7,9,n-22,0]
            assert sum(ranks)==n
            for _ in range(30):
                G=(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))/np.sqrt(2)
                T=G.conj().T@G/n
                e,V=np.linalg.eigh(T);Ti=(V*e**(-.5))@V.conj().T
                difference=np.linalg.norm(T-np.eye(d),2)
                H=G@Ti
                assert np.linalg.norm(H.conj().T@H/n-np.eye(d))<1.e-12
                m=0;p=2;k=4
                raw=normed=0.
                for s in ranks:
                    W=G[m:m+s].conj().T@G[m:m+s]
                    Z=H[m:m+s].conj().T@H[m:m+s]
                    m+=s
                    if s<3:continue
                    B=W/s-np.eye(d)
                    C=Z/s-np.eye(d)
                    assert np.linalg.norm(C-Ti@(B-(T-np.eye(d)))@Ti)<1.e-12
                    raw+=s**p*np.sum(np.linalg.eigvalsh(B)**(2*k))/n
                    normed+=s**p*np.sum(np.linalg.eigvalsh(C)**(2*k))/n
                    if difference<=.5:
                        assert np.linalg.norm(C-B,2)<=10*difference*(1+np.linalg.norm(B,2))+1.e-12
                    controls+=1
                errors.append(abs(normed-raw))
    # Gaussian distance conditional: verify simple finite-dimension
    # cross-section formula and deterministically check the min-eigenvalue
    # event implies the column-distance certificate.
    d=3;s=7;C=.8;bad=0;counts=8000
    for _ in range(counts):
        B=(rng.normal(size=(s,d))+1j*rng.normal(size=(s,d)))/np.sqrt(2)
        W=B.conj().T@B
        delta=np.linalg.eigvalsh(W)[0]
        if delta>C:continue
        bad+=1
        distances=[]
        for j in range(d):
            Q=np.linalg.qr(np.delete(B,j,axis=1))[0]
            distances.append(np.linalg.norm(B[:,j]-Q@(Q.conj().T@B[:,j]))**2)
        assert min(distances)<=d*C+1.e-12
    bound=d*(d*C)**(s-d+1)/factorial(s-d+1)
    assert bad/counts<bound
    return controls,bad,counts


if __name__=='__main__':
    c,e,r,v=flux();q,b,n=aggregate()
    print(json.dumps({'arcs':c,'max_arc_flux':e,'actual_open_root_vectors':r,'max_root_residual':v,
        'heterogeneous_Wishart_blocks':q,'small_ball_observed':b,'small_ball_trials':n},sort_keys=True))
