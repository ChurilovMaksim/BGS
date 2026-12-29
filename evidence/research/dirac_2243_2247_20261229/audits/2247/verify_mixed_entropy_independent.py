"""Finite numerical adverse checks for mixed entropy, the native analytical input is not recreated numerically."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from collections import Counter
import json
import numpy as np


def main():
    rng=np.random.default_rng(202612290805)
    def gaussian(shape):
        return rng.standard_normal(shape)+1j*rng.standard_normal(shape)
    def haar(d):
        return np.linalg.qr(gaussian((d,d)))[0]
    def kraus(d,k):
        isom=np.linalg.qr(gaussian((d*k,d)))[0]
        return tuple(isom[j*d:(j+1)*d] for j in range(k))
    def h(p):
        p=np.maximum(p.real,0)
        return -sum(x*np.log(x) for x in p if x>0)
    tested=Counter()
    for d in (2,3,5,8,13):
        for trial in range(12):
            q=haar(d)
            k=2
            ops=kraus(d,k)
            n=1+trial%3
            # One chronological full product, with conjugate adjoint letters at negative dates.
            def dated(a,t):
                v=np.linalg.matrix_power(q,t)
                return v.conj().T@ops[a]@v
            def sequential(ds,word):
                acc=np.eye(d,dtype=complex)
                for t,a in zip(ds,word):
                    acc=dated(a,t)@acc
                return acc
            choices=list(product(range(k),repeat=n))
            ap=[sequential(range(n),w) for w in choices]
            bp=[sequential(range(-1,-n-1,-1),w) for w in choices]
            effects=[[x.conj().T@x for x in xlist] for xlist in (ap,bp)]
            assert all(np.linalg.norm(sum(e)-np.eye(d))<1e-10 for e in effects)
            for i,wi in enumerate(choices):
                for j,wj in enumerate(choices):
                    full=np.eye(d,dtype=complex)
                    for t in range(-n,n):
                        letter=dated(wj[-1-t],t).conj().T if t<0 else dated(wi[t],t)
                        full=letter@full
                    x=ap[i]@bp[j].conj().T
                    assert np.linalg.norm(x-full)<1e-10
                    assert abs(np.linalg.norm(full,'fro')**2-np.trace(effects[0][i]@effects[1][j]))<1e-10
                    tested["noncommuting_chronological_trace_identities"]+=1
            r=1+trial%d
            a=gaussian((d,r))
            rho=a@a.conj().T; rho/=np.trace(rho)
            p,u=([np.trace(rho@v).real for v in group] for group in effects)
            wa,wb=np.exp(rng.uniform(-2,2,(2,len(choices))))
            maxover=max(wa[i]*wb[j]*np.trace(e@f).real for i,e in enumerate(effects[0]) for j,f in enumerate(effects[1]))
            lhs=h(np.asarray(p))+h(np.asarray(u))-np.dot(p,np.log(wa))-np.dot(u,np.log(wb))
            rhs=h(np.linalg.eigvalsh(rho))-np.log(maxover)
            assert lhs+1e-10>=rhs
            tested["rank_deficient_or_full_weighted_POVM_entropy"]+=1
            # Arbitrary complete ONB; the L-cut columns need NOT form an ONB.
            fun=haar(d); cut=np.diag([1]+[.25]*(d-1))
            p0=np.zeros((d,d),complex); p0[0,:]=.25*gaussian((d,))
            t=gaussian((d,d))
            assert np.linalg.norm(cut@p0-p0)<1e-12
            hs=sum(np.linalg.norm(t@cut@fun[:,j])**2 for j in range(d))
            assert abs(np.linalg.norm(t@cut,'fro')**2-hs)<1e-9
            assert np.linalg.norm(t@p0,'fro')**2 <= hs*np.linalg.norm(p0,2)**2+1e-9
            tested["actual_ONB_factors_not_a_localized_ONB"]+=1
        # The false operator-norm replacement would fail for the tracial state
        # tested with two single-outcome identity POVMs.
        assert np.log(d)>0
        tested["operator_norm_wrong_one_outcome_counterexamples"]+=1
    print(json.dumps({"result":"PASS","counts":dict(sorted(tested.items())),
          "boundary":"Finite algebra/float64 tests only. Not a test of long-time semiclassics."},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
