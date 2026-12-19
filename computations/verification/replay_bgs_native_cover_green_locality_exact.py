"""Finite exact Green and resolvent checks in cyclic tridiagonal models."""
from fractions import Fraction as Q
def check(ok):
    if not ok:
        raise ArithmeticError("Green estimate check")
def inv(M):
    n=len(M)
    A=[list(map(Q,row))+[Q(i==j) for j in range(n)] for i,row in enumerate(M)]
    for i in range(n):
        p=A[i][i]
        A[i]=[x/p for x in A[i]]
        for j in range(n):
            if j!=i:
                p=A[j][i]
                A[j]=[x-p*y for x,y in zip(A[j],A[i])]
    return [row[n:] for row in A]
count=0
for n in range(4,17):
    for j in range(n):
        K=[[Q(-3,2) if a==b else Q(1,4) if (a-b)%n in (1,n-1) else Q(0)
            for b in range(n)] for a in range(n)]
        E=Q(1,50)
        J=[a.copy() for a in K];J[j][j]+=E
        A,B=inv(K),inv(J)
        eta=Q(7,20)
        D=lambda k,l:min((k-l)%n,(l-k)%n)
        for i in range(n):
            check(A[i][i]-B[i][i]==E*A[i][j]*B[j][i])
            check(abs(A[i][j])<=2*eta**D(i,j))
            check(abs(B[i][j])<=2*eta**D(i,j))
            check(abs(A[i][i]-B[i][i])<=4*E*eta**(2*D(i,j)))
            count+=1
print(f'exact cyclic Green entry and rank-one resolvent checks: {count}')
