"""Exact centered clock arithmetic and finite PSD Gram rank controls.
Random phases are comparison fixtures, not a physical spectrum simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import itertools, math
from fractions import Fraction
import numpy as np
for B in range(1,501):
    assert 3*sum((2*j-B+1)**2 for j in range(B))==B*(B*B-1)
    assert sum((Fraction(j)-Fraction(B-1,2))**2 for j in range(B))==Fraction(B*(B*B-1),12)
print('exact centered clock sums: 1000')
rng=np.random.default_rng(796826)
count=0
for N,k in [(5,2),(7,2),(8,3),(10,2),(12,2)]:
    inds=list(itertools.combinations(range(N),k))
    D=len(inds)
    for B in [2,3,min(D-1,N),min(D-1,2*N),D,D+3]:
        for _ in range(3):
            th=rng.uniform(-np.pi,np.pi,N)
            z=np.exp(1j*np.array([sum(th[i] for i in S) for S in inds]))
            p=np.sort(np.angle(z))
            gaps=np.diff(np.r_[p,p[0]+2*np.pi]); j=int(np.argmin(gaps))
            theta=gaps[j]; assert theta<=2*np.pi/D+1e-12
            phases=np.exp(1j*theta*np.arange(B))
            assert abs(phases.mean())+1e-12>=1-np.pi**2*(B*B-1)/(6*D*D)
            L=int(rng.integers(-100,101))
            A=z[None,:]**(L+np.arange(B)[:,None])/np.sqrt(B)
            G=A.conj().T@A
            eig=np.linalg.eigvalsh(G)
            assert np.max(abs(np.diag(G)-1))<1e-12
            assert np.linalg.matrix_rank(G,tol=1e-8)<=min(D,B)
            assert np.sum(eig**2)+1e-9>=D*D/B
            assert np.max(abs(eig-1))+1e-10>=D/B-1
            count+=1
print('phase packing and Gram rank controls:',count)
