#!/usr/bin/env python3
"""Independent small synthetic checks of compressed signed-filter inertia
and origin-averaged strip loss; not a native random-pulse simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np


def audit():
    gen=np.random.default_rng(41302202)
    cases=0
    for r in (3,6,9,13):
        for q in range(1,r+1):
            for pos in range(q+1):
                # Full row rank near shell; any noncommuting local metric.
                v,_=np.linalg.qr(gen.normal(size=(r,r))+1j*gen.normal(size=(r,r)))
                u,_=np.linalg.qr(gen.normal(size=(q,q))+1j*gen.normal(size=(q,q)))
                s=gen.uniform(np.sqrt(.5),np.sqrt(1.5),q)
                w=(u*s)@v[:q]
                vals=np.r_[gen.uniform(.4,1.3,pos),-gen.uniform(0,200,q-pos)]
                # Huge disparity in positive/negative weights; no gap on negative side needed.
                h=w.conj().T@(vals[:,None]*w)
                t=gen.normal(size=(r,r))+1j*gen.normal(size=(r,r))
                t=(t+t.conj().T)/2
                t*=.03/max(np.linalg.norm(t,2),1)
                # Positive tiny eigenvalues of t outside the near span are discarded.
                assert np.sum(np.linalg.eigvalsh(h+t)>.1)==pos
                cases+=1
    # Adversarial ties: the measure may contain arbitrary multiplicities.
    for n in (41,83):
        ps=gen.integers(0,n,size=n)
        d=.4; eta=.025
        # The exact average over centers of # points in the outer-minus-inner strip.
        # Integrate on intervals of all geometric endpoints, rather than a random sample.
        ends={0.,float(n)}
        for p in ps:
            ends.update((float(a)%n) for a in (p-d,p+d,p-(d-eta),p+(d-eta)))
        ends=sorted(ends);tot=0.
        for lo,hi in zip(ends,ends[1:]):
            y=(lo+hi)/2
            dist=np.abs((ps-y+n/2)%n-n/2)
            tot+=(hi-lo)*np.sum((d-eta<=dist)&(dist<d))
        assert abs(tot/n-2*eta)<1.e-12
    print("PASS independent compressed inertia (all near signatures):",cases,
          "; exact-piecewise origin strip integrals N=41,83")


if __name__=='__main__': audit()
