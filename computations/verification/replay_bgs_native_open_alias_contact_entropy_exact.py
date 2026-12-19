"""Finite exact open-cyclic quotient injection and determinant controls."""
from itertools import product
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ArithmeticError("open alias quotient replay")

def inv(M):
    n=len(M)
    X=[[F(v) for v in m]+[F(i==j) for j in range(n)] for i,m in enumerate(M)]
    for i in range(n):
        X[i]=[x/X[i][i] for x in X[i]]
        for j in range(n):
            if j != i:
                a=X[j][i]
                X[j]=[x-a*y for x,y in zip(X[j],X[i])]
    return [row[n:] for row in X]

checks=0
for b in (1,2,3):
    m=b+4
    a=[[6*int(i==j)-int(abs(i-j)==1) for j in range(b)] for i in range(b)]
    A=[[6*int(i==j)-int((i-j)%m in (1,m-1)) for j in range(m)] for i in range(m)]
    J=inv(a);K=inv(A)
    seen=set()
    for u in product(range(-4,5),repeat=b):
        x=[sum(J[i][j]*u[j] for j in range(b)) for i in range(b)]
        if not all(-F(1,2)<=q<F(1,2) for q in x):
            continue
        k=[sum(K[i][j]*u[j] for j in range(b))%1 for i in range(m)]
        key=tuple(k)
        need(key not in seen)
        seen.add(key)
    expected=(6,35,204)[b-1]
    need(len(seen)==expected)
    checks+=len(seen)
print(f'exact open alias injection classes: 6,35,204, total {checks}')
