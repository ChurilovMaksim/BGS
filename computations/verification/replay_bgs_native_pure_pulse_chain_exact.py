"""Finite exact two-seam Green and touched-interval controls."""
from fractions import Fraction as F
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("pure pulse chain replay")


def inverse(A):
    n=len(A)
    R=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next(i for i in range(j,n) if R[i][j])
        R[j],R[k]=R[k],R[j]
        d=R[j][j]
        R[j]=[x/d for x in R[j]]
        for i in range(n):
            if i!=j:
                d=R[i][j]
                R[i]=[x-d*y for x,y in zip(R[i],R[j])]
    return [row[n:] for row in R]


def arcs(n,c,d):
    a=tuple(range(c+1,d))
    b=tuple(range(d+1,n))+tuple(range(0,c))
    return a,b


def main():
    checks=0
    for n in range(6,13):
        for seed in range(3):
            off=[F(-20-(i*i+seed)%7,100) for i in range(n)]
            diagonal=[F(135+(3*i+seed)%17,100) for i in range(n)]
            B=[[F(0) for _ in range(n)] for _ in range(n)]
            for j in range(n):
                B[j][j]=diagonal[j]
                B[j][(j+1)%n]=B[(j+1)%n][j]=off[j]
            G=inverse(B)
            for c,d in ((0,n//2),(1,n-2),(0,n-2)):
                I,J=arcs(n,c,d)
                X,Y=(inverse([[B[i][j] for j in A] for i in A]) for A in (I,J))
                ccut=(c,d)
                left=[[sum(-X[a][j]*B[I[j]][t] for j in range(len(I))) for t in ccut]
                      for a in range(len(I))]
                right=[[sum(-Y[a][j]*B[J[j]][t] for j in range(len(J))) for t in ccut]
                       for a in range(len(J))]
                for s,t in product(range(len(I)),range(len(J))):
                    z=sum(left[s][a]*G[c0][d0]*right[t][b]
                          for a,c0 in enumerate(ccut) for b,d0 in enumerate(ccut))
                    need(z==G[I[s]][J[t]] and z>0)
                    checks+=1
    cells=0
    for n in range(1,8):
        for x in product(range(3),repeat=n):
            def value(i,j):
                if i>j:
                    return 1
                y=x[i:j+1]
                return (1+sum(y))**3+2*sum(v*w for v,w in zip(y,y[1:]))
            s=1+sum(value(i,i)-1 for i in range(n))
            for i in range(n):
                for j in range(i+1,n):
                    s+=value(i,j)-value(i+1,j)-value(i,j-1)+value(i+1,j-1)
                    touched=sum(i<=k<=j or i<=k+1<=j for k in range(n-1))
                    need(touched<=j-i+2)
            need(s==value(0,n-1))
            cells+=1
    print(f"Two-seam exact Jacobi Schur Green factors: {checks} rational entries")
    print(f"Nonadditive interval telescopes and lost-edge counts: {cells} exact boxes")


if __name__=="__main__":
    main()
