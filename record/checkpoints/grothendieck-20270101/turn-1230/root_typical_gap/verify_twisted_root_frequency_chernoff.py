#!/usr/bin/env python3
"""Finite exact dual congruence controls, not analytic theorem formalization."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools, json, random
import sympy as s
rng=random.Random(310127)
A=s.Matrix([[3,2],[4,3]])
E=s.eye(2)
zero=s.zeros(2)
B=s.diag(A,A)
C=s.BlockMatrix([[zero,-E],[E,zero]]).as_explicit()
controls=0
def check(A,D,h,dates,labels):
    global controls
    T=A**h-D
    H=T.adjugate(); det=abs(int(T.det()))
    powers=[A**t for t in dates]
    for ks in labels:
        v=sum((P*s.Matrix(k) for P,k in zip(powers,ks)),s.zeros(A.rows,1))
        annihilates=all(int(a)%det==0 for a in H*v)
        assert annihilates==all(all(a==0 for a in k) for k in ks)
        controls+=1
for D in (E,-E):
    for M,L,r in [(1,10,3),(2,14,2)]:
        K=list(itertools.product(range(-M,M+1),repeat=2))
        h=L*r; dates=[L//2+j*L for j in range(r)]
        check(A,D,h,dates,itertools.product(K,repeat=r))
for D in (s.eye(4),C,-s.eye(4)):
    for M,L,r in [(2,14,4),(9,20,7)]:
        h=L*r; dates=[L//2+j*L for j in range(r)]
        ks=[[tuple(rng.randint(-M,M) for _ in range(4)) for i in range(r)] for j in range(100)]
        ks.append([(0,0,0,0)]*r)
        check(B,D,h,dates,ks)
# Deliberate endpoint wrap violation: k0=-D z, k_(h-1)=A z.
h=18; Z=s.Matrix([1,0])
for D in (E,-E):
    v=-D*Z + A**(h-1)*A*Z
    assert v==(A**h-D)*Z
# Deliberate adjacent gap violation: A^t(-A z)+A^(t+1)z=0.
assert A**5*(-A*Z)+A**6*Z==s.zeros(2,1)
import math
a=1-math.exp(-1); c0=15*a/16-.5
assert c0>0
for p in (.001,.01,.1,.4,1):
    for r in (1,3,7,100):
        assert p*r/2+r*math.log(1-a*15*p/16)<=-c0*p*r+1e-12
print(json.dumps(dict(status='PASS',exact_frequency_cases=controls,endpoint_negative=2,neighbor_negative=1,chernoff_cases=20,c0=c0),sort_keys=True))
