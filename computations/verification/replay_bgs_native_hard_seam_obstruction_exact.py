"""Finite exact cutoff identity and native-shaped paired seam algebra."""
from itertools import product
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ArithmeticError("cutoff or seam control")
for n0 in (6,12):
    C=range(n0)
    s=n0//2
    for L,R in product(product((3,4),repeat=s),repeat=2):
        X=[(0,R[i],1) for i in range(s)]+[(0,1,2)]*(n0-s)
        Y=[(L[i],1,1) for i in range(s)]+[(0,1,2)]*(n0//3)+[(1,2,0)]*(n0//6)
        S=sum(X[i][j]==Y[i][j] for i,j in product(C,range(3)))
        Q=sum(X[i][(j+1)%3]==Y[i][j] for i,j in product(C,range(3)))
        need(S==3*n0//2)
        need((S>=3*n0//2 and Q>=3*n0//2)==(L==R))
d=4
U=[[F((-1)**((i&j).bit_count()),2) for j in range(d)] for i in range(d)]
ab=[(a,b) for a,b in product(range(d),repeat=2) if a!=b]
T=[[U[i][a]*U[i][b] for a,b in ab] for i in range(d)]
for i in range(d):
    for j in range(d):
        need(sum(a*b for a,b in zip(T[i],T[j]))==int(i==j)-F(1,d))
need(all(sum(T[i][j] for i in range(d))==0 for j in range(len(ab))))
print('exact cutoff identity at 3×6 and 3×12; paired seam identity on 4 orthogonal rows')
