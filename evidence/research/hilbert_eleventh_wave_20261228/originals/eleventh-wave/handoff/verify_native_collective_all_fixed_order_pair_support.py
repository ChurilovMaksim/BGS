#!/usr/bin/env python3
"""Finite constituent controls for all-fixed-order additive-charge rigidity.
Exact pairwise-but-not-fully-independent variance and balanced multiset tests;
generic finite torus adjoint/projector and transpose identities, not native
semiclassical gap or punctured pair ergodicity proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter
from fractions import Fraction
import numpy as np
import json

def variance_controls():
    rng=np.random.default_rng(20261227); cases=0; non_full=0
    for p in (3,5,7,11,13,17):
        xy=list(product(range(p),repeat=2))
        # p+1 pairwise independent uniform variables on only p² sample points.
        cols=[[(x+a*y)%p for x,y in xy] for a in range(p)]+[[y for x,y in xy]]
        for i,j in product(range(p+1),repeat=2):
            if i!=j: assert Counter(zip(cols[i],cols[j]))==Counter({(x,y):1 for x,y in xy})
        for t in range(2,p+2):
            for _ in range(15):
                f=[int(a) for a in rng.integers(-9,10,size=p)]
                if len(set(f))<2: f[0]+=1
                b=[int(a) for a in rng.integers(-5,6,size=t-1)]; b.append(-sum(b))
                select=rng.choice(p+1,size=t,replace=False)
                sums=[sum(w*f[cols[j][k]] for w,j in zip(b,select)) for k in range(p*p)]
                mu=Fraction(sum(f),p); var=Fraction(sum(u*u for u in f),p)-mu*mu
                mv=Fraction(sum(sums),p*p); lhs=Fraction(sum(u*u for u in sums),p*p)-mv*mv
                assert lhs==var*sum(w*w for w in b) and (lhs>0)==any(b)
                if t>=3:
                    assert len(set(zip(*(cols[j] for j in select))))<=p*p<p**t
                    non_full+=1
                cases+=1
    return cases,non_full

def multiset_controls():
    rng=np.random.default_rng(922); n=0
    for r in range(1,13):
        for _ in range(40):
            a=[int(x) for x in rng.integers(0,2*r+1,size=r)];b=[int(x) for x in rng.integers(0,2*r+1,size=r)]
            c=Counter(a);d=Counter(b);charge={i:c[i]-d[i] for i in set(c)|set(d)}
            assert sum(charge.values())==0 and (all(z==0 for z in charge.values()))==(sorted(a)==sorted(b));n+=1
            b=list(rng.permutation(a));assert Counter(a)==Counter(b);n+=1
    return n

def kron_power(x,r):
    a=np.ones((1,1),complex)
    for _ in range(r):a=np.kron(a,x)
    return a

def unitary(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);d=np.diag(r);return q*(d/abs(d)).conj()

def quantum_controls():
    rng=np.random.default_rng(241);count=ncov=0;maximum=0.
    for n,r in ((3,1),(3,2),(3,3),(3,4),(5,1),(5,2)):
        d=n**r;z=np.exp(2j*np.pi*np.arange(n)/n);phase=np.diag(kron_power(np.diag(z),r));sums=np.array([sum(v)%n for v in product(range(n),repeat=r)]);mask=sums[:,None]==sums[None,:]
        assert np.allclose(phase[:,None]*phase[None,:].conj(),np.exp(2j*np.pi*(sums[:,None]-sums[None,:])/n))
        for _ in range(4):
            u=unitary(n,rng);Y=kron_power(u,r)
            X=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))*mask;X/=np.linalg.norm(X)
            def V(x):return Y@x@Y.conj().T
            x1=V(X)*mask;x2=V(x1)*mask;l1=np.linalg.norm(V(X)-x1);l2=np.linalg.norm(V(x1)-x2);L=1-np.linalg.norm(x2)**2
            err=abs(L-l1*l1-l2*l2);assert err<1e-10;maximum=max(maximum,err)
            for j in range(3):
                Uj=np.linalg.matrix_power(Y,j);D=Uj.conj().T@np.diag(phase)@Uj
                for m in (-n-1,-1,0,1,n+1):
                    Dm=np.linalg.matrix_power(D,m);loss=np.linalg.norm(Dm@X@Dm.conj().T-X)
                    assert loss<=2*np.sqrt(max(0,2*L))+1e-9;count+=1
            a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));a=a+a.conj().T
            err=np.max(abs(u.T@a.T@u.conj()-(u.conj().T@a@u).T));assert err<1e-10;maximum=max(maximum,float(err))
            # Row-major vectorization: physical outgoing/incoming factors carry Y and bar Y.
            if d<=27:
                xx=np.kron(Y,Y.conj())@X.reshape(-1);err=float(np.max(abs(xx-V(X).reshape(-1))));assert err<1e-10;maximum=max(maximum,err)
            ncov+=1
    return count,ncov,maximum

if __name__=='__main__':
    cv,cf=variance_controls();cm=multiset_controls();cq,ct,err=quantum_controls()
    print(json.dumps({'pairwise_variance_cases':cv,'non_fully_independent_cases':cf,'multiset_charge_cases':cm,'all_power_cases':cq,'transpose_covariance_cases':ct,'max_defect':err,'status':'PASS'},sort_keys=True))
