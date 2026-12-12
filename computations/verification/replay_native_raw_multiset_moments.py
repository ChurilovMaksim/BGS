#!/usr/bin/env python3
"""Finite exact/float controls for native multiset-sector lemmas; not a physical limit."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations
from collections import Counter, defaultdict
from math import gcd, factorial
import numpy as np


def tensor_power(A, r):
    B = np.array([[1]], dtype=object)
    for _ in range(r):
        B = np.kron(B, A)
    return B


def lie(A, r):
    n = len(A)
    eye = np.eye(n, dtype=object)
    out = np.zeros((n**r,n**r),dtype=object)
    for j in range(r):
        term = np.array([[1]], dtype=object)
        for k in range(r):
            term = np.kron(term,A if k == j else eye)
        out += term
    return out


def hsn2(A):
    return int(np.sum(A*A))


def run():
    dirichlet_checks = word_checks = invariant_checks = modular_checks = 0
    worst_singular = 0.
    m7_max_error = 0.
    for n,r in [(2,1),(2,2),(3,2),(3,3),(4,2),(4,3),(5,2)]:
        u=np.array([i*i+i+1 for i in range(n)],dtype=object)
        s=int(u@u); C=s*np.eye(n,dtype=object)-2*np.outer(u,u)
        assert np.array_equal(C.T@C,s*s*np.eye(n,dtype=object))
        P=C*C; W=P.T@P; L=tensor_power(C,r)
        multisets=[tuple(sorted(a)) for a in product(range(n),repeat=r)]
        J=[(a,b) for a in range(n**r) for b in range(n**r) if multisets[a]==multisets[b]]
        U=np.array([((-1)**i)*(i%13+1) for i in range(len(J))],dtype=object)
        for seed in range(3):
            v=np.zeros(L.shape,dtype=object)
            for i,(a,b) in enumerate(J):
                v[a,b]=U[(i+seed)%len(J)]
            left=0
            for row in C:
                H=lie(np.outer(row,row),r)
                left += hsn2(H@v-v@H)
            right=0; vectors=[]
            for x in range(n):
                for y in range(n):
                    E=np.zeros((n,n),dtype=object); E[x,y]=1
                    H=lie(E,r); w=H@v-v@H
                    if x==y:
                        assert hsn2(w)==0
                    else:
                        vectors.append(w.flatten())
                        right += int(W[x,y])*hsn2(w)
            assert left==right
            V=np.array(vectors,dtype=object); gram=V@V.T
            assert np.array_equal(gram,np.diag(np.diag(gram)))
            dirichlet_checks+=1
        K=np.array([[L[a,c]*L[b,d] for c,d in J] for a,b in J],dtype=object)
        lookup={z:i for i,z in enumerate(product(range(n),repeat=r))}
        basis=list(lookup)
        for p in permutations(range(r)):
            z=np.array([int(tuple(basis[a][i] for i in p)==basis[b]) for a,b in J],dtype=object)
            assert np.array_equal(K@z,s**(2*r)*z)
            invariant_checks+=1
        singular=np.linalg.svd(np.array(K,dtype=float)/(s**(2*r)),compute_uv=False)
        assert np.allclose(singular[:factorial(r)],1.,atol=2e-13)
        assert singular[factorial(r)]<1.-1e-10
        worst_singular=max(worst_singular,singular[factorial(r)])
        if n**r<=27:
            for m in (1,2,3):
                # Ordered time words of r-tuples. Group words by their per-time
                # histogram, then square each total, thus selecting the exact sector.
                t=defaultdict(int)
                for word in product(range(n**r),repeat=m):
                    key=tuple(multisets[a] for a in word)
                    z=1
                    for j in range(m): z*=L[word[(j+1)%m],word[j]]
                    t[key]+=z
                expected=sum(a*a for a in t.values())
                out=K
                for _ in range(1,m): out=out@K
                assert int(np.trace(out))==expected
                word_checks+=1
    for n in range(2,101):
        for a,b in product(range(n),repeat=2):
            A,B=a,b
            for i in range(3): A,B=(-B)%n,(A-B)%n
            assert (A,B)==(a,b)
        assert sum(((-b)%n,(a-b)%n)==(a,b) for a,b in product(range(n),repeat=2))==gcd(n,3)
        modular_checks += n*n
        if n<=40:
            x=np.arange(n)
            F=np.exp(2j*np.pi*x[:,None]*x[None,:]/n)/np.sqrt(n)
            diag=np.exp(np.pi*1j*x*(x-(n%2))/n)
            B=diag[:,None]*F
            assert np.max(np.abs(np.abs(F)-np.abs(B)))<1e-14
            f,b=[abs(np.trace(np.linalg.matrix_power(M,4)))**2 for M in (F,B)]
            assert abs(f-n*n)<2e-10 and b<gcd(n,3)+1e-11
            exact_b = 1 if n%3 else (0 if n%2 else 3)
            assert abs(b-exact_b)<2e-11
            if n%3:
                assert abs(b-1.)<2e-11
                m7_max_error=max(m7_max_error,abs(b-1.))
    print("M2 exact root-weight/Dirichlet checks:",dirichlet_checks)
    print("M4 exact invariant vectors:",invariant_checks,"exact selected rooted sums:",word_checks)
    print("M4 max noninvariant singular value (illustrative):",f"{worst_singular:.12g}")
    print("M7 exact modular label checks:",modular_checks)
    print("M7 flat-P comparator floating error in |Tr B^4|^2=1:",m7_max_error)
    print("NON-CLAIM: no numerical test of a literal BGS asymptotic or full pinned spectral law.")


if __name__=="__main__":
    run()
