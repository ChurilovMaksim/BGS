if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json,random
import numpy as np

def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def tr(A):return sum(A[i][i] for i in range(len(A)))
def product(xs,n=2):
    out=eye(n)
    for X in xs:out=mm(X,out)
    return out
def mulsc(xs):
    a=F(1)
    for x in xs:a*=x
    return a
rng=random.Random(310)
# Growing-star chronological sewing: one first orbit and k disjoint windows of ONE second orbit.
sews=0
for k in range(2,9):
    for _ in range(20):
        r=rng.randint(1,4);gaps=[rng.randint(0,3) for j in range(k)]
        words=[[tuple(tuple(F(rng.randint(-2,2),5) for j in range(2)) for i in range(2))
                for t in range(r)] for j in range(k)]
        tails=[[tuple(tuple(F(rng.randint(-2,2),5) for j in range(2)) for i in range(2))
                for t in range(g)] for g in gaps]
        strips=[product(w+g) for w,g in zip(words,tails)]
        expected=tr(product([M for w,g in zip(words,tails) for M in w+g]))
        sewn=sum(mulsc(strips[j][idx[(j+1)%k]][idx[j]] for j in range(k))
                 for idx in itertools.product(range(2),repeat=k))
        assert sewn==expected
        sews+=1
# Exact commuting diagonal characters and square-partition row/column product on finite model.
# Families use rational 3/5,4/5 or 5/13,12/13 components at individual points.
partition_cases=0
for k in range(1,11):
    for a,b in [(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(0),F(1))]:
        assert sum(mulsc((a if j==0 else b)**2 for j in word)
                   for word in itertools.product(range(2),repeat=k))==1
        partition_cases+=1
# Frame product and reshuffle inequality: one x-side many y-side matrices.
g=np.random.default_rng(20261230); frames=0
for k in range(2,6):
    for _ in range(20):
        X=g.normal(size=(8,2,2))+1j*g.normal(size=(8,2,2))
        Y=g.normal(size=(8,2**k,2**k))+1j*g.normal(size=(8,2**k,2**k))
        VX=X.reshape(8,4).T;VY=Y.reshape(8,4**k).T
        M=VX@VY.conj().T
        T=sum(np.kron(x,y.conj()) for x,y in zip(X,Y))
        assert np.isclose(np.linalg.norm(T),np.linalg.norm(M))
        assert np.linalg.norm(T,2)<=np.linalg.norm(VX)*np.linalg.norm(VY,2)+1e-8
        frames+=1
# Exponent budget: t=10 and all k>=A+2+10κ gives margin against n^k.
budget=0
for A in range(1,11):
    for kap in range(1,21):
        for k in range(A+2+10*kap,A+2+10*kap+100):
            assert 1+10*kap-3*k<=-A-1-2*k
            budget+=1
print(json.dumps({'status':'PASS','cyclic_sewings':sews,'square_partition_products':partition_cases,'cross_frame_bounds':frames,'growing_budget_cases':budget},sort_keys=True))
