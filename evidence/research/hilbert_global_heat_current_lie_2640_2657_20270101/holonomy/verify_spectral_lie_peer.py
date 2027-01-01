"""Independent exact-coordinate check of spectral62's full Hermitian Lié dispersion.
Uses integer Bloch vectors, nonuniform finite laws, exact rational trace moments, and
an independent four-copy generator orientation check. Not a BGS asymptotic simulation.
"""
if not __debug__: raise RuntimeError('assertions required')
import itertools as I
import json
from collections import Counter
from fractions import Fraction as F
import numpy as np
C=Counter(); rng=np.random.default_rng(411175)
# Signed permutations are rotations of the integer Bloch sphere (all determinant +1).
rots=[]
for p in I.permutations(range(3)):
    for s in I.product((-1,1),repeat=3):
        a=np.array([[int(j==p[i])*s[i] for j in range(3)] for i in range(3)],dtype=int)
        if round(np.linalg.det(a))==1: rots.append(a)
def br(x,y):
    z=(int(x[1]*y[2]-x[2]*y[1]),int(x[2]*y[0]-x[0]*y[2]),int(x[0]*y[1]-x[1]*y[0])); return 4*sum(a*a for a in z)
for i in range(15):
    a=np.array([i%3+1,2-i%4,-3+i%2],dtype=int); t=int(a@a)
    G=[rots[k] for k in rng.choice(24,3,replace=False)]; wt=(1,2,4); H=[g@a for g in G]
    U,V=[rots[k] for k in rng.choice(24,2,replace=False)]; X=[U@x for x in H]; Y=[V@x for x in H]
    same=F(sum(w*br(x,y) for w,x,y in zip(wt,X,Y)),7)
    indep=F(sum(wt[j]*wt[k]*br(X[j],Y[k]) for j,k in I.product(range(3),repeat=2)),49)
    for n in range(1,5):
        fourth=comm=sq=0
        for ids in I.product(range(3),repeat=n):
            weight=int(np.prod([wt[k] for k in ids])); vals=[H[k] for k in ids]
            for signs in I.product((-1,1),repeat=n):
                x=sum(e*y for e,y in zip(signs,vals)); norm=int(x@x); fourth+=weight*norm*norm
                comm+=weight*br(U@x,V@x); sq+=weight*norm; C['exact_weighted_Bloch_sign_tuples']+=1
        norm=7**n * 2**n
        assert F(sq,norm*n*t)==1 and F(fourth,norm*n*n*t*t)<=4
        assert F(comm,norm*n*n*t*t)<=3*(same+indep)/(t*t)
        C['exact_weighted_full_commutator_bounds']+=1
# Spiked Hermitians with a diagonal orbit show why balancing and noncommutation are distinct.
for d in range(3,6):
    n=d-1; t=d-1; ramp=0; denom=d**n*2**n
    for ids in I.product(range(d),repeat=n):
        for signs in I.product((-1,1),repeat=n):
            z=[sum(s*(d*int(i==k)-1) for i,s in zip(ids,signs)) for k in range(d)]
            y2=F(sum(x*x for x in z),d*n*t); y4=F(sum(x**4 for x in z),d*n*n*t*t)
            if y2>=F(1,2) and y4<=400:
                ramp+=1; assert min(z)<0 and max(z)>0
            C['exact_diagonal_spike_realizations']+=1
    assert F(ramp,denom)>=F(3,80); C['exact_spike_balance_probabilities']+=1
# Verify the derivative signs independently of the scalar Bloch representation.
def embed(a,idx):
    z=np.array([[1.+0j]]); d=len(a)
    for k in range(4): z=np.kron(z,a if k==idx else np.eye(d))
    return z
def J(a): return sum(embed(a,k) if k<2 else -embed(a.conj(),k) for k in range(4))
maxerr=0.
for d in (2,3):
    for rep in range(22):
        a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); a=(a+a.conj().T)/2
        b=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); b=(b+b.conj().T)/2
        ja,jb=J(a),J(b); dif=J(1j*(a@b-b@a))-1j*(ja@jb-jb@ja); maxerr=max(maxerr,float(np.max(abs(dif))))
        assert np.max(abs(dif))<3.e-13; C['independent_four_leg_Ward_commutator_checks']+=1
print(json.dumps({'counts':dict(sorted(C.items())),'max_four_leg_error':maxerr},sort_keys=True,indent=2))
