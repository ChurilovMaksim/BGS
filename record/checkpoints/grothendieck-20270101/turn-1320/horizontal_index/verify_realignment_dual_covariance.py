#!/usr/bin/env python3
"""Finite realignment, dual Hellinger and exact-factor spectral guards."""
import numpy as np
import json
from verify_soft_covariance_ambient_killing_quantile import basis,haar,cas,sqrtm
rng=np.random.default_rng(411004)
C={}; E={}
def check(label,x,scale=1,tol=3e-8):
    C[label]=C.get(label,0)+1; x=float(x); scale=max(1.,float(scale)); E[label]=max(E.get(label,0.),max(0.,x/scale))
    if x>tol*scale: raise RuntimeError(f'{label} {x} {scale}')
def n2(x): return float(np.vdot(x,x).real)
def fullbasis(n): return np.concatenate([[np.eye(n,dtype=complex)],basis(n)])
def op(B,X): return np.einsum('iab,jba->ij',B,X).real/B.shape[1]
def realign(B,Q):
    # use physical standard matrix units superoperator then transform onto orthonormal Hermitian basis
    A=np.einsum('ij,iab,jcd->acbd',Q,B,B,optimize=True)
    # Φ(X)_{a d}=sum_{b c} A_{a c b d} X_{b c}
    vals=np.einsum('acbd,kbc->kad',A,B,optimize=True)
    return op(B,vals)
def psd(d):
    X=rng.normal(size=(d,d)); Q=X@X.T; Q/=np.trace(Q); Q[0,:]=0; Q[:,0]=0; return Q/np.trace(Q)
def absop(F):
    w,v=np.linalg.eigh(F); return (v*abs(w))@v.T
def main():
    for n in [2,3,4,5]:
        B=fullbasis(n); d=len(B)
        for _ in range(10):
            Q=psd(d); R=psd(d); P=realign(B,Q); P2=realign(B,R)
            check('selfadjoint_realignment',n2(P-P.T))
            check('realignment_norm',abs(n2(P)-n*n*n2(Q)))
            check('realignment_difference',abs(n2(P-P2)-n*n*n2(Q-R)))
            S=cas(B,Q); M=np.linalg.eigvalsh(S)[-1]
            check('scalar_image',n2(P[:,0]-np.einsum('iab,ba->i',B,S).real/n))
            check('traceless_cp_trace',abs(np.trace(P)))
            check('op_bound',np.max(abs(np.linalg.eigvalsh(P)))-M)
            P0=P.copy(); P0[0,:]=0; P0[:,0]=0; t=n2(P0)
            check('scalar_removal_mass',n2(P-P0)-2*M*M)
            U=haar(n); A=op(B,np.array([U@b@U.conj().T for b in B])); Up=A@P@A.T; Qp=A@Q@A.T
            check('equivariance',n2(realignment_safe(B,Qp)-Up))
            h=n2(A@sqrtm(Q)@A.T-sqrtm(Q)); Qd=(P0@P0)/t; W=absop(P0)/np.sqrt(t)
            hd=n2(A@W@A.T-W); L=np.linalg.eigvalsh(Q)[-1]
            check('dual_h_bound',hd-4*n*n*L*h/t)
            check('dual_op_cap',np.linalg.eigvalsh(Qd)[-1]-M*M/t)
            check('dual_effective_rank',t/M**2-1/n2(Qd))
            # general non-monotone Lipschitz filter
            w,v=np.linalg.eigh(P0); f=np.maximum(abs(w)-.05,0); F=(v*f)@v.T; tf=n2(F)
            if tf>1e-12:
                hf=n2(A@F@A.T-F)/tf; check('filtered_h_bound',hf-4*n*n*L*h/tf)
            # commutator energy exact formula on random covariances
            sr=cas(B,R); Cmat=np.array([[1j*(a@b-b@a) for b in B] for a in B]); comm=np.einsum('ij,kl,ikab,jlab->',Q,R,Cmat,Cmat.conj(),optimize=True).real/n
            check('cross_commutator_identity',abs(comm-2*(np.trace(S@sr).real/n-np.trace(R@P))))
            # arbitrary joint cross covariance of two physical fibers
            X=rng.normal(size=(2*d,2*d)); J=X@X.T; J/=np.trace(J); cross=J[:d,d:]
            O=np.einsum('ij,iab,jcd->acbd',cross,B,B,optimize=True).reshape(n*n,n*n)
            check('joint_cross_realignment_norm',abs(n2(O)-n*n*n2(cross)))
    for a,b in [(2,2),(3,2),(2,3),(4,2)]:
        n=a*b; B=fullbasis(n); factors=[np.kron(x,np.eye(b)) for x in basis(a)]
        X=op(B,np.array(factors)); Q=X@X.T/(a*a-1); P=realignment_safe(B,Q); vals=np.linalg.eigvalsh(P)
        expected=np.sort(np.array([1.]*b*b+[-1/(a*a-1)]*((a*a-1)*b*b)))
        check('exact_factor_dual_commutant',np.max(abs(vals-expected)))
    print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'max_positive_residual':E,'scope':'finite algebra and covariance comparisons only, no native high-rank estimate'},sort_keys=True,indent=2))
def realignment_safe(B,Q): return realign(B,Q)
if __name__=='__main__':main()
