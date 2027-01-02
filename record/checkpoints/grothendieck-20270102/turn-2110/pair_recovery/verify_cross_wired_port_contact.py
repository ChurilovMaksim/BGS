import numpy as np
from itertools import permutations
rng=np.random.default_rng(4130)
cases=0;bad=0;maxerr=0
for q in range(2,5):
 for pi in permutations(range(q)):
  # Positive occurrence i: g_pi(i)^* D_i g_i. Conjugate occurrence
  # q+i: g_i^* D_i* g_pi(i). A Wick permutation maps hol outlets to anti inlets.
  hol=list(range(q))+list(pi)
  anti=list(pi)+list(range(q))
  allowed=[p for p in permutations(range(2*q)) if all(hol[i]==anti[p[i]] for i in range(2*q))]
  assert len(allowed)==2**q
  selfpair=tuple(list(range(q,2*q))+list(range(q)))
  assert selfpair in allowed and all(selfpair[i]!=i for i in range(2*q))
  for p in allowed:
   if any(p[i]==i for i in range(2*q)):continue
   if p==selfpair:continue
   cross=False
   for j in range(1,q):
    out=sum(i%q==j and p[i]%q!=j for i in range(2*q))
    inc=sum(i%q!=j and p[i]%q==j for i in range(2*q))
    assert out==inc
    cross|=out>0
   if not cross:bad+=1
  # Exact separated endpoint cross wiring, arbitrary distinct ports.
  N=7;v=rng.normal(size=(q,N))+1j*rng.normal(size=(q,N));v/=np.linalg.norm(v,axis=1)[:,None]
  a=rng.normal(size=(q,N))+1j*rng.normal(size=(q,N));b=rng.normal(size=(q,N))+1j*rng.normal(size=(q,N))
  left=np.array([np.vdot(a[i],v[i]) for i in range(q)])
  # sign convention: vec right endpoint bar(v_pi(i)); row b_pi(i) for diagonal source after T.
  rtx=np.prod([left[i]*np.vdot(v[i],b[pi[i]]) for i in range(q)])
  # Recompute correct right wiring permutation inverse by matching b_j index.
  inv=np.argsort(pi)
  crossv=np.prod([left[i]*1 for i in range(q)])*np.prod([np.vdot(v[inv[j]],b[j]) for j in range(q)])
  maxerr=max(maxerr,abs(rtx-crossv)/(1+abs(rtx)))
  cases+=1
assert bad==0 and maxerr<1e-12
print(dict(permutation_cases=cases,nonreference_cross_failures=bad,max_distinct_port_matched_endpoint_error=maxerr))
