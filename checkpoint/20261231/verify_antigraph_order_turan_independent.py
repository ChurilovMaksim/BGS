import numpy as np
rng=np.random.default_rng(3126)
def unit(n):
 Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return Q*(np.diag(R)/np.abs(np.diag(R))).conj()[None,:]
def dist(A,B):return np.sqrt(max(0.,2-2*abs(np.trace(A.conj().T@B))/len(A)))
worst=0;bad=0;checks=0
for n in (3,5,9,17):
 for _ in range(50):
  A,B,U,V=[unit(n)for _ in range(4)];W=B.conj().T@U.conj().T@A.conj().T;WP=V.conj().T@W;target=B.conj().T@(V@U).conj().T@A.conj().T
  left=dist(WP,target);expected=dist(U.conj().T@V@U,B@V@B.conj().T);wrong=dist(U@V@U.conj().T,B@V@B.conj().T);worst=max(worst,abs(left-expected));bad+=abs(left-wrong)>1e-4;checks+=1
assert worst<1e-12 and bad>190
worst_t=0;tc=0
for m in (3,7,11):
 for Z in range(1,80):
  labels=rng.integers(0,m,size=Z);counts=np.bincount(labels,minlength=m);edges=(Z*Z-int(np.sum(counts**2)))//2;bound=(Z*Z/m-Z)/2
  assert edges+1e-12>=bound;tc+=1
print(dict(order_checks=checks,left_identity_max_error=worst,wrong_adjoint_rejected=bad,turan_checks=tc,scope='finite arbitrary unitary ordered algebra and elementary graph counting; not actual scalar moment or near-perfect tail proof'))
