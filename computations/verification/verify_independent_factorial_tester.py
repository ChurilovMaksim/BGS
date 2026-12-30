#!/usr/bin/env python3
"""Independent process tests with coherent memory and exact finite phase quadrature."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize: raise SystemExit('refusing disabled assertions')
from collections import Counter
import itertools, math,json
import numpy as np
rng=np.random.default_rng(4130)
ct=Counter()
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z);return q*np.conj(np.diag(r)/abs(np.diag(r)))
def unique(model,k):
    n=len(model)
    return sum(math.prod(model[j] for j in word) for word in itertools.permutations(range(n),k)) if k<=n else 0
def chrono(n,k,anc):
    dim=n*anc; V=np.eye(n)[(np.arange(n)*pow(2,-1,n))%n]; I=np.eye(anc)
    wires=[unitary(dim) for _ in range(k)]
    z=unitary(dim)[:,0]; rho=np.outer(z,z.conj())
    E=unitary(dim)[:,:max(1,dim//3)]; E=E@E.conj().T
    # Evolve mixed null by actual measure-and-prepare operations on system, retain memory.
    for W in wires:
        rho=W@rho@W.conj().T
        a=rho.reshape(n,anc,n,anc)
        B=np.zeros_like(a)
        for j in range(n): B[2*j%n,:,2*j%n,:]=a[j,:,j,:]
        rho=B.reshape(dim,dim)
    null=np.trace(E@rho).real
    th=np.exp(2j*np.pi*np.arange(k+1)/(k+1))
    # Exactly integrates the torus polynomial by a (k+1)-roots product cubature.
    mean=0
    for theta in itertools.product(th,repeat=n):
        Z=np.kron(V@np.diag(theta),I); s=z.copy()
        for W in wires:s=Z@(W@s)
        mean+=np.vdot(s,E@s).real/((k+1)**n);ct['memoryful_unitary_process_runs']+=1
    assert mean<=math.factorial(k)*null+1e-12
    if k==1:assert abs(mean-null)<1e-12
    ct['adaptive_channel_converses']+=1
def run():
    # Gram operator after phase averaging computed by direct sector/type indexing,
    # including repeated types and cases k>n.
    for n in (2,3,4,5):
        for k in (1,2,3,4,5):
            types=Counter(tuple(w.count(i) for i in range(n)) for w in itertools.product(range(n),repeat=k))
            for occ,size in types.items():
                largest=np.linalg.eigvalsh(np.ones((size,size)))[-1]
                want=math.factorial(k)//math.prod(math.factorial(s) for s in occ)
                assert abs(largest-want)<1e-10 and want<=math.factorial(k)
                ct['type_spectral_blocks']+=1
            if k<=n:assert max(types.values())==math.factorial(k)
            p=np.arange(1,n+1,dtype=float);p/=sum(p)
            a=unique(p,k);b=a/math.factorial(k)
            assert a+1e-12>=1-math.comb(k,2)*np.dot(p,p) and b<=1/math.factorial(k)+1e-12
            ct['collision_probability_floors']+=1
    # Direct Hilbert-space effect implementation in a space with degenerate charges.
    for labels,k in (([0,0,1],2),([0,1,1,2],2),([0,1,2],3),([0,0,1,2],3)):
        l=len(labels);words=list(itertools.product(range(l),repeat=k)); idx={w:i for i,w in enumerate(words)}
        E=np.zeros((len(words),)*2,complex)
        for i,w in enumerate(words):
            if len(set(labels[j] for j in w))<k: continue
            for u in itertools.permutations(w):E[idx[u],i]+=1/math.factorial(k)
        assert np.linalg.norm(E@E-E)<1e-13
        vv=unitary(l)[:,0];v=vv
        for _ in range(k-1):v=np.kron(v,vv)
        phase=np.exp(2j*np.pi*np.array(labels)/7)
        proba=np.vdot(v,E@v).real
        p=[sum(abs(vv[t])**2 for t,z in enumerate(labels) if z==j) for j in set(labels)]
        assert abs(proba-unique(p,k))<1e-12
        deg={}
        for i,w in enumerate(words):deg.setdefault(tuple(labels[j] for j in w),[]).append(i)
        Y=unitary(len(words));a=Y[:,:2]@Y[:,:2].conj().T/2
        sig=np.zeros_like(a)
        for inds in deg.values():sig[np.ix_(inds,inds)]=a[np.ix_(inds,inds)]
        dist=sum(np.trace(sig[np.ix_(inds,inds)]).real for lab,inds in deg.items() if len(set(lab))==k)
        assert abs(np.trace(E@sig)-dist/math.factorial(k))<1e-12;ct['correlated_degenerate_invariants']+=1
        # A common phase twirl has invariant marginals but unchanged acceptance.
        c=np.zeros_like(E)
        for j in range(7):
            b=phase**j*vv;h=b
            for _ in range(k-1):h=np.kron(h,b)
            c+=np.outer(h,h.conj())/7
        assert abs(np.trace(E@c).real-proba)<1e-12
        ct['memory_shared_twirl_controls']+=1
    for k in (1,2,3,4):
        for anc in (1,2,3):
            for rep in range(2):chrono(3,k,anc)
    return ct
print(json.dumps(run(),sort_keys=True,indent=2))
