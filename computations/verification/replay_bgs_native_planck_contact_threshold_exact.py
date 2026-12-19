"""Finite exact cyclic-to-open count and propagation-shell checks."""
from fractions import Fraction as F
from itertools import product

def need(ok):
    if not ok:
        raise ArithmeticError("Planck threshold control")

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

m=8
A=[[6*int(i==j)-int((i-j)%m in (1,m-1)) for j in range(m)] for i in range(m)]
B=inv(A)
cnt=0
for js in ((2,3,4),(1,2,5),(0,1,6,7)):
    n=len(js)
    rows=set(js)
    boundary={j for j in range(m) if j not in rows and {(j-1)%m,(j+1)%m}&rows}
    C=inv([[A[i][j] for j in js] for i in js])
    mapping={}
    for x in product(range(-4,5),repeat=n):
        z=[sum(C[i][j]*x[j] for j in range(n)) for i in range(n)]
        u=[(t+F(1,2)).numerator//(t+F(1,2)).denominator for t in z]
        rep=tuple(x[i]-sum(A[js[i]][js[j]]*u[j] for j in range(n)) for i in range(n))
        ext=[sum(A[i][js[j]]*(-u[j]) for j in range(n)) for i in range(m) if i not in rows]
        perimeter=tuple(ext)
        need(all(p==0 or i in boundary for i,p in zip([i for i in range(m) if i not in rows],ext)))
        v=[rep[js.index(i)] if i in rows else ext[[j for j in range(m) if j not in rows].index(i)] for i in range(m)]
        key=tuple(sum(B[i][j]*v[j] for j in range(m))%1 for i in range(m))
        orig=tuple(sum(B[i][js[j]]*x[j] for j in range(n))%1 for i in range(m))
        need(key==orig)
        if (rep,perimeter) in mapping:
            need(mapping[rep,perimeter]==orig)
        mapping[rep,perimeter]=orig
        cnt+=1
print(f'exact open residues plus bounded cyclic boundary controls: {cnt}')
