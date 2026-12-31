"""Finite adverse checks accompanying the cut/decoder audit."""
import sys
if not __debug__:
    raise RuntimeError("Run without -O or -OO; verification requires assertions")
import itertools
from collections import Counter
import json
import numpy as np


def comm(a,b):
    return a@b-b@a


def hsn(a):
    return np.vdot(a,a).real/len(a)


def op(v,n,a):
    a=np.moveaxis(a,n,0)
    return np.moveaxis((v@a.reshape(v.shape[1],-1)).reshape(a.shape),0,n)


def main():
    rng=np.random.default_rng(763552); c=Counter(); largest_same=0.
    for d in [3,4,5]:
        gen=[]
        for i,j in itertools.product(range(d),repeat=2):
            gen.append(np.roll(np.diag(np.exp(2j*np.pi*j*np.arange(d)/d)),i,axis=0))
        for rank in [1,2]:
            if 2*rank>d: continue
            n=max(1,d//(2*rank))
            a=rng.normal(size=(d,rank))+1j*rng.normal(size=(d,rank))
            v=np.linalg.qr(a)[0]; P=v@v.conj().T
            gates=[np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0] for _ in range(2)]
            pk=[np.stack([u.conj().T@h@P@h.conj().T@u for h in gen]) for u in gates]
            ak=[x.mean(axis=0) for x in pk]
            x,y=[z-aa for z,aa in zip(pk,ak)]
            ij=np.stack([[comm(a,b) for b in y] for a in x])
            avg_same=np.mean([hsn(ij[i,i]) for i in range(len(gen))])
            avg_ind=np.mean([hsn(t) for row in ij for t in row])
            if n==2:
                # Fully enumerated: centered draws whose index occurs only once vanish.
                val=0.
                for i,j in itertools.product(range(len(gen)),repeat=2):
                    val+=hsn(ij[i,i]+ij[j,j]+ij[i,j]+ij[j,i])
                val/=len(gen)**2
                assert val<=6*n*n*(avg_same+avg_ind)/2+1.e-10
                for a,b,g,h in itertools.product(range(n),repeat=4):
                    mul=Counter((a,b,g,h))
                    if 1 not in mul.values():
                        continue
                    inner=0j
                    for i,j in itertools.product(range(len(gen)),repeat=2):
                        v=(i,j)
                        inner+=np.vdot(ij[v[a],v[b]],ij[v[g],v[h]])/d
                    assert abs(inner)/len(gen)**2<1.e-10
                    c['explicit_centered_singletons']+=1
                largest_same=max(largest_same,hsn(np.mean([ij[i,i] for i in range(len(gen))],axis=0)))
            assert np.allclose(ak[0],P.trace().real/d*np.eye(d))
            c['weyl_cut_distributions']+=1
    # Deliberate correlated non-Haar sample where E[X_i^k,X_i^l] is NOT zero.
    P=np.diag([1.,0.]); H=np.array([[1.,1],[-1,1.]])/np.sqrt(2)
    a=np.stack([P,np.eye(2)-P]); b=np.stack([H@p@H.T for p in a])
    aa=a-np.eye(2)/2; bb=b-np.eye(2)/2
    assert hsn(np.mean([comm(x,y) for x,y in zip(aa,bb)],axis=0))>.2
    c['nonzero_diagonal_mean_counterexample']+=1
    # Four replacement legs for arbitrary effects and independent gates: include nonprojective effects.
    for _ in range(160):
        n=3; v=rng.normal(size=(n,n,n))+1j*rng.normal(size=(n,n,n));v/=np.linalg.norm(v)
        U=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for j in range(3)]
        P=U[0][:,:1]@U[0][:,:1].conj().T
        E,F=[a@np.diag(rng.uniform(size=n))@a.conj().T for a in U[1:]]
        err=lambda A,j: np.vdot(v,op(P,0,v)+op(A,j,v)-2*op(P,0,op(A,j,v))).real
        e,f=err(E,1),err(F,2)
        assert np.linalg.norm(op(P,0,v)-op(E,1,v))<=np.sqrt(e)+1.e-12
        G=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for j in range(3)]
        gv=v
        for j,g in enumerate(G): gv=op(g,j,gv)
        eps=np.linalg.norm(gv-v)
        Q=G[0]@P@G[0].conj().T
        assert np.linalg.norm(op(comm(P,Q),0,v))<=2*(np.sqrt(e)+np.sqrt(f)+eps)+1.e-10
        c['nonprojective_readouts']+=1
    print(json.dumps(dict(sorted(c.items())),sort_keys=True,indent=2))


if __name__=="__main__":
    main()
