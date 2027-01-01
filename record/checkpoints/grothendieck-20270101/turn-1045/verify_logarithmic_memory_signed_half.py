#!/usr/bin/env python3
"""Finite block identities, weighted-slice and nonnormal/normal root tests. Nonnative synthetic matrices."""
if not __debug__: raise SystemExit('Refuse optimized run')
import json
import numpy as np
rng=np.random.default_rng(20270101)

def sqrt_psd(X):
    s,v=np.linalg.eigh(X);return (v*np.sqrt(np.maximum(s,0)))@v.conj().T

def julia(A):
    d=len(A);I=np.eye(d)
    Q=np.block([[A,sqrt_psd(I-A@A.conj().T)],[sqrt_psd(I-A.conj().T@A),-A.conj().T]])
    assert np.linalg.norm(Q.conj().T@Q-np.eye(2*d))<1e-10
    return Q

def block(K,inside):
    n=len(K); out=np.array([i for i in range(n) if i not in inside]);i=np.array(inside)
    return K[np.ix_(i,i)],K[np.ix_(i,out)],K[np.ix_(out,i)],K[np.ix_(out,out)],out

def return_terms(A,B,C,D,K):
    terms=[D]; P=np.eye(len(A))
    for _ in range(K): terms.append(C@P@B);P=P@A
    return terms

def companion(terms):
    d=len(terms[0]); k=len(terms);M=np.zeros((d*k,d*k),complex);M[:d,:]=np.concatenate(terms,axis=1);M[d:,:-d]=np.eye(d*(k-1));return M

root_records=[]
for j in range(3):
    # small weighted nonnormal upper triangular A, exact unitary completion.
    A=np.diag([.035*np.exp(1j*.2*j),.052*np.exp(1j*.1*j),.067])+np.diag([.45,.42],1)
    W=np.diag([1.,10.,100.]);assert np.linalg.norm(W@A@np.linalg.inv(W),2)<1/4
    Q=julia(A); AA,B,C,D,ext=block(Q,list(range(3)));assert np.max(np.abs(AA-A))<1e-14
    K=22; terms=return_terms(A,B,C,D,K);lam=np.linalg.eigvals(companion(terms)); near=lam[np.abs(lam)>=.5];target=np.linalg.eigvals(Q)
    assert len(near)==len(target)
    # matching via small d factorial exhaustive assignment
    import itertools
    err=min(max(abs(near[i]-target[k[i]]) for i in range(len(near))) for k in itertools.permutations(range(len(target))))
    assert err<1e-9
    maxfar=max([abs(v) for v in lam if abs(v)<.5],default=0)
    assert maxfar<.5
    root_records.append({'dimension':len(Q),'memory':K,'matching_eigenvalue_error':float(err),'max_extraneous_inverse_root_modulus':float(maxfar),'weighted_norm':float(np.linalg.norm(W@A@np.linalg.inv(W),2))})

# 1-copy unitary and static symmetric 2-copy mask; first-label enlargement I0
A=np.diag([.03,.04,.05])+np.diag([.42,.41],1);Q1=julia(A);n=len(Q1); W1=np.array([1.,10.,100.,1.,1.,1.]);assert np.linalg.norm(W1[:3,None]*A/W1[None,:3],2)<1/4
# joint labels kept by symmetric difference <=1 on ordinary nonwrapping finite segment (synthetic).
labels=[(x,y) for x in range(n) for y in range(n) if abs(x-y)<=1]
sel=[x*n+y for x,y in labels]; Kmat=np.kron(Q1,Q1)[np.ix_(sel,sel)].astype(complex)
S=np.zeros_like(Kmat)
for i,(x,y) in enumerate(labels):S[labels.index((y,x)),i]=1
assert np.linalg.norm(S@Kmat-Kmat@S)<1e-12
inside=[i for i,(x,y) in enumerate(labels) if min(x,y)<=1]
assert all(max(labels[i])<=2 for i in inside)
AI,B,C,D,out=block(Kmat,inside);SI=S[np.ix_(inside,inside)];SO=S[np.ix_(out,out)]
w=np.asarray([W1[labels[i][0]] for i in inside]);wn=float(np.linalg.norm(w[:,None]*AI/w[None,:],2));assert wn<=np.linalg.norm(W1[:3,None]*A/W1[None,:3],2)+1e-12
assert np.linalg.norm(SI@AI-AI@SI)<1e-12

# Exact labelled binary occupancy via polynomial multiplication K(w)=(P+w R)K.
H=8; p=np.zeros(len(Kmat));p[inside]=1;KP=p[:,None]*Kmat;KR=(1-p)[:,None]*Kmat
coeff=[np.eye(len(Kmat),dtype=complex)]
for _ in range(H):
    nex=[np.zeros_like(Kmat) for i in range(len(coeff)+1)]
    for j,M in enumerate(coeff):nex[j]+=KP@M;nex[j+1]+=KR@M
    coeff=nex
signed=np.array([np.trace(S@M) for M in coeff]);assert abs(signed.sum()-np.trace(S@np.linalg.matrix_power(Kmat,H)))<1e-10
# First-return coefficient expansion in w for prescribed inside count.
fseries=[AI];Dp=np.eye(len(D))
for _ in range(H-1):fseries.append(B@Dp@C);Dp=Dp@D
errors=[]
for j in range(H):
    M=[np.eye(len(AI),dtype=complex)]+[np.zeros_like(AI) for _ in range(j)]
    for _ in range(H-j):
        M=[sum((fseries[k]@M[l-k] for k in range(l+1)),np.zeros_like(AI)) for l in range(j+1)]
    val=H/(H-j)*np.trace(SI@M[j]);errors.append(abs(val-signed[j]))
assert max(errors)<1e-9
return_termsK=return_terms(AI,B,C,D,H)
# Exterior-origin full signed inside dwell coefficient via direct formal products at z.
R=[np.zeros_like(D)]+return_termsK
M=[np.eye(len(D),dtype=complex)]+[np.zeros_like(D) for _ in range(H)]
value=np.trace(SI@np.linalg.matrix_power(AI,H))
for l in range(1,H+1):
    M=[sum((R[k]@M[h-k] for k in range(1,h+1)),np.zeros_like(D)) for h in range(H+1)]
    value+=H/l*np.trace(SO@M[H])
res=abs(value-signed.sum());assert res<1e-9
# Numerical small-w weighted bound and signed powers (w are test parameters, not native scale).
r=1e-4; maxf=0; maxsigned=0
for angle in np.linspace(0,2*np.pi,27,endpoint=False):
    z=r*np.exp(1j*angle); F=AI+z*B@np.linalg.solve(np.eye(len(D))-z*D,C)
    f=float(np.linalg.norm(w[:,None]*F/w[None,:],2));maxf=max(maxf,f);assert f<=wn+(w.max()/w.min())*r/(1-r)+1e-12
    q=abs(np.trace(SI@np.linalg.matrix_power(F,5)));maxsigned=max(maxsigned,float(q));assert q<=len(F)*f**5+1e-10
print(json.dumps({'root_matching_controls':root_records,'tensor_joint_mask_dimension':len(Kmat),'central_inside_dimension':len(AI),'weighted_inside_norm':wn,'max_signed_occupancy_coefficient_error':float(max(errors)),'signed_dwell_reconstruction_error':float(res),'max_weighted_small_w_norm':maxf,'max_signed_small_w_power':maxsigned,'scope':'Finite abstract unitary/block/tensor controls only; no native dimension threshold or exterior signed aggregate tested.'},indent=2,sort_keys=True))
