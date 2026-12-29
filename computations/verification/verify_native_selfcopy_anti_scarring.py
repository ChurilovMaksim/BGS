#!/usr/bin/env python3
"""Exact finite self-copy identity, atom/limiting law guards and test of incoming convention."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sympy as s
from fractions import Fraction as Q
import itertools,json
nidentity=ntrans=ndiff=npur=0
for N in range(2,9):
    I=s.eye(N)
    ket=s.Matrix([int(a==b) for a,b in itertools.product(range(N),repeat=2)])
    assert (ket.H*ket)[0]==N
    unitaries=[I,s.Matrix(N,N,lambda i,j:int(i==(j+1)%N)),s.diag(*[s.I**i for i in range(N)])]
    states=[]
    for d in (1,2,3):
        B=s.Matrix(N,d,lambda i,j:(i+2*j+1)%4-2+s.I*((3*i+j+1)%5-2))
        D=B*B.H;states.append(D/s.trace(D))
    states+=[I/N,s.diag(1,*[0]*(N-1))]
    for R in states:
        sig=s.kronecker_product(R,R.conjugate())
        p0=s.simplify((ket.H*sig*ket)[0]/N)
        pur=s.simplify(s.trace(R*R))
        assert p0==pur/N and 0<p0<=s.Rational(1,N)
        nidentity+=1
        if R!=I/N and R!=s.diag(1,*[0]*(N-1)):
            # Naive same-two-shores copy misses the physical conjugation, generally.
            wrong=s.simplify((ket.H*s.kronecker_product(R,R)*ket)[0]/N)
            assert wrong!=p0
            npur+=1
        for W in unitaries:
            wk=s.kronecker_product(W,I)*ket
            v=s.simplify((wk.H*sig*wk)[0]/N)
            exp=s.simplify(s.trace(R*W.H*R*W)/N)
            assert v==exp and 0<=v<=s.Rational(1,N)
            ntrans+=1
    # True maximally entangled vector in the same pair does not obey 1/N.
    sigma=ket*ket.H/N
    assert (ket.H*sigma*ket)[0]/N==1 and N>1
for d in range(1,8):
    for w in itertools.product(range(1,5),repeat=d):
        S=sum(w);law=[Q(a,S) for a in w]
        diag=sum(x*y for i,x in enumerate(law) for j,y in enumerate(law) if i==j)
        assert diag==sum(p*p for p in law) and diag>=max(law)**2
        ndiff+=1
print(json.dumps({"status":"PASS","exact_complex_density_purity_weights":nidentity,"displaced_selfcopy_diagonals":ntrans,"wrong_conjugation_negative_cases":npur,"independent_product_diagonal_identities":ndiff,"entangled_identity_negative_cases":7,"scope":"finite controls only"}))
