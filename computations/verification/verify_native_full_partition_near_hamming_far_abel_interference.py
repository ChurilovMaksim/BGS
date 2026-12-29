#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
import itertools
import random
import math
import numpy as np
rng=random.Random(2438)

def rational_checks():
    cases=0
    for _ in range(250):
        n=rng.randrange(2,35); b=[Fraction(rng.randrange(200),rng.randrange(1,40)) for i in range(n)]
        R={(rng.randrange(n),rng.randrange(n)) for i in range(rng.randrange(1,n*n+1))}
        deg=max(max(sum(i==a for i,j in R),sum(j==a for i,j in R)) for a in range(n))
        assert sum(b[i]*b[j] for i,j in R)<=deg*sum(v*v for v in b)
        cases+=1
    # Finite cyclic partition-of-unity convolution, with exact rational overlap.
    for n in (15,20,30):
        for cells in (3,5):
            if n%cells:continue
            base=[[Fraction(int(j//(n//cells)==a)) for j in range(n)] for a in range(cells)]
            bumps=[Fraction(1,4),Fraction(1,2),Fraction(1,4)]
            chi=[[sum(bumps[t]*base[a][(j+t-1)%n] for t in range(3)) for j in range(n)] for a in range(cells)]
            assert all(sum(chi[a][j] for a in range(cells))==1 for j in range(n))
            assert any(sum(chi[a][j]**2 for a in range(cells))<1 for j in range(n))
            cases+=1
    return cases

def norm(a):
    return float(np.linalg.norm(a,2))

def matrices_cases():
    tested=0; masks=0; pattern_counts=0
    for n in (2,3,4):
        for A in (2,3,4):
            for r in (2,3,4):
                if A==4 and r==4:continue
                rg=np.random.default_rng(n*100+A*10+r)
                U=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
                H=[]
                for _ in range(A):
                    X=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)); H.append(X@X.conj().T)
                S=sum(H); ev,W=np.linalg.eigh(S); inv=W@np.diag(ev**-.5)@W.conj().T
                As=[inv@X@inv for X in H]
                assert norm(sum(As)-np.eye(n))<1e-10
                Us=[a@U for a in As]
                words=list(itertools.product(range(A),repeat=r))
                B=[]
                for w in words:
                    M=np.eye(n,dtype=complex)
                    for a in w: M=Us[a]@M
                    B.append(M)
                assert norm(sum(B)-np.linalg.matrix_power(U,r))<1e-9
                Nuc=np.array([np.linalg.svd(a,compute_uv=False).sum() for a in B])
                same=sum(np.kron(a,a.conj()) for a in As)
                diff=np.eye(n*n)-same
                assert np.linalg.eigvalsh(same)[0]>-1e-10 and np.linalg.eigvalsh(diff)[0]>-1e-10
                masks+=2
                Q=np.kron(U,U.conj()); Ks=[same@Q,diff@Q]
                ts=[]
                for m in range(r,r+7):
                    tm=np.array([np.trace(b@np.linalg.matrix_power(U,m-r)) for b in B])
                    assert abs(tm.sum()-np.trace(np.linalg.matrix_power(U,m)))<1e-9
                    ts.append(tm)
                gram=sum(np.outer(t.conj(),t) for t in ts)
                assert np.linalg.eigvalsh(gram)[0]>-1e-8
                for d in range(r+1):
                    D=sum(math.comb(r,j)*(A-1)**j for j in range(d+1))
                    relation=[(i,j) for i,w in enumerate(words) for j,v in enumerate(words) if sum(a!=b for a,b in zip(w,v))<=d]
                    assert len(relation)==D*len(words)
                    assert sum(Nuc[i]*Nuc[j] for i,j in relation)<=D*(Nuc@Nuc)+1e-7
                    # Exact pattern polynomial operator equals direct pair sum.
                    M0=np.zeros_like(Q)
                    for pattern in itertools.product((0,1),repeat=r):
                        if sum(pattern)>d:continue
                        Y=np.eye(n*n,dtype=complex)
                        for s in pattern:Y=Ks[s]@Y
                        M0+=Y;pattern_counts+=1
                    M1=sum(np.kron(B[i],B[j].conj()) for i,j in relation)
                    assert norm(M0-M1)<1e-8
                    for t in ts:
                        near=sum(t[i]*t[j].conjugate() for i,j in relation)
                        far=abs(t.sum())**2-near
                        assert abs(near.imag)<1e-8 and abs(far.imag)<1e-8
                        assert abs(near)<=D*(Nuc@Nuc)+1e-8
                tested+=1
    return tested,masks,pattern_counts

if __name__=='__main__':
    rational=rational_checks()
    tested,masks,patterns=matrices_cases()
    print(f'PASS {rational} exact rational degree/partition controls, {tested} noncommuting complete word families, {masks} Hilbert masks, {patterns} mismatch patterns, Gram and full complement checks')
