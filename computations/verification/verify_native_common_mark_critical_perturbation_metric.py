#!/usr/bin/env python3
"""Finite algebra/numerical checks of common-mark second order perturbation (not the native asymptotic gap).
Fixed seeded complex QR matrices of odd dimensions, normalized HS; check all 16 degree-two type
assignments, both orientations and diagonal-gauge nullspace, independent full compressed spectra.
"""
import sys
if not __debug__:
    raise SystemExit('optimized mode refused')
import itertools as it
import numpy as np
import scipy.linalg as la


def check(cond, message):
    if not cond:
        raise RuntimeError(message)


def nrm(a):
    return np.sqrt(np.vdot(a, a).real/a.shape[0])


def random_u(n, rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=la.qr(a)
    return q @ np.diag(np.diag(r)/np.abs(np.diag(r)))


def charge_idx(n,p,q):
    I=np.array(list(it.product(range(n),repeat=p+q)),dtype=int)
    return I[(I[:,:p].sum(1)-I[:,p:].sum(1))%n==0]


def product_block(mats,I):
    out=np.ones((len(I),len(I)),complex)
    for k,A in enumerate(mats): out*=A[I[:,k,None],I[None,:,k]]
    return out


def invvecs(n,r,I):
    perms=list(it.permutations(range(r)))
    E=np.column_stack([np.all(I[:,r:]==I[:,list(s)],axis=1)*n**(-r/2) for s in perms])
    return perms,E


def gamma(U,D):
    n=len(U); P0=np.ones((n,n))/n; C=abs(U)**2
    x=la.solve(np.eye(n)-C+P0,np.diag(U@D@U.conj().T).real)
    g=nrm(D)**2/2+np.vdot(np.diag(D),x).real/n
    z=U@(D+np.diag(x))@U.conj().T
    residual=z-np.diag(np.diag(z))
    check(abs(g-nrm(residual)**2/2)<2e-12,'positive gauge norm identity')
    check(g>=-2e-12 and abs(x.sum())<2e-10,'nonnegativity and centering')
    return g,x


def deriv_blocks(U,D,I,bits,r):
    n=len(U); A=[U]*r+[U.conj()]*r
    du=1j*U@D; d2u=-U@D@D/2
    dA=[du]*r+[du.conj()]*r; d2A=[d2u]*r+[d2u.conj()]*r
    indices=[k for k,b in enumerate(bits) if b]
    z=np.zeros((len(I),len(I)),complex); B1=z.copy(); B2=z.copy()
    for j in indices:
        a=A.copy();a[j]=dA[j];B1+=product_block(a,I)
        a=A.copy();a[j]=d2A[j];B2+=product_block(a,I)
    for j,k in it.combinations(indices,2):
        a=A.copy();a[j]=dA[j];a[k]=dA[k];B2+=product_block(a,I)
    return B1,B2


def exact_block(U,D,I,bits,r,eps):
    V=U@la.expm(1j*eps*D)
    A=[(V if b else U) for b in bits[:r]]+[(V if b else U).conj() for b in bits[r:]]
    return product_block(A,I)


def main():
    rng=np.random.default_rng(20261228)
    algebra=0; gaugechecks=0; unbalchecks=0; spectralchecks=0
    maxdiag=0.; maxscaledoff=0.; maxKerror=0.
    for n in (3,5,7,9):
        U=random_u(n,rng);raw=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));D=(raw+raw.conj().T)/2;D-=np.trace(D)/n*np.eye(n);D/=max(la.norm(D,2),1)
        d=rng.integers(-2,3,n).astype(float);d-=d.mean();H=np.diag(d);Dg=U.conj().T@H@U-H
        g,x=gamma(U,D);gg,xg=gamma(U,Dg)
        check(abs(gg)<3e-12 and np.max(abs(xg-d))<2e-11,'pure gauge x and gamma');gaugechecks+=1
        Dc=(U+U.conj().T)/2; Dc-=np.trace(Dc)/n*np.eye(n)
        gc,_=gamma(U,Dc);check(gc+1e-12>=nrm(Dc)**2/2,'commuting direction lower bound');gaugechecks+=1
        for r in (1,2):
            I=charge_idx(n,r,r);perms,E=invvecs(n,r,I);G=E.conj().T@E;Pi=E@la.solve(G,E.conj().T);J=np.eye(len(I))-Pi
            B0=product_block([U]*r+[U.conj()]*r,I)
            check(la.norm(B0@E-E)<2e-11 and la.norm(B0.conj().T@E-E)<2e-11,'native invariant vectors')
            lu,piv=la.lu_factor(np.eye(len(I))-B0+Pi)
            for bits in it.product((0,1),repeat=2*r):
                b=np.array([sum(bits[s[j]]!=bits[r+j] for j in range(r)) for s in perms])
                B1,B2=deriv_blocks(U,D,I,bits,r)
                check(la.norm(E.conj().T@B1@E)<3e-11,'zero first derivative')
                X=la.lu_solve((lu,piv),J@B1@E)
                H2=E.conj().T@(B2@E+B1@X)
                err=np.max(abs(np.diag(H2)+g*b));maxdiag=max(maxdiag,err)
                check(err<1e-10, f'bad exact effective diagonal n={n},r={r},bits={bits}')
                off=H2-np.diag(np.diag(H2));maxscaledoff=max(maxscaledoff,n*np.max(abs(off)))
                K=la.solve(G,H2);pred=np.diag(-g*b)
                maxKerror=max(maxKerror,n*la.norm(K-pred,2));algebra+=1
                if n<=5 and bits in ((1,0) if r==1 else (1,0,0,1), (0,1) if r==1 else (1,1,1,0)):
                    ks=la.eigvals(K)
                    errors=[]
                    for ep in (.02,.01,.005):
                        ev=la.eigvals(exact_block(U,D,I,bits,r,ep));near=ev[np.argsort(abs(ev-1))[:len(perms)]]
                        scaled=(near-1)/ep**2
                        errors.append(min(max(abs(scaled-np.array(order))) for order in it.permutations(ks)))
                    check(errors[-1]<max(2e-5,0.65*errors[0]),f'second-order eigenvalues {errors}');spectralchecks+=1
            # Gauge is second-order invisible on every mismatched type, in arbitrary degree up to 2.
            bits=(1,)*r+(0,)*r; B1,B2=deriv_blocks(U,Dg,I,bits,r)
            K=la.solve(G,E.conj().T@(B2@E+B1@la.lu_solve((lu,piv),J@B1@E)))
            check(la.norm(K)<1e-10,'second-order gauge invisibility');gaugechecks+=1
        for p,q in ((1,0),(2,0),(2,1),(1,2)):
            I=charge_idx(n,p,q);U0=product_block([U]*p+[U.conj()]*q,I)
            # Direct charge-zero projection norms and orbit-orthogonality cardinal are finite checks.
            check(la.norm(U0,2)<=1+1e-11,'unbalanced compression contraction')
            j=np.arange(n)//1; seen={(p-q)*int(x)%n for x in j}
            import math
            check(len(seen)==n//math.gcd(n,p-q),'unbalanced Weyl charge count');unbalchecks+=1
    check(maxscaledoff<40 and maxKerror<80,'bounded r=2 scaled off-diagonal envelope')
    print(f'PASS effective diagonal cases={algebra}, gauge/commuting={gaugechecks}, unbalanced charges={unbalchecks}, independent spectra={spectralchecks}')
    print(f'max exact-diagonal residual={maxdiag:.3g}; max N*offdiag={maxscaledoff:.6g}; max N*generator error={maxKerror:.6g}')
    print('Finite seeded QR tests only; actual fixed-degree gap is inherited TRACE2053, not proved by replay.')

if __name__=='__main__': main()
