#!/usr/bin/env python3
"""Independent finite controls for causal weighted Kraus wires."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np

def kron(*xs):
    z=np.array([[1]],dtype=complex)
    for x in xs:z=np.kron(z,x)
    return z
def mask(i,j):
    return (1 if (i+j)%2==0 else .5j)
def compose(pattern, factors, masks):
    live=[]
    H=factors[0][0].shape[0]
    # System index as final tensor leg. Tensor maps constructed explicitly on basis.
    T=np.eye(H,dtype=complex)
    for j,c in enumerate(pattern):
        old=live.copy()
        first=pattern.index(c)==j
        last=len(pattern)-1-pattern[::-1].index(c)==j
        if first and last:
            T=np.kron(np.eye(np.prod([len(factors[pattern.index(z)]) for z in live],dtype=int)),sum(factors[j]))@T
        else:
            if first: live.append(c)
            if last: live.remove(c)
            old_dims=[len(factors[pattern.index(z)]) for z in old]
            new_dims=[len(factors[pattern.index(z)]) for z in live]
            M=np.zeros((H*int(np.prod(new_dims)),H*int(np.prod(old_dims))),complex)
            for x in product(*[range(n) for n in old_dims]):
                for y in product(*[range(n) for n in new_dims]):
                    xd=dict(zip(old,x));yd=dict(zip(live,y))
                    if any(xd[z]!=yd[z] for z in set(old)&set(live)):continue
                    w=yd[c] if c in live else xd[c]
                    a=np.ravel_multi_index(x,old_dims) if old_dims else 0
                    b=np.ravel_multi_index(y,new_dims) if new_dims else 0
                    M[b*H:(b+1)*H,a*H:(a+1)*H]=factors[j][w]
            T=M@T
        for cs,F in masks.get(j,[]):
            dims=[len(factors[pattern.index(z)]) for z in live]
            v=[F(*[x[live.index(c)] for c in cs]) for x in product(*[range(n) for n in dims])]
            T=np.diag(np.repeat(v,H))@T
    assert not live
    return T
def direct(pattern,factors,masks):
    classes=list(dict.fromkeys(pattern))
    H=factors[0][0].shape[0];out=np.zeros((H,H),complex)
    for w in product(*[range(len(factors[pattern.index(c)])) for c in classes]):
        d=dict(zip(classes,w));M=np.eye(H,dtype=complex);a=1
        for j,c in enumerate(pattern):
            M=factors[j][d[c]]@M
            for cs,F in masks.get(j,[]):a*=F(*[d[x] for x in cs])
        out+=a*M
    return out
rng=np.random.default_rng(9987);tests=0
for dim in (2,3,4):
    for pattern in ('ABACBACC','ABCABACB','ABCDACBDAC','AABCCBBD'):
        Ks=[];kappa=1.
        for j,c in enumerate(pattern):
            G=rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
            Q,R=np.linalg.qr(G)
            blocks=[np.eye(dim)[[i]].T@np.eye(dim)[[i]]@Q for i in range(dim)]
            assert np.allclose(sum(A.conj().T@A for A in blocks),np.eye(dim))
            assert np.allclose(sum(A@A.conj().T for A in blocks),np.eye(dim))
            # Middle block can be physically finer: scale all Kraus maps by 1/2.
            if pattern.index(c)<j<len(pattern)-1-pattern[::-1].index(c):
                blocks=[A/2 for A in blocks];kappa*=.5
            Ks.append(blocks)
        masks={}
        for j in range(len(pattern)):
            live=[c for c in dict.fromkeys(pattern) if pattern.index(c)<=j<len(pattern)-1-pattern[::-1].index(c)]
            if len(live)>=2:masks[j]=[(tuple(live[:2]),mask)]
        a=direct(pattern,Ks,masks);b=compose(pattern,Ks,masks)
        assert np.allclose(a,b,atol=2e-12)
        assert np.linalg.norm(a,2)<=kappa+1e-12
        tests+=1
# Exact algebraic counter-control: without coherent singleton cap a sum grows.
for W in (4,9,16):
    A=np.eye(2)/np.sqrt(W)
    assert np.allclose(W*A.conj().T@A,np.eye(2))
    assert np.linalg.norm(W*A,2)>1
# Pair-only plateau: normalized Sylvester Hadamard transition squared is uniform.
Q=kron(np.array([[1,1],[1,-1]])/np.sqrt(2),np.array([[1,1],[1,-1]])/np.sqrt(2))
for d in range(1,5):
    s=0
    for w in product(range(4),repeat=d):
        value=1
        for j in range(d):value*=Q[w[(j+1)%d],w[j]]**2
        s+=value
    assert abs(s-1)<1e-12
# Noncausal two-disjoint-pair joint-mask example: norm sqrt(n), not <=1.
for n in (2,3,4,8):
    E=np.eye(n,dtype=complex);F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    e0=E[:,0];T=np.zeros((n,n),complex)
    fams=[[np.outer(E[:,w],e0.conj())/np.sqrt(n) for w in range(n)],
          [np.outer(E[:,w],E[:,w].conj()) for w in range(n)],
          [np.outer(F[:,v],F[:,v].conj()) for v in range(n)],
          [np.outer(e0,F[:,v].conj())/np.sqrt(n) for v in range(n)]]
    for fam in fams:
        for B in (sum(A.conj().T@A for A in fam),sum(A@A.conj().T for A in fam)):
            assert np.linalg.norm(B,2)<=1+1e-12
    for w,v in product(range(n),repeat=2):
        c=np.vdot(F[:,v],E[:,w])
        T+=c.conjugate()/abs(c)*fams[3][v]@fams[2][v]@fams[1][w]@fams[0][w]
    assert np.allclose(T,np.sqrt(n)*np.outer(e0,e0.conj()))
# Independently verify nonlocal coarse-feature and Fourier difference factorizations.
factor_checks=0
for q in range(2,9):
    p=np.arange(q*q)%q;v=np.arange(q*q)//q
    a=np.eye(q)[p];b=np.eye(q)[v]
    assert np.array_equal(a@b.T,p[:,None]==v[None,:])
    g=rng.normal(size=q)+1j*rng.normal(size=q)
    hats=np.fft.fft(g)/q
    ph=np.exp(2j*np.pi*np.outer(p,np.arange(q))/q)
    qh=np.exp(2j*np.pi*np.outer(v,np.arange(q))/q)
    A=ph*np.sqrt(np.abs(hats))
    B=qh*np.sqrt(np.abs(hats))*np.exp(-1j*np.angle(hats))
    assert np.allclose(A@B.conj().T,g[(p[:,None]-v[None,:])%q])
    assert np.allclose(np.sum(np.abs(A)**2,axis=1),np.sum(np.abs(hats)))
    assert np.allclose(np.sum(np.abs(B)**2,axis=1),np.sum(np.abs(hats)))
    factor_checks+=1
print({"causal_mask_wire_cases":tests,"singleton_counterexamples":3,"pair_only_plateau_cases":4,"noncausal_mask_counterexamples":4,"coarse_and_Wiener_factorizations":factor_checks,"status":"PASS"})
