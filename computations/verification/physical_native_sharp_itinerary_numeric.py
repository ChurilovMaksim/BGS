#!/usr/bin/env python3
"""Double-precision bare checks; finite literal cut/native matrices are
within the analytic perturbation bound shown. These SVD outputs are
diagnostics, not interval certificates or asymptotic evidence."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import json,sys
import numpy as np
from physical_native_sharp_itinerary_replay import labels,forced

def case(n):
    w=forced(0,0,3);q={k:np.asarray(v,dtype=np.int64) for k,v in labels(n).items()}
    e=pow(8,-1,n)
    def block(b,a):
        i=q[b].reshape(-1,1);j=q[a].reshape(1,-1)
        ph=(3*i*i-2*i*j+3*j*j)%n
        return np.exp(2j*np.pi*((-e*ph)%n)/n)/np.sqrt(n)
    B=np.eye(len(q[w[0]]),dtype=complex)
    for a,b in zip(w,w[1:]):B=block(b,a)@B
    C=B@block(0,0)@B
    def norms(A):
        s=np.linalg.svd(A,compute_uv=False)
        return dict(op=float(s[0]),nuclear=float(s.sum()),trace_abs=float(abs(A.trace())))
    a,b=norms(B),norms(C)
    assert a['op']<.98 and a['nuclear']<3 and b['nuclear']<=a['nuclear']
    return dict(N=n,one_bad_word=a,two_bad_words_one_free_step=b,
      absolute_nuclear_perturbation_bound_one=f'{12*n*n}e-80',
      absolute_nuclear_perturbation_bound_two=f'{26*n*n}e-80')
if __name__=='__main__':
    print(json.dumps([case(n) for n in (71,127,251,499,1009,2017,4001)], indent=2))
