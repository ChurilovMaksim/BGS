"""Finite exact examples of the position block identities; not an asymptotic proof."""
from fractions import Fraction as Q
import itertools

def require(test, label):
    if not test:
        raise ArithmeticError(label)

def tr(X): return tuple(zip(*X))
def mm(X,Y): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in tr(Y)) for row in X)
def eye(n): return tuple(tuple(Q(x==y) for y in range(n)) for x in range(n))
def centered(n,a): return tuple(Q(x==a)-Q(1,n) for x in range(n))
def ip(x,y): return sum(a*b for a,b in zip(x,y))
def flat(X): return tuple(itertools.chain.from_iterable(X))
def mvdiag(U,d):
    return mm(tuple(tuple(a*d[j] for j,a in enumerate(row)) for row in U),tr(U))
def givens(a,b,c,s,n):
    X=[list(row) for row in eye(n)]
    X[a][a]=X[b][b]=c
    X[a][b]=-s
    X[b][a]=s
    return tuple(map(tuple,X))
checks=0
for n in (3,5,7,9):
    U=eye(n)
    for k in range(n-1):
        U=mm(U,givens(k,k+1,Q(3,5),Q(4,5),n))
    require(mm(tr(U),U)==eye(n),'orthogonality')
    P={0:eye(n)}
    for k in range(1,8):
        P[k]=mm(P[k-1],U);P[-k]=tr(P[k])
    for s,t in itertools.product(range(-3,4),repeat=2):
        ps={i:flat(mvdiag(P[s],centered(n,i))) for i in range(n)}
        pt={j:flat(mvdiag(P[t],centered(n,j))) for j in range(n)}
        for i,j in itertools.product(range(n),repeat=2):
            require(ip(ps[i],pt[j])==P[t-s][i][j]**2-Q(1,n),'centered block identity')
            checks+=1
# Exact Anosov bare Fourier graph between horizontal modes: no return a!=0.
A,B,C,D=1,0,0,1
for k in range(1,151):
    A,B,C,D=(3*A-2*B,-4*A+3*B,3*C-2*D,-4*C+3*D)
    require(A*D-B*C==1 and B!=0,'nonzero transverse coefficient')
    checks+=1
print('exact full-position frame checks:',checks)
