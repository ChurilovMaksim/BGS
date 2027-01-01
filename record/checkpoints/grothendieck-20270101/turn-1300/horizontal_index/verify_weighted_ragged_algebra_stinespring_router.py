#!/usr/bin/env python3
"""Finite normalization/adverse controls, not asymptotic or endogenous rounding proof."""
import numpy as np
import json
from itertools import product
from collections import Counter
rng=np.random.default_rng(413121)
C=Counter(); R={}
def check(label,v,scale=1,tol=3e-9):
    C[label]+=1; v=float(v); R[label]=max(R.get(label,0), max(0,v/max(1.,float(scale))))
    if v>tol*max(1.,float(scale)):
        raise RuntimeError(f"{label}: {v}, scale {scale}")
def norm2(x): return float(np.vdot(x,x).real)
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/np.maximum(abs(np.diag(r)),1e-300))
def hb(a):
    for p in range(a):
        e=np.zeros((a,a),complex); e[p,p]=1; yield e
    for p in range(a):
        for q in range(p):
            e=np.zeros((a,a),complex); e[p,q]=e[q,p]=1/np.sqrt(2); yield e
            e=np.zeros((a,a),complex); e[p,q]=1j/np.sqrt(2); e[q,p]=-1j/np.sqrt(2); yield e
def slices(ds):
    s=np.cumsum([0]+[a*b for a,b in ds]); return [slice(s[i],s[i+1]) for i in range(len(ds))]
def build(X,ds):
    n=sum(a*b for a,b in ds); out=np.zeros((n,n),complex)
    for x,(a,b),sl in zip(X,ds,slices(ds)): out[sl,sl]=np.kron(x,np.eye(b))
    return out
def partial(A,ds):
    out=[]
    for (a,b),sl in zip(ds,slices(ds)):
        out.append(np.trace(A[sl,sl].reshape(a,b,a,b),axis1=1,axis2=3)/b)
    return out
def data(ds,U):
    K={}; m={}; pi={}
    for i,((a,b),si) in enumerate(zip(ds,slices(ds))):
        for j,((c,d),sj) in enumerate(zip(ds,slices(ds))):
            B=U[si,sj].reshape(a,b,c,d)
            K[i,j]=[B[:,u,:,v]/np.sqrt(b) for u in range(b) for v in range(d)]
            resh=B.transpose(0,2,1,3).reshape(a*c,b*d)
            m[i,j]=norm2(resh); gram=resh.conj().T@resh
            pi[i,j]=norm2(gram)/m[i,j]**2 if m[i,j]>0 else 0
    return K,m,pi
def gram_def(K,Kp,scalar):
    z=K.conj().T@Kp
    return norm2(z)-(abs(np.trace(z))**2/z.shape[0] if scalar else 0)
def finite(ds,U):
    a0=ds[0][0]; n=sum(a*b for a,b in ds); N=[a*b for a,b in ds]; h=len(ds)
    K,m,pi=data(ds,U)
    Kt,mt,pit=data(ds,U.conj().T)
    for i,(a,b) in enumerate(ds):
        check('row_completeness',norm2(sum(k@k.conj().T for j in range(h) for k in K[i,j])-np.eye(a)))
        check('column_completeness',norm2(sum(ds[j][1]*k.conj().T@k for j in range(h) for k in K[j,i])-b*np.eye(a)))
        check('physical_rows',abs(sum(m[i,j] for j in range(h))-N[i]))
        check('physical_columns',abs(sum(m[j,i] for j in range(h))-N[i]))
    D=1-sum(m[i,j]**2*pi[i,j]/(ds[j][0]*ds[i][1]) for i,j in product(range(h),repeat=2))/n
    Dt=1-sum(mt[i,j]**2*pit[i,j]/(ds[j][0]*ds[i][1]) for i,j in product(range(h),repeat=2))/n
    total=0.; missed=0.; bad=[j for j in range(1,h) if ds[j][0]<a0/2]; good=set(range(h))-set(bad)
    dom=0.
    for i,(a,b) in enumerate(ds):
        for j,jp in product(range(h),repeat=2):
            s=sum(gram_def(k,kp,j==jp) for k in K[i,j] for kp in K[i,jp])*b/n
            check('gram_nonnegative',-s); total+=s
            if j in bad or jp in bad: missed+=s
            if i in bad and j==jp==0:
                dom+=s; check('dominant_target_lower',m[i,0]**2/(2*n*N[i])-s)
        for j,(c,d) in enumerate(ds):
            check('cell_z1_cap',m[i,j]*pi[i,j]/(c*b)-1)
            check('cell_z2_cap',m[i,j]*pi[i,j]/(a*d)-1)
            check('reverse_purity',abs(pi[i,j]-pit[j,i]))
    check('gram_formula',abs(total-D)); check('bad_mass_no_kappa',missed-2*sum(N[i] for i in bad)/n)
    check('dominant_all',sum(m[i,0]**2/(2*n*N[i]) for i in bad)-dom)
    g=1-sum(m[i,j]**2*(1/N[i]+1/N[j]) for i,j in product(range(h),repeat=2))/(2*n)
    check('gini_bound',g-2*(D+Dt))
    # arbitrary correlated Hermitian sample; subtract global mean
    xs=[rng.normal(size=(a,a))+1j*rng.normal(size=(a,a)) for a,b in ds]; xs=[(x+x.conj().T)/2 for x in xs]
    x=build(xs,ds); mu=np.trace(x).real/n; xs=[xx-mu*np.eye(a) for xx,(a,b) in zip(xs,ds)]; x=build(xs,ds)
    y=U@x@U.conj().T; t=partial(y,ds); l=norm2(y-build(t,ds))/n
    leak=0; mixed=0; maxident=0
    for i,(a,b) in enumerate(ds):
        Ti=sum(k@xs[j]@k.conj().T for j in range(h) for k in K[i,j])
        check('conditional_expectation',norm2(Ti-t[i]))
        for j in range(h):
            for k in K[i,j]:
                e=k@xs[j]-Ti@k; leak+=b/n*norm2(e)
                for jp in range(h):
                    for kp in K[i,jp]:
                        ep=kp@xs[jp]-Ti@kp; lhs=xs[j]@k.conj().T@kp-k.conj().T@kp@xs[jp]
                        mixed+=b/n*norm2(lhs); maxident=max(maxident,norm2(lhs-(e.conj().T@kp-k.conj().T@ep)))
    check('kadison_variance',abs(leak-l)); check('product_identity',maxident); check('mixed_4L',mixed-4*l)
    # Exact algebra-normalizer equality on non-ragged product factors is included; random ragged has positive D.
    return D,g

def main():
    vals=[]
    for ds in [[(3,2),(1,3)],[(4,1),(1,1),(2,2)],[(5,1),(2,2),(1,3)],[(2,3),(3,1)],[(1,1),(1,2),(1,5)],[(3,2),(3,2)],[(4,2)]]:
        n=sum(a*b for a,b in ds)
        finite(ds,np.eye(n))
        for _ in range(7): vals.append(finite(ds,haar(n)))
        u=np.zeros((n,n),complex)
        for (a,b),sl in zip(ds,slices(ds)): u[sl,sl]=np.kron(haar(a),haar(b))
        D,g=finite(ds,u); check('product_router_D',abs(D)); check('product_router_gini',abs(g))
    # test true equal-rank block routers with nontrivial permutation
    ds=[(3,2),(3,2),(3,2)]; n=18; U=np.zeros((n,n),complex); sl=slices(ds)
    for i,j in enumerate([2,0,1]): U[sl[i],sl[j]]=np.kron(haar(3),haar(2))
    D,g=finite(ds,U); check('permuted_block_D',abs(D)); check('permuted_block_gini',abs(g))
    # Adverse controls: replacing target b_i by source b_j in (3)/(4), or in (6), is not valid.
    ds=[(4,1),(1,3),(2,2)]; n=11; U=haar(n); K,m,pi=data(ds,U)
    D=1-sum(m[i,j]**2*pi[i,j]/(ds[j][0]*ds[i][1]) for i,j in product(range(3),repeat=2))/n
    wrong=1-sum(m[i,j]**2*pi[i,j]/(ds[j][0]*ds[j][1]) for i,j in product(range(3),repeat=2))/n
    if abs(D-wrong)<1e-4 or max(v[1] for v in vals)<.1: raise RuntimeError("adverse controls did not separate")
    C['adverse_wrong_weights']+=1; C['adverse_nonrouter']+=1
    print(json.dumps({'status':'PASS','checks':sum(C.values()),'counts':dict(sorted(C.items())),'max_positive_residual':dict(sorted(R.items())),'adverse_weight_error':abs(D-wrong),'max_random_deficit':max(v[1] for v in vals),'scope':'finite identities/inequalities only; no native design, gap, Bott or exact support identification proved by replay'},sort_keys=True,indent=2))
if __name__=='__main__': main()
