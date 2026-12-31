"""Finite tests only. No native large-N estimate is a numerical consequence."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if not __debug__:
    raise RuntimeError("Run without -O or -OO; verification requires assertions")
import itertools
import json
from collections import Counter
import numpy as np


def terms(n, q, t, cross):
    for i in range(n):
        for j in range(n):
            if (j-i) % q == t:
                yield (i,j,j,i) if cross else (i,j,i,j)


def reduce(v, legs):
    rest = [a for a in range(v.ndim) if a not in legs]
    m = np.transpose(v, list(legs)+rest)
    m = m.reshape(np.prod([v.shape[a] for a in legs], dtype=int), -1)
    return m @ m.conj().T


def act(v, a, op):
    return np.moveaxis(np.tensordot(op, v, axes=(1, a)), 0, a)


def positive_eigs(m):
    return np.linalg.eigvalsh((m+m.conj().T)/2)


def main():
    rng = np.random.default_rng(20270101)
    counts = Counter()
    for n in range(2, 8):
        for q in range(1, n+1):
            if n % q:
                continue
            k = n//q
            members=[]
            for cross,t in itertools.product([False,True],range(q)):
                v = np.zeros([n]*4, dtype=complex)
                for idx in terms(n,q,t,cross):
                    v[idx] = 1/(k*np.sqrt(q))
                members.append(v.ravel())
            raw = np.array(members)
            gram = raw@raw.conj().T
            target=np.eye(2*q)
            target[0,q]=target[q,0]=1/k
            assert np.allclose(gram,target)
            u,s,_=np.linalg.svd(raw.T, full_matrices=False)
            r=np.sum(s>1.e-9)
            assert r==2*q-int(k==1)
            psi=u[:,:r].T.reshape([r]+[n]*4)/np.sqrt(r)
            counts['exact_block_frames']+=1
            for z in [psi, (1+.025*rng.standard_normal(psi.shape))*psi]:
                z=z / np.linalg.norm(z)
                for a in range(1,5):
                    ra=reduce(z,[0,a])
                    expect=np.eye(r*n)/(r*n)
                    eta=np.abs(positive_eigs(ra-expect)).sum()
                    others=[x for x in range(1,5) if x!=a]
                    triple=reduce(z,others)
                    eig,mat=np.linalg.eigh((triple+triple.conj().T)/2)
                    clip=(mat*np.minimum(np.maximum(0,eig),1/(r*n)))@mat.conj().T
                    assert np.trace(triple-clip).real<=eta/2+1.e-10
                    for j in range(3):
                        pair=(np.trace(clip.reshape([n]*6),axis1=j,axis2=j+3)).reshape(n*n,n*n)
                        full=reduce(z,[b for i,b in enumerate(others) if i!=j])
                        assert positive_eigs(full-pair).min()>-1.e-10
                        assert positive_eigs(pair).max()<=1/r+1.e-10
                        counts['pair_caps_exact_or_noisy']+=1
            # Verify Ward for Hermitian block family including non-real off-diagonal entries.
            for c in range(q):
                ix=[i for i in range(n) if i%q==c]
                for i,j in itertools.combinations_with_replacement(ix,2):
                    for mode in ([0] if i==j else [0,1]):
                        D=np.zeros((n,n),dtype=complex)
                        D[i,j]=1 if mode==0 else 1j
                        D[j,i]=np.conj(D[i,j])
                        y=act(psi,1,D)+act(psi,2,D)-act(psi,3,D.conj())-act(psi,4,D.conj())
                        assert np.linalg.norm(y)<1.e-9
                        counts['ward_markers']+=1
            # Chiral sign mutation must not pass even on the exactly horizontal code.
            y=act(psi,1,np.eye(n))+act(psi,2,np.eye(n))+act(psi,3,np.eye(n))-act(psi,4,np.eye(n))
            assert abs(np.linalg.norm(y)-2)<1.e-9
            assert r*(n*k)>=n*n
            # The Weyl channels form a one-design, and actual frame columns are fixed, not merely their span.
            A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            acc=np.zeros_like(A)
            for s,t in itertools.product(range(n),repeat=2):
                U=np.roll(np.diag(np.exp(2j*np.pi*t*np.arange(n)/n)),s,axis=0)
                acc+=U@A@U.conj().T/(n*n)
                out=act(act(act(act(psi,1,U),2,U),3,U.conj()),4,U.conj())
                assert np.linalg.norm(out-psi)<1.e-9
                counts['individual_gate_invariances']+=1
            assert np.linalg.norm(acc-np.trace(A)*np.eye(n)/n)<1.e-9
    # Invariant projection alone is insufficient: full code on 4 slots commutes as a
    # projection with everything but its maximally-entangled purification is not flat on R,a.
    n=2; r=n**4; p=np.eye(r).reshape([r]+[n]*4)/np.sqrt(r)
    ra=reduce(p,[0,1]); assert np.abs(positive_eigs(ra-np.eye(r*n)/(r*n))).sum()>1
    counts['invariant_projection_only_counterexample']=1
    print(json.dumps(dict(sorted(counts.items())),sort_keys=True,indent=2))


if __name__=="__main__":
    main()
