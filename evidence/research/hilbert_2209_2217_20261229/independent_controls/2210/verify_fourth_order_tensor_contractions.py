#!/usr/bin/env python3
if not __debug__:raise RuntimeError('run without optimization')
from itertools import permutations
from collections import Counter
import numpy as np
import json
ct=Counter();rng=np.random.default_rng(59)
for N in (2,3,4):
    for sample in range(2):
        T=np.zeros((N,N,N,N),np.int64)
        for t in range(3):
            A=rng.integers(-2,3,size=(N,N));B=rng.integers(-2,3,size=(N,N))
            A=A+A.T; B=B+B.T
            A[0,0]-=np.trace(A);B[0,0]-=np.trace(B)
            T+=np.einsum('ik,jl->ikjl',A,B)
        n4=int(np.sum(T*T))**2;assert n4>0
        for s in permutations(range(4)):
          for p in permutations(range(4)):
            si=[s.index(i) for i in range(4)];pi=[p.index(i) for i in range(4)]
            args=[]
            for h in range(4):args.extend((T,[h,si[h],4+h,4+pi[h]]))
            val=int(np.einsum(*args,[],optimize='greedy'))
            if any(s[h]==h or p[h]==h for h in range(4)):
                assert val==0;ct['exact_partial_trace_killed_diagrams']+=1
            else:
                assert abs(val)<=n4;ct['actual_loopfree_tensor_network_bounds']+=1
for N in (47,48,59,101):
    perms=list(permutations(range(4)))
    for p in perms:
        row=0
        for q in perms:
            if q==p:continue
            u=[q.index(x) for x in p];nc=0;seen=set()
            for a in range(4):
                if a in seen:continue
                nc+=1
                while a not in seen:seen.add(a);a=u[a]
            row+=N**nc
        assert 2*row<N**4
        ct['exact_weingarten_inverse_row_margins']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
