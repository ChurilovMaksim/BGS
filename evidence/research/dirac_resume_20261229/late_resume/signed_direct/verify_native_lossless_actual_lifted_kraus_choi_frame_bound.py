if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json
import numpy as np
rng=np.random.default_rng(763)
# Positive rank-one superoperator reshape test on actual index convention.
cases=0
for n in range(2,9):
    for _ in range(20):
        x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        R=x@x.conj().T;L=y@y.conj().T
        P=np.outer(R.reshape(-1), L.reshape(-1).conj())
        resh=P.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n)
        assert np.allclose(resh,np.kron(R,L.conj()))
        assert np.isclose(np.linalg.norm(resh,2),np.linalg.norm(R,2)*np.linalg.norm(L,2))
        cases+=1
# Exact positivity block inequality in scalar rank-one case.
blockcases=0
for a in [F(i,10) for i in range(-4,5)]:
    for b in [F(i,10) for i in range(-4,5)]:
        for x in range(0,10):
            for y in range(0,10):
                assert (a*x+b*y)**2<= (abs(a)*x+abs(b)*y)**2
                blockcases+=1
print(json.dumps({'status':'PASS','rank_one_choi_reshuffles':cases,'positive_block_controls':blockcases},sort_keys=True))
