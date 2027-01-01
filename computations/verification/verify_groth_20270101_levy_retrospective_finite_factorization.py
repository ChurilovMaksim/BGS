"""Finite exact convolution and atom controls. No infinite/ergodic assertion tested."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools, json, math, sys
from fractions import Fraction as F
P=list(itertools.permutations(range(3)))
id0=P.index((0,1,2))
def mul(i,j): return P.index(tuple(P[i][P[j][k]] for k in range(3)))
def conv(a,b):
    c=[F(0)]*6
    for i,j in itertools.product(range(6),repeat=2): c[mul(i,j)]+=a[i]*b[j]
    return c
I=[F(int(i==id0)) for i in range(6)]
classes=[[i for i in range(6) if i==id0],[i for i,x in enumerate(P) if sum(x[k]==k for k in range(3))==1],[i for i,x in enumerate(P) if all(x[k]!=k for k in range(3))]]
C=[[F(int(i in a),len(a)) for i in range(6)] for a in classes]
def mix(a,b,p): return [p*x+(1-p)*y for x,y in zip(a,b)]
def pw(a,k):
    x=I
    for j in range(k): x=conv(x,a)
    return x
n=0;bad=0;ext=0
for j,k in itertools.product(range(3),repeat=2):
    assert conv(C[j],C[k])==conv(C[k],C[j])
for j,k,r,s in itertools.product((1,2),(1,2),(F(1,7),F(2,7),F(6,7)),(F(1,9),F(5,9),F(8,9))):
    A=mix(I,C[j],1-r);B=mix(I,C[k],1-s)
    for m in (1,2,5,9):
        whole=pw(conv(A,B),m);tail=pw(B,m);inner=pw(A,m)
        assert whole==conv(inner,tail)==conv(tail,inner)
        atom=(1-r)**m
        conditional=[(x-atom*y)/(1-atom) for x,y in zip(inner,I)]
        assert all(x>=0 for x in conditional) and sum(conditional)==1
        assert whole==mix(tail,conv(conditional,tail),atom)
        n+=1
# Exact scalar extreme-law controls: positive atom and zero-coordinate support.
for r in (F(1,100),F(1,2),F(99,100)):
    for i,j in itertools.product(range(6),repeat=2):
        a,b=[[F(int(k==q)) for k in range(6)] for q in (i,j)]
        out=mix(a,b,r)
        isvertex=max(out)==1
        assert isvertex==(i==j);ext+=1
# Simple noncommuting adverse control (noncentral measures) demonstrates scope.
for j,k in itertools.product(range(6),repeat=2):
    a,b=[[F(int(i==q)) for i in range(6)] for q in (j,k)]
    bad+=conv(a,b)!=conv(b,a)
assert bad>0
print(json.dumps({"central_class_pairs":9,"finite_split_and_atom_cases":n,"extreme_simplex_cases":ext,"noncentral_order_adverse_cases":bad,"scope":"finite exact S3 central Bernoulli compound increments and no-jump atom, not analytic limits"},sort_keys=True))
