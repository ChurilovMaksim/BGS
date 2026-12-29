"""Finite conditional readout tests. Near-singular frames use explicit support.
Exact decoder inequalities and counterexamples; numerical PSD partial-trace checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:raise SystemExit('ERROR: optimization disables this verification')
import numpy as np
from fractions import Fraction as F
import itertools as I,math,random,json
r=np.random.default_rng(20261230);stats={}
def add(k):stats[k]=stats.get(k,0)+1
def risks(p):
    return sum(map(sum,p))-sum(max(row) for row in p),sum(map(sum,p))-sum(map(max,zip(*p)))
for nr,nc,vals in [(2,2,range(5)),(3,2,range(4)),(3,3,range(3))]:
    for v in I.product(vals,repeat=nr*nc):
        T=[v[i*nc:(i+1)*nc] for i in range(nr)]
        counts=list(map(sum,T))
        if not min(counts):continue
        f,rev=risks(T);C=F(max(counts),min(counts));assert f+rev<=(2+C)*rev
        if C==1:assert f+rev<=3*rev;add('exact_uniform_prior_tables')
        add('exact_bounded_ratio_tables')
for eps in [F(1,10),F(1,99),F(1,101),F(1,10**20)]:
    T=[[F(1,4),F(1,4),0],[0,0,F(1,2)-eps],[0,0,eps]]
    a,b=risks(T);assert a==F(1,4) and b==eps;add('ragged_prior_negative')
for m in [2,3,7]:
    # Two positive uniform inputs; arbitrary redundant labels may split independently.
    T=[[F(1,2*m) if j//m==i else F(0) for j in range(2*m)] for i in range(2)]
    a,b=risks(T);assert b==0 and a==1-F(1,m);add('redundant_output_negative')
def psqrt(X):
    v,B=np.linalg.eigh((X+X.conj().T)/2);assert v.min()>-2e-10
    return (B*np.sqrt(np.maximum(v,0)))@B.conj().T
def haar(n):
    v=r.normal(size=(n,n))+1j*r.normal(size=(n,n));q,z=np.linalg.qr(v);return q*(np.diag(z)/np.abs(np.diag(z))).conj()
def ptr(X,n,k):return np.trace(X.reshape(n,k,n,k),axis1=1,axis2=3)
def pov(n,m):
    Z=np.linalg.qr(r.normal(size=(n*m,n))+1j*r.normal(size=(n*m,n)))[0]
    return np.array([s.conj().T@s for s in np.array_split(Z,m)])
for n,k,m in [(2,3,4),(3,2,3),(4,3,6),(5,2,2),(4,1,7)]:
    for s in [n,n-1,1]:
        Rbasis=haar(n)
        for rep in range(3):
            h=np.array(r.random(s));h/=h.sum()
            if rep==0:h.fill(1/s)
            if rep==1 and s>1:h[0]=1e-5;h/=h.sum()
            R=(Rbasis[:,:s]*h)@Rbasis[:,:s].conj().T;Root=(Rbasis[:,:s]*np.sqrt(h))@Rbasis[:,:s].conj().T
            Inv=(Rbasis[:,:s]/np.sqrt(h))@Rbasis[:,:s].conj().T;P=Rbasis[:,:s]@Rbasis[:,:s].conj().T
            # Random entangled effects enveloping R tensor normalized ancilla state.
            G=pov(n*k,m);D=np.kron(Root,np.eye(k)/np.sqrt(k));S=[D@g@D for g in G]
            sig=[ptr(z,n,k) for z in S];assert np.linalg.norm(sum(sig)-R)<1e-10
            A=[Inv@v@Inv for v in sig];A[0]+=np.eye(n)-P
            assert np.linalg.norm(sum(A)-np.eye(n))<1e-9
            assert max(np.linalg.norm(Root@a@Root-x) for a,x in zip(A,sig))<1e-10
            F0=pov(n,m+1);delta=sum(abs(np.linalg.eigvalsh(R-np.eye(n)/n)))
            dH=np.linalg.norm(Root-np.eye(n)/np.sqrt(n))**2;assert dH<=delta+1e-12
            W=haar(n);V=haar(k);W2=np.kron(W,V);truep=np.array([[np.trace(np.kron(e,np.eye(k))@W2@z@W2.conj().T).real for e in F0] for z in S])
            direct=np.array([[np.trace(e@W@z@W.conj().T).real for e in F0] for z in sig]);assert np.max(abs(truep-direct))<1e-10
            fresh=np.array([[np.trace(e@W@a@W.conj().T).real/n for e in F0] for a in A])
            assert np.sum((np.sqrt(np.maximum(0,truep))-np.sqrt(np.maximum(0,fresh)))**2)<=dH+1e-9
            assert np.sum(abs(truep.sum(axis=1)-fresh.sum(axis=1)))<=delta+1e-10
            d1,d2=sum(risks(truep)),sum(risks(fresh));assert abs(np.sqrt(d1)-np.sqrt(d2))<=math.sqrt(2*dH)+1e-8
            if s<n:add('singular_marginal')
            if k>1 and any(np.linalg.norm(z-np.kron(sig[i],np.eye(k)/k))>.001 for i,z in enumerate(S)):add('nonproduct_preparation')
            add('explicit_quantum_experiments')
print(json.dumps({'status':'PASS','coverage':stats,'boundary':'finite readout/compression checks only, not a native spectral theorem'},sort_keys=True))
