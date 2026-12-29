#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools
from fractions import Fraction
import random
import numpy as np
rng=random.Random(2466)

def refined_label_checks():
    cases=0
    witnessed=False
    for A in (2,3,4,5):
        for _ in range(70):
            vals=[]
            for l in range(3):
                ns=[rng.randrange(1,11) for _ in range(A)]
                vals.append([Fraction(n,sum(ns)) for n in ns])
            x,y,z=vals
            R={(a,b) for a,b in itertools.product(range(A),repeat=2) if a==b or (a+b)%3==0}
            ab=sum(x[a]*y[b] for a,b in R)
            ac=sum(x[a]*z[c] for a,c in R)
            refined=sum(x[a]*x[a1]*y[b]*z[c] for a,a1,b,c in itertools.product(range(A),repeat=4)
                        if (a,b) in R and (a1,c) in R)
            shared=sum(x[a]*y[b]*z[c] for a,b,c in itertools.product(range(A),repeat=3)
                       if (a,b) in R and (a,c) in R)
            assert ab*ac==refined
            witnessed|=shared!=refined
            cases+=1
    assert witnessed
    return cases

def weighted_count_checks():
    # Finite exact rational orbit-block analog: maxima assigned to a first
    # representative; local sup budget bounds the sum without label counting.
    cases=0
    A=3
    for _ in range(30):
        q=3; P=8
        paths=[]
        for i in range(P):
            path=[]
            for j in range(q):
                ns=[rng.randrange(1,12) for _ in range(A)]
                path.append([Fraction(n,sum(ns)) for n in ns])
            paths.append(path)
        words=list(itertools.product(range(A),repeat=q))
        weights={}; refs={}
        for w in words:
            vals=[np.prod([p[j][w[j]] for j in range(q)]) for p in paths]
            weights[w]=max(vals); refs[w]=vals.index(max(vals))
        # Artificial geometric compatibility between maximizing representatives.
        # This checks the exact weighted assignment/combinatorial inequality.
        neighbors={i:{j for j in range(P) if abs(i-j)<=1} for i in range(P)}
        total=Fraction(0)
        for u,v,w in itertools.product(words,repeat=3):
            i=refs[u]
            if refs[v] in neighbors[i] and refs[w] in neighbors[i]:
                total+=weights[u]*weights[v]*weights[w]
        budget=Fraction(0)
        for i in range(P):
            per=Fraction(1)
            for k in range(q):
                sup=[max(paths[j][k][a] for j in neighbors[i]) for a in range(A)]
                per*=sum(sup)**3
            budget+=per
        assert total<=budget
        cases+=1
    return cases

def swapmat(n):
    S=np.zeros((n*n,n*n),complex)
    for i in range(n):
        for j in range(n): S[j*n+i,i*n+j]=1
    return S

def exact_sew_and_constraints():
    cases=0; arrangements=0
    for n in (2,3,4):
        for trial in range(5):
            rg=np.random.default_rng(n*100+trial)
            U=np.linalg.qr(rg.normal(size=(n,n))+1j*rg.normal(size=(n,n)))[0]
            A=3; hs=[]
            for a in range(A):
                t=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n))
                hs.append(t@t.conj().T)
            ev,Q=np.linalg.eigh(sum(hs)); inv=Q@np.diag(ev**-.5)@Q.conj().T
            As=[inv@t@inv for t in hs]
            Bs=[x@U for x in As]
            r=2;m=5;nn=6
            words=list(itertools.product(range(A),repeat=r))
            prod={w:Bs[w[1]]@Bs[w[0]] for w in words}
            rel=lambda a,b:abs(a-b)<=1
            X=sum(np.kron(np.kron(prod[u],prod[v].conj()),prod[w].conj())
                  for u,v,w in itertools.product(words,repeat=3)
                  if all(rel(a,b) and rel(a,c) for a,b,c in zip(u,v,w)))
            for d in (2,3,4):
                ret=np.kron(np.kron(np.linalg.matrix_power(U,m-r),np.linalg.matrix_power(U,d-r).conj()),np.linalg.matrix_power(U,nn-d-r).conj())
                lhs=np.trace(X@ret@np.kron(np.eye(n),swapmat(n)))
                rhs=sum(np.trace(prod[u]@np.linalg.matrix_power(U,m-r))
                        *np.conj(np.trace(prod[v]@np.linalg.matrix_power(U,d-r)@prod[w]@np.linalg.matrix_power(U,nn-d-r)))
                        for u,v,w in itertools.product(words,repeat=3)
                        if all(rel(a,b) and rel(a,c) for a,b,c in zip(u,v,w)))
                assert abs(lhs-rhs)<1e-10
                cases+=1
            # Additional relative starts; direct sum over full y word vs
            # summing the unconstrained/extra label sets datewise.
            for starts in ((0,3),(0,1,3),(0,2,3,5)):
                full=0j; fact=0j
                for u in words:
                    ok=[set(range(A)) for _ in range(nn)]
                    for d in starts:
                        for j,a in enumerate(u):
                            k=(d+j)%nn
                            ok[k]&={b for b in range(A) if rel(a,b)}
                    Y=np.eye(n,dtype=complex)
                    for S in ok:
                        Y=sum((Bs[b] for b in S),np.zeros((n,n),complex))@Y
                    fact+=np.trace(prod[u]@np.linalg.matrix_power(U,m-r))*np.conj(np.trace(Y))
                    for v in itertools.product(*[sorted(S) for S in ok]):
                        V=np.eye(n,dtype=complex)
                        for b in v:V=Bs[b]@V
                        full+=np.trace(prod[u]@np.linalg.matrix_power(U,m-r))*np.conj(np.trace(V))
                assert abs(full-fact)<1e-9
                arrangements+=1
    return cases,arrangements

if __name__=='__main__':
    a=refined_label_checks(); b=weighted_count_checks(); c,d=exact_sew_and_constraints()
    print(f'PASS {a} exact shared/refined rational selector identities, {b} weighted representative assignments, {c} exact tensor swap sewings, {d} higher constraint factorizations')
