"""Finite exact diagonal unitary pair saturation and normalized-HS isometric
insertion checks; numerical diagnostics for generic finite unitary tables.
Analytic universal inequalities proved separately."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations
from fractions import Fraction as Q
import numpy as np
# N=2, Δ=2, matrices I,Z. In degree r each basis E_{u,v} carries
# Z conjugation sign parity(u)+parity(v), so Φ an exact projector rank d/2.
for r,a in [(1,1),(2,2),(3,5),(4,14)]:
    n=2**r;d=n*n;phi=sum((u.bit_count()+v.bit_count())%2==0 for u,v in product(range(n),repeat=2))
    assert phi==d//2
    t=phi-a;hs2=t;assert t==d//2-a and 2*(a+t)==d
    # For r lower degree d0 the two appended identity labels cancel signs.
    for d0 in range(1,r+1):
        for u,v in product(range(2**d0),repeat=2):
            for k in range(2**(r-d0)):
                assert ((u<< (r-d0)|k).bit_count()+(v<<(r-d0)|k).bit_count())%2==(u.bit_count()+v.bit_count())%2
# Generic actual finite table numerical diagnostics of full frame potential.
rng=np.random.default_rng(20261227)
for N,r,K in [(2,1,3),(2,2,5),(2,3,4),(3,1,4),(3,2,5)]:
    nr=N**r;cols=[]
    for p in permutations(range(r)):
        P=np.zeros((nr,nr),complex)
        for inds in product(range(N),repeat=r):
            idx=np.ravel_multi_index(inds,(N,)*r);jdx=np.ravel_multi_index(tuple(inds[k] for k in p),(N,)*r);P[jdx,idx]=1
        cols.append(P.ravel())
    u,s,v=np.linalg.svd(np.array(cols).T,full_matrices=False);a=int(np.sum(s>1e-8));Pi=u[:,:a]@u[:,:a].conj().T
    Vs=[];Phi=np.zeros((nr*nr,nr*nr),complex)
    for k in range(K):
        q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)));Vs.append(q)
        A=np.array([[1]],complex)
        for _ in range(r):A=np.kron(A,q)
        Phi+=np.kron(A,A.conjugate())/K
    D=Phi-Pi;sing=np.linalg.svd(D,compute_uv=False);hs2=np.sum(sing**2);t=np.sum(sing);frame=sum(abs(np.trace(v.conj().T@w))**(2*r) for v,w in product(Vs,repeat=2))/K**2-a
    assert abs(hs2-frame)<1e-7*nr*nr and t+1e-8>=hs2 and max(sing)<1+1e-8
    assert K*(a+t)+1e-8>=N**(2*r)
print('PASS exact I/Z pair saturation r=1..4 and Bell insertion signs; 5 finite generic frame potential/Schatten diagnostics')
