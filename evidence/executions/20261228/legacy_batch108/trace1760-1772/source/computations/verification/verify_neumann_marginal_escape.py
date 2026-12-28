"""Finite complex projection-loss and static marginal-ratio checks only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np
rng=np.random.default_rng(413985)
count=0
for d in [3,5,11,41]:
    for k in [1,2,5,20,50]:
        for _ in range(10):
            F=rng.normal(size=d)+1j*rng.normal(size=d); F/=np.linalg.norm(F)
            v=F.copy(); loss=0.; marginal=0.
            for j in range(k):
                X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
                Q=np.linalg.qr(X)[0]
                r=int(rng.integers(1,d))
                P=Q[:,:r]@Q[:,:r].conj().T
                nxt=P@v
                loss+=np.linalg.norm(v-nxt)**2
                marginal+=np.linalg.norm(F-P@F)**2
                v=nxt
            p=np.linalg.norm(v)
            assert abs(loss-(1-p*p))<1e-12
            assert marginal+1e-12>=(1-p)/(1+p)
            count+=1
print('projection-ratio marginal escape finite checks:',count)
