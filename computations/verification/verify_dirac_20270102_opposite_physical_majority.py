"""Finite peer controls: noncommuting physical projection, frame majorant, CDF quantile and angular cot threshold."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import numpy as np
from collections import Counter
import json
rng=np.random.default_rng(20270102);C=Counter()
def ck(v,k):
    if not v:raise ArithmeticError(k)
    C[k]+=1
for n in (7,13,31,43):
 for r in (2,4,6):
    X=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r));V=np.linalg.qr(X)[0];P=V@V.conj().T
    th=np.sort(rng.uniform(0,2*np.pi,n)); a=r/n; D=1/np.tan((.77-th)/2); v=V@(rng.normal(size=r)+1j*rng.normal(size=r));v/=np.linalg.norm(v)
    p=P.diagonal().real; val=0.
    for j in range(n):
        q=P[:,j]/np.sqrt(p[j]);c=np.vdot(q,v);w=v-q*c;w/=np.linalg.norm(w)
        ck(np.linalg.norm(P@w-w)<1e-14 and abs(w[j])<1.5e-14,'within-aperture and selected eigenvector orthogonality')
        vv=np.sqrt(a)*w;vv[j]+=np.sqrt(1-a)
        ck(abs(np.vdot(vv,D*vv).real-((1-a)*D[j]+a*np.vdot(w,D*w).real))<1e-10,'majority secular threshold cancellation')
        dd=(-2*(c*np.vdot(v,D*q)).real+abs(c)**2*np.vdot(q,D*q).real+abs(c)**2*np.vdot(v,D*v).real)/(1-abs(c)**2)
        ck(abs(dd-(np.vdot(w,D*w)-np.vdot(v,D*v)).real)<2e-10,'projection cot correction with noncommuting diagonal')
        if p[j]>=a/2:val+=np.linalg.norm(D*q)**2/n
    ck(val<=2*np.trace(P@((D*D)[:,None]*P)).real/(n*a)+1e-9,'qualified frame upper bound')
    ck(np.linalg.norm((np.eye(n)-P)@(np.eye(n)[:,0]*v[0]))>1e-9,'coordinate removal alone leaves physical plane')
print(json.dumps(dict(total=sum(C.values()),checks=C),sort_keys=True))
