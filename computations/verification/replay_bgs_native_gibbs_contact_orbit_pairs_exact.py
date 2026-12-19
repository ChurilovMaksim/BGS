"""Finite exact arithmetic check of Gibbs square aggregation and pair score."""
from fractions import Fraction as F
from itertools import product

def need(ok):
    if not ok:
        raise ArithmeticError("Gibbs pair identity")
n=11
b=[1+(i*i+3*i)%9 for i in range(n)]
Z=sum(x*x for x in b)
p=[F(x*x,Z) for x in b]

def heat(i):
    A=[[F(0) for _ in range(n)] for _ in range(n)]
    for j in (2,4,5):
        c=(0,i,j,i+j)
        for k in range(n):
            square=[(k+a)%n for a in c]
            w=(F(1,2) if (k+j)%5==0 else F(0))+F(1,3)
            norm=sum(p[y] for y in square)
            for x,y in product(square,repeat=2):
                A[x][y]+=w*p[y]/(16*norm)
    for k in range(n):
        S=sum(A[k])
        need(S<=F(1,2))
        A[k][k]+=1-S
    need(all(sum(row)==1 for row in A))
    need(all(p[x]*A[x][y]==p[y]*A[y][x] for x,y in product(range(n),repeat=2)))
    return A
A=heat(1);B=heat(3)
T=[[sum(A[x][k]*B[k][y] for k in range(n)) for y in range(n)] for x in range(n)]
K=[[sum(p[k]*T[k][x]*T[k][y] for k in range(n))/p[x] for y in range(n)] for x in range(n)]
f=[(-1)**i for i in range(n)]
need(all(sum(row)==1 for row in K))
need(sum(p[x]*K[x][y] for x,y in product(range(n),repeat=2))==1)
L=F(0)
for x,y in product(range(n),repeat=2):
    need(K[x][y]*F(b[x],b[y])==K[y][x]*F(b[y],b[x]))
    need(0<=K[x][y]*F(b[x],b[y])<=1)
    L+=p[x]*K[x][y]*f[x]*f[y]
R=sum(p[k]*sum(T[k][x]*f[x] for x in range(n))**2 for k in range(n))
need(L==R>=0)
print('exact Gibbs heat-bath detailed balance, symmetric mark and pair-score identity')
