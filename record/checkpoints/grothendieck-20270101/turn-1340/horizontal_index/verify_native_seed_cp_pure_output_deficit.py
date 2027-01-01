#!/usr/bin/env python3
"""Finite Gram-graph conductance and canonical Stinespring covariance checks."""
import numpy as np
from itertools import permutations, product
import json
from verify_soft_covariance_ambient_killing_quantile import basis,haar,sqrtm
rng=np.random.default_rng(411006)
C={}; E={}
def check(k,x,scale=1,tol=4e-9):
    C[k]=C.get(k,0)+1; x=float(x); scale=max(1.,float(scale)); E[k]=max(E.get(k,0.),max(0.,x/scale))
    if x>tol*scale:raise RuntimeError(f'{k}: {x}')
def n2(x):return float(np.vdot(x,x).real)
def unit(n):
    v=rng.normal(size=n)+1j*rng.normal(size=n);return v/np.linalg.norm(v)
def op(B,X):return np.einsum('iab,jba->ij',B,X).real/B.shape[1]
def W(B,Q):
    # row ordering physical output, environment index, physical input
    return np.einsum('ij,iab->ajb',sqrtm(Q),B)
def main():
    # finite exact qubit rotation group (state projectors in Bloch form)
    R=[]
    for p in permutations(range(3)):
        for ss in product([-1.,1.],repeat=3):
            u=np.eye(3)[list(p)]*np.array(ss)[:,None]
            if np.linalg.det(u)>0:R.append(u)
    pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    for trial in range(10):
        r=rng.normal(size=3);r/=np.linalg.norm(r)
        Ps=np.array([(np.eye(2)+np.einsum('i,iab->ab',rr@r,pauli))/2 for rr in R])
        m=len(Ps); My=2*np.mean(Ps,axis=0); K=2*np.einsum('iab,jba->ij',Ps,Ps).real
        check('exact_design',n2(My-np.eye(2)));check('graph_degree',np.max(abs(K.mean(axis=1)-1)))
        # Every binary physical qubit cut has orbit mean variance 1/6.
        for _ in range(20):
            v=unit(2);P=np.outer(v,v.conj());pg=np.einsum('ab,iba->i',P,Ps).real
            check('actual_qubit_shotnoise_control',abs(np.mean(pg*(1-pg))-1/6))
        gap=1-np.linalg.eigvalsh(K/m)[-2];check('graph_positive_gap',-.5*gap)
        for _ in range(100):
            idx=rng.choice(m,size=rng.integers(1,m//2+1),replace=False); select=np.zeros(m,bool);select[idx]=1;s=select.mean()
            MS=2*Ps[select].sum(axis=0)/m
            cut=K[np.ix_(select,~select)].sum()/m**2;f=np.trace(MS@(np.eye(2)-MS)).real/2
            check('graph_flux_exact',abs(cut-f))
            ev,U=np.linalg.eigh(MS);P=(U*(ev>=.5))@U.conj().T;p=np.trace(P).real/2
            check('rounding_trace',abs(p-s)-2*f)
            q=np.einsum('ab,iba->i',P,Ps).real; mis=np.sum(1-q[select])/m+np.sum(q[~select])/m
            check('classification_flux_bound',mis-2*f)
            check('variance_below_classification',np.mean(q*(1-q))-mis)
            check('conductance_bound',s/24-cut)
            F=rng.normal(size=(m,4));diff=((F[:,None,:]-F[None,:,:])**2).sum(axis=2)
            check('graph_hilbert_poincare',diff.mean()-np.mean(K*diff)/gap)
    for n in range(2,6):
        B=basis(n); d=len(B)
        for _ in range(12):
            X=rng.normal(size=(d,d));Q=X@X.T;Q/=np.trace(Q);g=haar(n)
            u=op(B,np.array([g@b@g.conj().T for b in B])); WQ=W(B,Q)
            rhs=np.einsum('ab,ij,bjc->aic',g,u,W(B,u.T@Q@u))
            lhs=np.einsum('aib,bc->aic',WQ,g)
            check('stinespring_equivariance',n2(lhs-rhs))
            Delta=W(B,u.T@Q@u)-WQ;h=n2(u.T@sqrtm(Q)@u-sqrtm(Q))
            T=np.einsum('aib,aic->bc',Delta.conj(),Delta)
            check('physical_error_trace',abs(np.trace(T).real-n*h))
            v=unit(n);w=WQ@v if False else np.einsum('aib,b->ai',WQ,v)
            a=unit(d);y=unit(n);e=np.outer(y,a)
            # overlap comparison decomposition tested with arbitrary independent Haar orbit points
            x1=haar(n)@v;x2=haar(n)@v;y1=unit(n);y2=unit(n);a1=unit(d);a2=unit(d)
            z1=np.outer(y1,a1);z2=np.outer(y2,a2)
            w1=np.einsum('aib,b->ai',WQ,x1);w2=np.einsum('aib,b->ai',WQ,x2)
            S=np.einsum('aib,aic->bc',WQ.conj(),WQ)
            delta=np.vdot(x1,x2)-np.vdot(z1,z2)
            expr=np.vdot(x1,(np.eye(n)-S)@x2)+np.vdot(w1-z1,w2)+np.vdot(z1,w2-z2)
            check('overlap_decomposition',abs(delta-expr)**2)
    print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':C,'max_positive_residual':E,'scope':'finite graph/Kraus identities, exact qubit orbit controls; no native shear or full CP gap'},sort_keys=True,indent=2))
if __name__=='__main__':main()
