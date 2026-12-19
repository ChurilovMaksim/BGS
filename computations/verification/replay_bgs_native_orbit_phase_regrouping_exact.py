"""Finite exact marked square stationarity and path-interaction telescope."""
from fractions import Fraction as F
from itertools import product

def need(ok):
    if not ok:
        raise ArithmeticError("square or interaction replay")
n=17
C=16
def kernel(i):
    A=[[F(0) for _ in range(n)] for _ in range(n)]
    for j in (2,4,6):
        shift=(0,i,j,i+j)
        for k in range(n):
            g=F(1,2) if (k+j)%5==0 else F(0)
            for c,b in product(shift,repeat=2):
                A[(k+c)%n][(k+b)%n]+=(g+F(1,3))/(4*C)
    for k in range(n):
        total=sum(A[k])
        need(total<=F(1,2))
        A[k][k]+=1-total
    need(all(sum(row)==1 for row in A))
    need(all(A[i][j]==A[j][i] for i,j in product(range(n),repeat=2)))
    return A
A=kernel(1)
B=kernel(3)
AB=[[sum(A[i][a]*B[a][j] for a in range(n)) for j in range(n)] for i in range(n)]
need(all(sum(row)==1 for row in AB) and all(sum(AB[i][j] for i in range(n))==1 for j in range(n)))
def F0(x): return 3*x**4-11*x**2+7*x+1
for k in range(-4,5):
    for ds in product((-1,0,1),repeat=5):
        tot=sum(F0(k+d)-F0(k) for d in ds)
        for a in range(5):
            for s in range(1,a+1):
                u=k+sum(ds[a-s+1:a]);x=ds[a];y=ds[a-s]
                tot += F0(u+x+y)-F0(u+x)-F0(u+y)+F0(u)
        need(tot==F0(k+sum(ds))-F0(k))
print('exact signed regrouping controls: fixed positive label reversibility and 2187 prefix telescopes')
