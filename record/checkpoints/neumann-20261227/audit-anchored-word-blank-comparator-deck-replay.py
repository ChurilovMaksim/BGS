#!/usr/bin/env python3
"""Independent exact finite guards for anchored word/blank deletion, sparse
itinerary edits and optimal deleted Fourier comparator. No numerical claim
about a giant native coherent subtotal."""
from fractions import Fraction as Q
import itertools, math
from collections import Counter
import numpy as np
# Fixed seam guard/no-alias margin: R'=3(J+4), J<N/100.
for N in (41**2,41**3,41**4,41**6):
    for J in (0,1,N//100-1):
        R=3*(J+4)
        assert 2*(7*R+J)**2<N*N
# Old blank trims: length large relative to log trims/fixed seam guard;
# a cyclic interval can cross the cut, but must retain a nonwrapping piece.
for m in (197,500,1103):
    for B in (120,151,180):
        if B>=m:continue
        for start in range(m):
            # positions of an old window, then discard both ends + global seam
            h=10;guard=5
            seq=[(start+j)%m for j in range(h,B+1-h)]
            good=set(x for x in seq if guard<=x<=m-guard)
            runs=[];idx=0
            for k in sorted(good):
                if not runs or k!=runs[-1][-1]+1:runs.append([k])
                else:runs[-1].append(k)
            assert max(map(len,runs),default=0)-1>=B//3
# Hamming edit word count exactly, no selected superset substitution.
for K,H in ((2,4),(3,3),(4,2)):
    reference=tuple(j%K for j in range(H+1));words=list(itertools.product(range(K),repeat=H+1))
    for s in range(H+2):
        actual={w for w in words if sum(a!=b for a,b in zip(w,reference))<=s}
        generated=set()
        for j in range(s+1):
            for sites in itertools.combinations(range(H+1),j):
                for replacements in itertools.product(*[tuple(a for a in range(K) if a!=reference[t]) for t in sites]):
                    x=list(reference)
                    for t,z in zip(sites,replacements):x[t]=z
                    generated.add(tuple(x))
        assert actual==generated
        assert len(actual)==sum(math.comb(H+1,j)*(K-1)**j for j in range(s+1))
print("Clean alias/ordinary cut and exact sparse-edit library guards passed")

# Finite optimal deleted comparator on a product group, direct character
# evaluation and exact coefficients. Nontrivial 2-primary quotient and odd
# primary annihilator inclusion tested; group size chosen comfortably.
# This is not a native spectrum. Tests are exact except displayed cosines.
for p in (13,19,31):
    # G=(Z/(2p))², D_m analogue, order-two character parity of first coord.
    mod=2*p; D=mod*mod; N=3; K=N*N
    B={(0,0)}
    # Include the anisotropic p-primary annihilator for one odd quotient.
    B|={(2*j,0) for j in range(p)}
    B|={(1,1),(mod-1,mod-1)}
    assert all(((-x)%mod,(-y)%mod) in B for x,y in B)
    R0=set(itertools.product(range(mod),repeat=2))-B
    M=len(R0);b=sum((-1)**x for x,y in R0)
    assert abs(b)<=len(B)
    cp=Q(K-2,M+b);cm=Q(K,M-b);c=(cp+cm)/2;d=(cp-cm)/2
    assert c*M+d*b==K-1 and c*b+d*M==-1
    f={a:(Q(1) if a==(0,0) else (c+d*(-1)**a[0] if a in R0 else Q(0)))
       for a in itertools.product(range(mod),repeat=2)}
    fp={a:v*((-1)**a[0]) for a,v in f.items()}
    assert sum(f.values())==K and sum(fp.values())==0
    assert all(abs(v)==abs(fp[a]) for a,v in f.items())
    ell=sum(v*v for a,v in f.items() if a!=(0,0))
    assert Q((K-1)**2,M)<=ell<=Q(K*(K-1),D-2*len(B))
    assert abs(c)+abs(d)<=Q(K,D-2*len(B))
    # Positive inversion (exact margin from bound; numeric independent test).
    assert (abs(c)+abs(d))*len(B)<1
    z=np.zeros((mod,mod),complex);zp=z.copy()
    for a,v in f.items():z[a]=float(v);zp[a]=float(fp[a])
    X=np.fft.fft2(z).real;Xp=np.fft.fft2(zp).real
    assert np.min(X)>-1e-10 and np.max(X)<=K+1e-10
    assert abs(X[0,0]-K)<1e-10 and abs(Xp[0,0])<1e-10
    assert np.max(abs(Xp-np.roll(X,p,axis=0)))<1e-10
    # q(x)=x_1 mod p, fibres contain the half-period shift.
    for q in range(p):
        for array in (X,Xp):
            assert abs(sum(array[x,y] for x in range(mod) for y in range(mod) if x%p==q)/(2*mod)-1)<1e-10
    print("Exact Fourier min ell² and deck test:",p,"Bsize",len(B),"group",D,float(ell))
print("All anchored sparse-edit comparator controls passed.")
