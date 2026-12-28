#!/usr/bin/env python3
"""Exact finite checks of charge-coordinate/root identity and arithmetic
in TRACE1804. Not a reproof of any semiclassical input or Aldous theorem."""
from itertools import product,permutations
from fractions import Fraction as F
import random
import numpy as np
if not __debug__:
    raise RuntimeError("fail closed under -O")
rng=random.Random(1804)
def sq(A): return sum(int(x)**2 for x in A.flat)
def I(n): return np.eye(n,dtype=object)
def unit(n,a,b):
    A=np.zeros((n,n),dtype=object); A[a,b]=1; return A
def tensor(mats):
    A=np.ones((1,1),dtype=object)
    for a in mats: A=np.kron(A,a)
    return A
def J(n,r,a,b): return sum((tensor([unit(n,a,b) if j==k else I(n) for j in range(r)]) for k in range(r)),start=np.zeros((n**r,n**r),dtype=object))
def comm(A,X):return A@X-X@A
def givens(n,a,b,p,q,d):
    assert p*p+q*q==d*d
    G=d*I(n);G[a,a]=p;G[b,b]=p;G[a,b]=q;G[b,a]=-q
    return G
def perm_operator(n,r,p):
    A=np.zeros((n,n),dtype=object)
    for j,k in enumerate(p):A[k,j]=1
    return tensor([A]*r)

case_count=0;weight_count=0;root_checks=0;swap_count=0;casimir_count=0
for n,r in [(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2)]:
    basis=list(product(range(n),repeat=r));dimen=n**r
    counts=[tuple(s.count(a) for a in range(n)) for s in basis]
    qs={}
    for i,j in product(range(dimen),repeat=2):
        q=tuple(a-b for a,b in zip(counts[i],counts[j]));qs.setdefault(q,[]).append((i,j))
    roots={(a,b):J(n,r,a,b) for a,b in product(range(n),repeat=2)}
    # Deterministic rational rotations, W=A/d exact.
    for trial in range(3):
        A=I(n);d=1
        for k in range(2):
            a,b=rng.sample(range(n),2); p,q,f=rng.choice([(3,4,5),(5,12,13),(-3,4,5)])
            A=givens(n,a,b,p,q,f)@A;d*=f
        assert np.array_equal(A.T@A,d*d*I(n))
        V=tensor([A]*r); dv=d**r
        assert np.array_equal(V.T@V,dv*dv*I(dimen))
        P=A*A; K=P.T@P
        assert all(sum(K[a,:])==d**4 for a in range(n))
        for charge,indices in qs.items():
            X=np.zeros((dimen,dimen),dtype=object)
            for i,j in indices:X[i,j]=rng.randrange(-3,4)
            if not sq(X):X[indices[0]]=1
            assert all(np.array_equal(comm(roots[a,a],X),charge[a]*X) for a in range(n))
            # Exact centered charge estimate on a transformed error:
            Y=V@X@V.T-dv*dv*X
            lhs=sum(sq(comm(roots[a,a],Y)-charge[a]*Y) for a in range(n))
            cap=(4*r)**2*sq(Y)
            assert lhs<=cap
            # Root energy and diagonal residue at common denominator d^4.
            D={(a,b):comm(roots[a,b],X) for a,b in roots}
            rr=sum(int(K[b,c])*sq(D[b,c]) for b,c in product(range(n),repeat=2) if b!=c)
            diag=sum((sum(int(P[a,b])*charge[b] for b in range(n))-d*d*charge[a])**2*sq(X) for a in range(n))
            assert lhs==(rr+diag)*d**(4*r-4)
            if all(q==0 for q in charge):
                assert diag==0
                assert lhs<=4*r*r*sq(Y)
            # Root characters shifted exactly, supports disjoint.
            for b,c in product(range(n),repeat=2):
                if b==c:continue
                shift=list(charge);shift[b]+=1;shift[c]-=1
                assert all(np.array_equal(comm(roots[a,a],D[b,c]),shift[a]*D[b,c]) for a in range(n))
                root_checks+=1
            for a,b in product(range(n),repeat=2):
                if a>=b or charge[a]==charge[b]:continue
                p=list(range(n));p[a],p[b]=p[b],p[a]
                S=perm_operator(n,r,p);SX=S@X@S.T
                assert sum(int(x)*int(y) for x,y in zip(SX.flat,X.flat))==0
                assert sq(SX-X)==2*sq(X)
                swap_count+=1
            case_count+=1
        weight_count+=len(qs)
        # Permutation averaging in exact zero charge validates equal root norms
        # and normalization of weighted vs unweighted Casimir, all integer.
        X=np.zeros((dimen,dimen),dtype=object)
        for i,j in qs[(0,)*n]:X[i,j]=rng.randrange(-3,4)
        Y=sum((S@X@S.T for p in permutations(range(n)) for S in [perm_operator(n,r,p)]),start=np.zeros_like(X))
        ds=[sq(comm(roots[a,b],Y)) for a,b in roots if a!=b]
        assert len(set(ds))==1
        assert all(sq(comm(roots[a,a],Y))==0 for a in range(n))
        tot=sum(int(K[a,b]) for a,b in roots if a!=b)
        energy=sum(int(K[a,b])*sq(comm(roots[a,b],Y)) for a,b in roots if a!=b)
        assert energy*n*(n-1)==tot*sum(ds)
        casimir_count+=1
# Exact balanced dominant weights for Casimir value ≥ 2N, q≠0 at degree≤3.
highest=0
for n in range(2,9):
    for w in product(range(-3,4),repeat=n):
        if tuple(sorted(w,reverse=True))!=w or sum(w)!=0 or sum(abs(a) for a in w)>6 or not any(w):continue
        q2=sum(a*a for a in w); first=sum(w[i]-w[j] for i,j in product(range(n),repeat=2) if i<j and (i==0 or j==n-1))
        assert first==(n-1)*(w[0]-w[-1])
        assert q2+sum(w[i]-w[j] for i,j in product(range(n),repeat=2) if i<j)>=2*n
        highest+=1
# Torsion annihilator and no-wrap radius; finite exact check.
B=((3,2),(4,3));L=((3,-4),(-2,3));Tv=((2,4),(2,2));Q=F
assert Tv[0][0]*Tv[1][1]-Tv[0][1]*Tv[1][0]==-4
assert max(sum(abs(x) for x in row) for row in L)==7
cent=lambda x:x-x.__floor__()
for s in product([Q(0),Q(1,2)],repeat=2):
    assert all(cent(sum(a*b for a,b in zip(v,s)))==0 for v in Tv)
    assert all(cent(sum(a*b for a,b in zip(row,s))-b)==0 for row,b in zip(L,s))
    assert (s==(0,0))==all(cent(sum(a*b for a,b in zip(l,s)))==0 for l in [(7,0),(0,1)])
torus=0
for den in [41,82,123,205]:
    for i,j in product(range(den),repeat=2):
        s=(F(i,den),F(j,den)); ev=all(cent(sum(a*b for a,b in zip(v,s)))==0 for v in Tv)
        assert ev==(all(cent(2*x)==0 for x in s))
        torus+=1
assert 7*F(1,1000)+585*F(1,10**80)<F(1,100)
assert 8*F(1,20)<1
# Ceiling guard applies once τN≥1.
ns=0
for k in range(50,151):
    x=F(41**k,10**80)
    if x>=1:
        ceil=-(-64*x).__floor__()
        assert 9*ceil<=585*x
        ns+=1
print('PASS exact charge-energy instances',case_count,'weight groups',weight_count,'root-character checks',root_checks,'orthogonal unequal-charge swaps',swap_count)
print('PASS permutation average weighted Casimir cases',casimir_count,'dominant integral Casimir weights',highest)
print('PASS torsion grid labels',torus,'literal cutoff tower levels',ns,'half-torsion phase tests=4')
