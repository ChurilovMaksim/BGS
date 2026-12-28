#!/usr/bin/env python3
"""Expanded finite fixed-order controls for collective log gap and marked moments.

Exact independent-pair coherent ambiguity covariance (entangled coefficients),
simultaneous-chord log Jensen, all permutation-chart overlap combinatorics,
and iid one-coordinate phase projection mixed moment trace identities.
These are finite ingredient checks, not numerical proofs of asymptotic gaps.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product, permutations
from math import factorial
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def W(n,a,b):
    js=np.arange(n,dtype=np.int64); inv2=pow(2,-1,n)
    out=np.zeros((n,n),complex)
    out[js,(js+a)%n]=(-1)**(a*b)*np.exp(2j*np.pi*((b*(js+inv2*a))%n)/n)
    return out


def mode_product(t,M,axis):
    return np.moveaxis(np.tensordot(M,t,axes=(1,axis)),0,axis)


def coherent_covariance():
    rng=np.random.default_rng(5171);worst=0.;cases=0
    for n,r in ((3,1),(3,2),(3,3),(3,4),(5,1),(5,2)):
        labels=list(product(range(n),repeat=2));D=n*n
        js=np.arange(n)-n//2
        g=sum(np.exp(-np.pi*(js+a*n)**2/n) for a in range(-5,6));g=np.roll(g,-n//2)
        g=g/np.linalg.norm(g)
        Ws=[W(n,*k) for k in labels];psi=np.stack([a@g for a in Ws])
        amps=rng.normal(size=(D,)*r)+1j*rng.normal(size=(D,)*r)
        amps/=np.linalg.norm(amps)
        probs=abs(amps)**2
        for _ in range(5):
            diffs=[labels[int(rng.integers(D))] for __ in range(r)]
            aa=amps.copy();pp=probs.copy()
            for j,(d1,d2) in enumerate(diffs):
                M=np.empty((D,D),complex)
                for idx,(a,b) in enumerate(labels):
                    idx2=((a-d1)%n)*n+(b-d2)%n
                    M[idx,:]=[np.vdot(psi[idx],Wv@psi[idx2]) for Wv in Ws]
                aa=mode_product(aa,M,j)
                # n=0 row is the unshifted ambiguity, up to phase.
                ref=abs(M[0,:])**2/n
                require(abs(np.sum(ref)-1)<1e-12,'reference ambiguity probability')
                pp=mode_product(pp,ref[None,:],j)
            empirical=np.linalg.norm(aa)**2/n**(3*r)
            expected=float(np.real(pp.ravel()[0]))
            error=abs(empirical-expected);worst=max(worst,error);cases+=1
            require(error<2e-12,'exact independent r-pair coherent ambiguity convolution')
    return {'cases':cases,'maximum_abs_error':worst}


NORMALS=[np.array([1.,0.]),np.array([0.,1.]),np.array([1.,1.])/np.sqrt(2),
         np.array([1.,-1.])/np.sqrt(2)]
S0=.001
def shears(z):
    out=[]
    for n in NORMALS:
        b=np.array([-n[1],n[0]])
        n0=n*(np.sqrt(2) if np.count_nonzero(n)>1 else 1)
        for phase in (0,np.pi/2):
            for sign in (-1,1):
                s=sign*S0*np.cos(2*np.pi*np.dot(n0,z)+phase)
                out.append(np.eye(2)+s*np.outer(b,n))
    return np.array(out)


def multi_jensen():
    rng=np.random.default_rng(5172);worst=1.;cases=0
    for r in (1,2,3,5,8,12):
        for _ in range(1000):
            weights=rng.random(r);weights/=weights.sum()
            ratio=[]
            for j in range(r):
                z=rng.random(2);v=rng.normal(size=2);v/=np.linalg.norm(v)
                ratio.append(np.linalg.norm(shears(z)@v,axis=1))
            ratio=np.array(ratio)
            lhs=.5*np.log(np.sum(weights[:,None]*ratio**2,axis=0))
            rhs=np.sum(weights[:,None]*np.log(ratio),axis=0)
            require(np.min(lhs-rhs)>-1e-14,'all-order combined chord logarithmic Jensen')
            g=float(np.mean(lhs));worst=min(worst,g);cases+=1
            require(g>S0*S0/32,'uniform averaged all-r log stretch')
    return {'cases':cases,'minimum_log_stretch':worst}


def permutation_charts():
    rng=np.random.default_rng(5173);cases=0;maxcharts=0
    for r in (1,2,3,4,5,6):
        for _ in range(40):
            # Include all-coincident and multiple paired-diagram intersections.
            nc=int(rng.integers(1,r+1));labels=rng.integers(0,nc,size=r)
            coords=np.array([(i/8.,(3*i%8)/8.) for i in range(nc)])
            target=labels[rng.permutation(r)]
            zeros=0
            for pi in permutations(range(r)):
                if all(labels[i]==target[pi[i]] for i in range(r)):
                    zeros+=1
                else:
                    d=coords[labels]-coords[target[list(pi)]]
                    d-=np.round(d)
                    R=np.linalg.norm(d)
                    require(R>=1/8,'any incompatible diagram contains separated pair')
            exact=1
            for c in set(labels):
                exact*=factorial(int(np.count_nonzero(labels==c)))
            require(zeros==exact,'number of pairing charts at multiplicity pattern')
            cases+=1;maxcharts=max(maxcharts,zeros)
    return {'cases':cases,'max_coincident_permutation_charts':maxcharts}


def rep(Y,p,q):
    out=np.ones((1,1),complex)
    for _ in range(p):
        out=np.kron(out,Y)
    for _ in range(q):
        out=np.kron(out,Y.conj())
    return out


def projector_mask(n,p,q):
    tuples=np.array(list(product(range(n),repeat=p+q)),int)
    charges=np.sum(tuples[:,:p],axis=1)-np.sum(tuples[:,p:],axis=1)
    return charges%n==0


def marked_mixed_moments():
    rng=np.random.default_rng(5174);worst=0.;projworst=0.;cases=0
    orders=[(1,0),(0,1),(2,0),(0,2),(1,1),(2,1),(1,2),(3,0),(0,3),(2,2),(3,1),(1,3)]
    for n in (3,5):
        U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
        for p,q in orders:
            mask=projector_mask(n,p,q)
            require(np.count_nonzero(mask)==n**(p+q-1),'exact unbalanced total-congruence rank')
            # Average diagonal of R(Z)^m explicitly, all charges.
            d0=np.diag(rep(Z,p,q))
            mean=sum(d0**m for m in range(n))/n
            projworst=max(projworst,float(np.max(abs(mean-mask))))
            require(np.max(abs(mean-mask))<1e-12,'exact finite character projector')
            A=rep(U,p,q)[np.ix_(mask,mask)]
            for d in (1,2,3):
                direct=0j
                for marks in product(range(n),repeat=d):
                    Y=np.eye(n,dtype=complex)
                    for m in marks:
                        Y=np.linalg.matrix_power(Z,m)@U@Y
                    v=np.trace(Y)
                    direct+=v**p*v.conjugate()**q/n**d
                folded=np.trace(np.linalg.matrix_power(A,d))
                error=abs(direct-folded);worst=max(worst,error);cases+=1
                require(error<2e-11,'iid actual phase-mark mixed trace projector identity')
    return {'cases':cases,'max_abs_moment_error':worst,'max_character_projector_error':projworst}


def unbalanced_loss():
    rng=np.random.default_rng(5175);worst=0.;cases=0
    for n in (3,5):
        U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        Z=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
        for p,q in ((1,0),(0,1),(2,1),(1,2),(3,0)):
            Wp=rep(U,p,q);D0=rep(Z,p,q);mask=projector_mask(n,p,q)
            for _ in range(5):
                v=(rng.normal(size=len(mask))+1j*rng.normal(size=len(mask)))*mask
                v/=np.linalg.norm(v)
                x=Wp@v;y=x*mask;l1=np.linalg.norm(x-y)
                w2=Wp@y;y2=w2*mask;l2=np.linalg.norm(w2-y2)
                L=1-np.linalg.norm(y2)**2
                require(abs(L-(l1*l1+l2*l2))<2e-12,'unbalanced state projection loss sum')
                for j in (0,1,2):
                    Wj=np.linalg.matrix_power(Wp,j);Dj=Wj.conj().T@D0@Wj
                    for m in range(n):
                        e=np.linalg.norm(np.linalg.matrix_power(Dj,m)@v-v)
                        require(e<=2*np.sqrt(2*L)+1e-11,'actual all-power state fixing')
                        if L>1e-12:
                            worst=max(worst,float(e/np.sqrt(L)))
                        cases+=1
    return {'cases':cases,'maximum_defect_over_sqrt_loss':worst}


def gaussian_moments():
    # Finite angular quadrature (exact on these nonzero integer harmonics)
    # and Gauss-Laguerre polynomial quadrature for the radial moment.
    nodes,weights=np.polynomial.laguerre.laggauss(24)
    angles=np.exp(2j*np.pi*np.arange(32)/32)
    cases=0;worst=0.
    for p,q in product(range(7),repeat=2):
        radial=np.sum(weights*nodes**((p+q)/2))
        value=radial*np.mean(angles**p*angles.conj()**q)
        exact=factorial(p) if p==q else 0
        err=abs(value-exact);cases+=1;worst=max(worst,float(err))
        require(err<5e-9,'circular complex Gaussian mixed moment')
    return {'cases':cases,'maximum_error':worst}


if __name__=="__main__":
    print(json.dumps({'coherent_covariance':coherent_covariance(),'multi_jensen':multi_jensen(),
                      'permutation_charts':permutation_charts(),'mixed_moments':marked_mixed_moments(),
                      'unbalanced_loss':unbalanced_loss(),'gaussian_moments':gaussian_moments(),
                      'status':'PASS'},sort_keys=True))
