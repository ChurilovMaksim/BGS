"""Exact cyclic Schur and Green rank control."""
from fractions import Fraction as F

def require(test):
    if not test:
        raise ArithmeticError("rank replay failure")

def inv(M):
    n=len(M)
    X=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        X[i]=[x/X[i][i] for x in X[i]]
        for j in range(n):
            if j!=i:
                f=X[j][i]
                X[j]=[x-f*y for x,y in zip(X[j],X[i])]
    return [row[n:] for row in X]

def rank(X):
    X=[row[:] for row in X]
    r=0
    for j in range(len(X[0])):
        k=next((k for k in range(r,len(X)) if X[k][j]),None)
        if k is None:
            continue
        X[k],X[r]=X[r],X[k]
        for i in range(r+1,len(X)):
            if X[i][j]:
                t=X[i][j]/X[r][j]
                X[i]=[x-t*y for x,y in zip(X[i],X[r])]
        r+=1
    return r
cases=[(12,{2,3,4},2),(15,{2,3,8,9},4),(22,{0,1,7,8,14,15},6),(16,{14,15,0,1,7,8},4)]
for m,J,expected in cases:
    H=[[F(3,2) if i==j else -F(1,4) if (i-j)%m in (1,m-1) else F(0)
        for j in range(m)] for i in range(m)]
    B=[[H[i][j]+(F(i+1,500) if i==j else F(1,1000) if H[i][j] else 0)
          if i in J and j in J else H[i][j] for j in range(m)] for i in range(m)]
    G,K=inv(H),inv(B)
    I=[i for i in range(m) if i not in J]
    require(rank([[G[i][j] for j in sorted(J)] for i in I])==expected)
    require(rank([[K[i][j]-G[i][j] for j in I] for i in I])==expected)
print('exact exterior cross and Green difference ranks: 2,4,6,4 (including wrap)')
