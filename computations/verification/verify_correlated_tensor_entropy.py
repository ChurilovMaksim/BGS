"""Finite conditional extensive-entropy and memory checks.
Scalar overlap product maxima are exact; PSD/entropy checks are floating-point."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:raise SystemExit('ERROR: optimization disables this verification')
import itertools as I,math,random,json
from fractions import Fraction as F
import numpy as np
rng=random.Random(631);nr=np.random.default_rng(20261230);C={}
def add(k):C[k]=C.get(k,0)+1
# Exact overlap factorization: rational orthostochastic 2x2 matrices; allow
# different bases and changing rank labels per proof-draw coordinate.
for t in range(1,8):
    mats=[]
    for a in range(t):
        m,k=rng.randrange(1,10),rng.randrange(1,11)
        c=F((m*m-k*k)**2,(m*m+k*k)**2);mats.append([[c,1-c],[1-c,c]])
    for z in I.product(range(2),repeat=t):
        m=max(math.prod(mats[a][i[a]][z[a]] for a in range(t)) for i in I.product(range(2),repeat=t))
        assert m==math.prod(max(mats[a][i][z[a]] for i in range(2)) for a in range(t));add('exact_product_maxima')
def haar(n):
    v=nr.normal(size=(n,n))+1j*nr.normal(size=(n,n));q,r=np.linalg.qr(v);return q*np.exp(-1j*np.angle(np.diag(r)))
def ent(p):
    p=np.asarray(p);p=p[p>1e-14];return -float(p@np.log(p))
def quantum(n,t,law):
    d=n**t
    if n==3:
        # single shared basis vector makes the ordinary global maximum vacuous.
        h=np.array([[1,1],[1,-1]])/np.sqrt(2);b=np.eye(3);b[1:,1:]=h
        U=[np.eye(3),b]
    else:U=[np.eye(n),haar(n)]
    bases=[]
    for L,p in law:
        X=np.array([[1.]])
        for a in L:X=np.kron(X,U[a])
        bases.append(X)
    # One arbitrary entangled PVM, plus independent entangled/full-rank random POVM.
    for smooth in (False,True):
        T=haar(d)
        if not smooth:effects=np.array([np.outer(r,r.conj()) for r in T.T])
        else:
            V=np.linalg.qr(nr.normal(size=(5*d,d))+1j*nr.normal(size=(5*d,d)))[0]
            effects=np.array([v.conj().T@v for v in np.array_split(V,5)])
        s=np.trace(effects,axis1=1,axis2=2).real/d
        ps=[];HE=0;rhs=0
        for a,(L,P) in enumerate(law):
            X=bases[a];p=np.maximum(np.einsum('ai,jab,bi->ji',X.conj(),effects,X).real/d,0); assert np.max(abs(p.sum(axis=1)-s))<1e-11
            probs=p/s[:,None];ps.append(probs);HE+=P*sum(sj*ent(row) for sj,row in zip(s,probs))
        for a,(L,P) in enumerate(law):
            for b,(Z,Q) in enumerate(law):
                overlap=abs(bases[a].conj().T@bases[b])**2;c=overlap.max(axis=0);val=-np.log(c)
                short=sum(-np.mean(np.log(np.max(abs(U[x].conj().T@U[y])**2,axis=0))) for x,y in zip(L,Z))
                assert abs(val.mean()-short)<1e-10
                rhs+=P*Q*short
                for j,p in enumerate(ps[a]):
                    sigma=effects[j]/(d*s[j]);S=ent(np.maximum(0,np.linalg.eigvalsh(sigma)))
                    assert ent(p)+ent(ps[b][j])+5e-10>=S+ps[b][j]@val;add('entropy_inequality_states')
        assert 2*HE>=rhs-1e-10
        if n==3 and t>1:
            assert np.max(abs(bases[0].conj().T@bases[-1])**2)>1-1e-12
            assert rhs>.01;add('fixed_common_vector_negatives')
        if all(len(set(L))==1 for L,p in law):add('shared_winding_laws')
        else:add('correlated_or_independent_laws')
for n in [2,3]:
    for t in (1,2,3):
        q=list(I.product(range(2),repeat=t))
        for law in [[(tuple([0]*t),.4),(tuple([1]*t),.6)],[(s,1/len(q)) for s in q],[(s,float(w)) for s,w in zip(q, list((np.arange(1,len(q)+1)/sum(range(1,len(q)+1)))) )]]:
            quantum(n,t,law)
# Classical-quantum memory dimension cap: arbitrary output law, entropy gain and reference-trace KL.
for d in range(1,9):
    for k in (3,7,16):
        E=haar(d);v=nr.random(k);v/=v.sum();q=[]
        Q=np.linalg.qr(nr.normal(size=(d*5,d))+1j*nr.normal(size=(d*5,d)))[0]
        M=np.array([z.conj().T@z for z in np.array_split(Q,5)])
        ref=M.trace(axis1=1,axis2=2).real/d
        for _ in range(k):
            A=nr.normal(size=(d,d))+1j*nr.normal(size=(d,d));rho=A@A.conj().T;rho/=rho.trace()
            p=np.einsum('jab,ba->j',M,rho).real;assert np.max(p-d*ref)<1e-10;q.append(p)
        q=np.array(q);m=v@q;gain=ent(m)-sum(w*ent(p) for w,p in zip(v,q));refKL=sum(w*np.sum(p*np.log(p/ref)) for w,p in zip(v,q))
        assert abs(gain+np.sum(m*np.log(m/ref))-refKL)<1e-11 and refKL<math.log(d)+1e-11;add('quantum_memory_channels')
print(json.dumps({'status':'PASS','coverage':C,'boundary':'finite exact overlap and numerical entropy tests, no native all-copy implication by computation'},sort_keys=True))
