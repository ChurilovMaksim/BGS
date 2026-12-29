#!/usr/bin/env python3
"""Independent exact scalar-path Fourier identity, signed label orientation and seam checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from collections import Counter

Z=(F(0),F(0));ONE=(F(1),F(0));I=(F(0),F(1))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def scale(a,s):return a[0]*s,a[1]*s
def sq(a):return mul(a,conj(a))
def sums(xs):
    z=Z
    for a in xs:z=add(z,a)
    return z

def mm(A,B):return [[sums(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def trace(A):return sums(A[i][i] for i in range(len(A)))
def powmat(A,m):
    n=len(A);out=[[ONE if i==j else Z for j in range(n)] for i in range(n)]
    for _ in range(m):out=mm(out,A)
    return out

def pm(A,B):
    O=[Z]*3
    for a,b in product(range(3),repeat=2):O[(a+b)%3]=add(O[(a+b)%3],mul(A[a],B[b]))
    return O

def pc(A):return [conj(A[-a%3]) for a in range(3)]

def paths():
    N=3;v=[1,2,3];ph=[ONE,I,scale(I,-1)];U=[[scale(ph[j],F(int(i==j))-F(2*v[i]*v[j],14)) for j in range(N)] for i in range(N)]
    adj=[[conj(a) for a in row] for row in zip(*U)]
    assert mm(adj,U)==[[ONE if i==j else Z for j in range(N)] for i in range(N)]
    checked=0;mc=0
    for m in (1,2,3,4):
        labels=list(product(range(N),repeat=m));weights={}
        for g in labels:
            h=ONE
            for a,b in zip(g,g[1:]+g[:1]):h=mul(h,U[a][b])
            weights[g]=h
        Cs={}
        for d in labels:
            C=sums(mul(f,conj(weights[tuple((a+b)%N for a,b in zip(g,d))])) for g,f in weights.items())
            # Exact trace in the restricted Q1 character blocks at -d: independent matrix product.
            blocks=[]
            for x,y in zip(d,d[1:]+d[:1]):
                blocks.append([[mul(U[i][j],conj(U[(i+x)%N][(j+y)%N])) for j in range(N)] for i in range(N)])
            p=blocks[0]
            for A in blocks[1:]:p=mm(p,A)
            assert trace(p)==C;Cs[d]=C;checked+=1
        assert sums(Cs.values())==sq(trace(powmat(U,m)))
        assert all(Cs[tuple(-x%N for x in d)]==conj(c) for d,c in Cs.items())
        energy=sums(sq(c) for c in Cs.values());expect=[Z]*3
        for v in labels:
            # Fourier sum in Q(i)[z]/(z^3-1), then reduce by 1+z+z²=0.
            P=[Z]*3
            for g,f in weights.items():
                i=sum(a*b for a,b in zip(g,v))%3;P[i]=add(P[i],f)
            intens=pm(P,pc(P));fourth=pm(intens,intens)
            expect=[add(a,b) for a,b in zip(expect,fourth)]
        expect=[scale(a,F(1,len(labels))) for a in expect]
        assert expect[1]==expect[2] and add(expect[0],scale(expect[2],-1))==energy;mc+=1
    return checked,mc


def ranks_seam():
    checked=0
    for N in (3,5,9):
        for k in (1,2):
            counts=Counter(sum(v[:k])-sum(v[k:]) for v in product(range(N),repeat=2*k));res=Counter()
            for a,b in counts.items():res[a%N]+=b
            assert len(res)==N and set(res.values())=={N**(2*k-1)};checked+=1
    T=((3,2),(4,3))
    mv=lambda a,b:tuple(sum(x*y for x,y in zip(row,b)) for row in a)
    for N in (41,101):
        # Small lifts: congruence recurrence in the inner aperture cannot wrap.
        for h in range(1,6):
            for x in product(range(-2,3),repeat=2):
                y=x
                for _ in range(h):y=mv(T,y)
                if tuple(-t for t in x)==y:assert x==(0,0)
            checked+=1
    return checked

if __name__=='__main__':
    print('PASS exact signed offset orientation and Q1 restricted trace identities, cyclotomic Parseval:',paths())
    print('PASS exact scalar projection rank and positive-eigenvalue antiperiodic lift fixtures:',ranks_seam())
