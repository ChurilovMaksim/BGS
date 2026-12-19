"""Finite exact hyperbolic cyclic defect code / unique lift replay."""
from itertools import product
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ArithmeticError("all-date lift code control")

def solve(K,b):
    X=[[F(v) for v in row]+[F(z)] for row,z in zip(K,b)]
    for i in range(len(X)):
        j=next(j for j in range(i,len(X)) if X[j][i])
        X[i],X[j]=X[j],X[i]
        p=X[i][i]
        X[i]=[x/p for x in X[i]]
        for j in range(len(X)):
            if j!=i:
                p=X[j][i]
                X[j]=[x-p*y for x,y in zip(X[j],X[i])]
    return [x[-1] for x in X]

L=((3,-4),(-2,3))
cnt=0
for m in (3,5,8):
    A=[[0]*(2*m) for _ in range(2*m)]
    for t,i in product(range(m),range(2)):
        A[2*t+i][2*((t+1)%m)+i]+=1
        for j in range(2):
            A[2*t+i][2*t+j]-=L[i][j]
    for t,i in product(range(m),range(2)):
        b=[int(j==2*t+i) for j in range(2*m)]
        x=solve(A,b)
        need([sum(a*y for a,y in zip(row,x)) for row in A]==b)
        cnt+=1
    need(solve(A,[0]*(2*m))==[0]*(2*m))
print(f'exact periodic defect-code inverse impulse controls: {cnt}')
