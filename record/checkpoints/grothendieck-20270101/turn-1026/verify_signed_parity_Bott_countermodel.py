#!/usr/bin/env python3
"""Finite modular orbit and small four-leg vector controls; not asymptotic or native."""
import json, math, sys
from pathlib import Path
if not __debug__:
    raise SystemExit('Refuse optimized run; asserts are part of the finite gate.')
import numpy as np
rng=np.random.default_rng(20270101)
T=np.array([[0,-1],[1,-1]],dtype=int)

def orbits(p):
    seen=set(); result=[]
    for a in range(p):
        for b in range(p):
            z=(a,b)
            if z in seen: continue
            O=[]; w=np.array(z,dtype=int)
            while tuple(w) not in O:
                O.append(tuple(w)); w=(-T@w)%p
            assert tuple(w)==z
            assert set(O)=={((-x)%p,(-y)%p) for x,y in O}
            assert len(O)==(1 if z==(0,0) else 6)
            seen.update(O); result.append(O)
    assert len(result)==1+(p*p-1)//6
    assert len(seen)==p*p
    return result

def phase(z,y,p): return np.exp(2j*np.pi*((z[0]*y[1]-z[1]*y[0])%p)/p)
records=[]
for p in (5,11,17,23,29,41):
    Os=orbits(p); nonzero=[z for O in Os[1:] for z in O]; mx=0.
    for O in Os[1:]:
        o=np.asarray(O); yy=np.asarray(nonzero); phases=np.exp(2j*np.pi*((o[:,0,None]*yy[None,:,1]-o[:,1,None]*yy[None,:,0])%p)/p)
        mx=max(mx,float(np.max(np.abs(phases.mean(axis=0)))))
    assert mx<1-1e-10
    records.append({'p':p,'even_orbits':len(Os),'max_nontrivial_character_modulus':mx})

# Small exact-form model q=3,p=5. Weyl vectors normalized in ordinary HS.
q,p=3,5;N=q*p;k=3

def W(z,p):
    a,b=z; j=np.arange(p); M=np.zeros((p,p),complex)
    M[j,(j+a)%p]=np.exp(2j*np.pi*((b*(j+pow(2,-1,p)*a))%p)/p)
    return M/np.sqrt(p)

Ws_q={z:W(z,q) for z in np.ndindex(q,q)}; Ws_p={z:W(z,p) for z in np.ndindex(p,p)}
local_O=orbits(p); q_O=[[(0,0)],[z for z in np.ndindex(q,q) if z!=(0,0)]]
vecs=[]
for Oq in q_O:
    for Op in local_O:
        X=np.zeros((N,N,N,N),complex)
        for z in Oq:
            for w in Op:
                A=np.kron(Ws_q[z],Ws_p[w]);B=np.kron(Ws_q[tuple((-x)%q for x in z)],Ws_p[tuple((-x)%p for x in w)])
                X+=np.einsum('ij,kl->ijkl',A,B)
        X/=np.sqrt(len(Oq)*len(Op));vecs.append(X)
V=np.column_stack([x.ravel() for x in vecs]); assert np.max(np.abs(V.conj().T@V-np.eye(len(vecs))))<1e-10
assert max(np.linalg.norm(x.transpose(2,3,0,1)-x) for x in vecs)<1e-10
# Generic commuting scalars on first-factor coordinate subspaces.
a=np.exp(2j*np.pi*np.array([0.11,0.27,0.37])); b=np.exp(2j*np.pi*np.array([0.09,0.51,0.81]));A0=np.diag(np.repeat(a,p));B0=np.diag(np.repeat(b,p)); A=A0.copy();B=B0.copy();A[:k,:k]*=0;B[:k,:k]*=0
A[:k,:k]=a[0]*np.diag(np.exp(2j*np.pi*np.arange(k)/k));B[:k,:k]=b[0]*np.roll(np.eye(k),-1,axis=1)
C=A@B@A.conj().T@B.conj().T; bott=float(np.angle(np.linalg.eigvals(C)).sum()/(2*np.pi)); assert abs(abs(bott)-1)<1e-10
assert np.linalg.matrix_rank(C-np.eye(N),tol=1e-9)==k
assert abs(np.linalg.norm(C-np.eye(N),ord=2)-2*np.sin(np.pi/k))<1e-10
assert np.linalg.norm(A-A0)**2/N<=4*k/N+1e-12
assert np.linalg.norm(B-B0)**2/N<=4*k/N+1e-12

def four_action(E,X):
    P=X.reshape(N*N,N*N);H=np.kron(E,E);return (H@X.transpose(0,2,1,3).reshape(N*N,N*N)@H.conj().T).reshape(N,N,N,N).transpose(0,2,1,3)

max_marg=0.;max_defect=0.; max_mom=0.
for _ in range(12):
    c=rng.normal(size=len(vecs))+1j*rng.normal(size=len(vecs));c/=np.linalg.norm(c);X=(V@c).reshape(N,N,N,N)
    for i in range(4):
        Y=np.moveaxis(X,i,0).reshape(N,-1);err=float(np.linalg.norm(Y@Y.conj().T-np.eye(N)/N,ord=2));max_marg=max(max_marg,err);assert err<1e-10
    for E in (A,B,A.conj().T,B.conj().T):
        defect=float(np.linalg.norm(four_action(E,X)-X)**2);max_defect=max(max_defect,defect);assert defect<=64*k/N+1e-10
for d in (-4,-1,0,1,4):
    for e in (-4,-1,0,1,4):
        err=float(abs(np.trace(np.linalg.matrix_power(A,d)@np.linalg.matrix_power(B,e)-np.linalg.matrix_power(A0,d)@np.linalg.matrix_power(B0,e)))/N);max_mom=max(max_mom,err);assert err<=2*k/N+1e-10
out={'modular_controls':records,'small_four_leg_N':N,'rank_surgery_k':k,'all_even_dimension':len(vecs),'unit_Bott_index':bott,'max_marginal_op_error':max_marg,'max_four_leg_squared_defect':max_defect,'max_joint_trace_error':max_mom,'scope':'Finite abstract model only; does not test native holonomies, native polynomial commutator rate, Half or J2.'}
print(json.dumps(out,indent=2,sort_keys=True))
