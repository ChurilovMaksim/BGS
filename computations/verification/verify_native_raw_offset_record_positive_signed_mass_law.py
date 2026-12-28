#!/usr/bin/env python3
"""Finite raw record mass identities, scalar sectors, and repeat norm budget.

Generic physical unitary proxies check exact algebra; not a numerical
demonstration of the asymptotic native mass law.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
from itertools import product
import numpy as np


def require(ok, label):
    if not ok:
        raise ValueError(label)


def basis(n):
    D=n*n;offsets=(np.arange(n)[None,:]-np.arange(n)[:,None]).ravel()%n
    pfull=[np.diag((offsets==c).astype(float)) for c in range(n)]
    a=np.column_stack([np.ones(n),np.eye(n)[:,:n-1]])
    E,_=np.linalg.qr(a);ids=np.flatnonzero(offsets==0);cols=[];co=[]
    for j in range(1,n):
        v=np.zeros(D,complex);v[ids]=E[:,j];cols.append(v);co.append(0)
    for c in range(1,n):
        for i in np.flatnonzero(offsets==c):
            v=np.zeros(D,complex);v[i]=1;cols.append(v);co.append(c)
    centered=np.column_stack(cols);co=np.array(co)
    ps=[np.diag((co==c).astype(float)) for c in range(n)]
    return offsets,pfull,centered,co,ps


def fold_trace(Q,offsets,d,sign):
    # sign +1 means total offset zero; sign -1 means equal offsets.
    idx=np.flatnonzero((offsets[:,None]+sign*offsets[None,:]).ravel()%int(np.max(offsets)+1)==0)
    A=np.kron(Q,Q)[np.ix_(idx,idx)]
    return np.trace(np.linalg.matrix_power(A,d))


def record_mass():
    rng=np.random.default_rng(5176);err=0.;cases=0;repeat_ratio=0.
    for n in (3,5):
        off,P,K,co,Ps=basis(n);D=n*n-1
        for _ in range(3):
            U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            Q=np.kron(U,U.conj());Qk=K.conj().T@Q@K
            for d in (1,2,3):
                words=list(product(range(n),repeat=d));Z={}
                for w in words:
                    B=np.eye(n*n,dtype=complex)
                    for c in w:
                        B=P[c]@Q@B
                    Z[w]=np.trace(B)
                positive=sum(abs(x)**2 for x in Z.values())
                signed=sum(x*x for x in Z.values())
                zero=Z[(0,)*d]
                zero_k=np.trace(np.linalg.matrix_power(Ps[0]@Qk@Ps[0],d))
                directplus=fold_trace(Q,off,d,1)
                directminus=fold_trace(Q,off,d,-1)
                centeredminus=fold_trace(Qk,co,d,-1)
                errors=[abs(positive-directplus),abs(signed-directminus),
                        abs(directminus-(1+2*zero_k+centeredminus)),abs(zero-(1+zero_k))]
                for w,z in Z.items():
                    errors.append(abs(Z[tuple((-c)%n for c in w)]-z.conjugate()))
                nonzero=[z for w,z in Z.items() if any(w)]
                re=sum(z.real**2 for z in nonzero);im=sum(z.imag**2 for z in nonzero)
                ns=sum(z*z for z in nonzero);np_=sum(abs(z)**2 for z in nonzero)
                errors.extend([abs(np_-(positive-abs(zero)**2)),abs(ns-(signed-zero*zero)),
                               abs(re-(np_+ns.real)/2),abs(im-(np_-ns.real)/2),abs(ns.imag)])
                err=max(err,max(errors));cases+=1
                require(max(errors)<2e-11,'full scalar sectors and raw record square identities')
            kap=max(np.linalg.norm(Ps[a]@Qk@Ps[b],2) for a,b in product(range(n),repeat=2))
            require(kap<1+1e-12,'one copy comparator block contraction')
            for ell in (1,2,3):
                k=6//ell
                if k<2:
                    continue
                total=0.
                for word in product(range(n),repeat=ell):
                    # Closed-block same-record formula, with cycle starting c0.
                    C=Ps[word[0]].copy()
                    for c in word[1:]:
                        C=Ps[c]@Qk@C
                    C=Ps[word[0]]@Qk@C
                    if any(word):
                        total+=abs(np.trace(np.linalg.matrix_power(C,k)))**2
                upper=D**2*kap**(ell*k)
                require(total<=upper+1e-12,'imprimitive squared record budget')
                repeat_ratio=max(repeat_ratio,float(total/upper))
    return {'trace_cases':cases,'maximum_abs_error':err,'repeat_max_ratio':repeat_ratio}


if __name__=="__main__":
    print(json.dumps({'record_mass':record_mass(),'status':'PASS'},sort_keys=True))
