"""Exact supports and constant Fourier coefficient on actual deck groups (not physical band evaluation)."""
from fractions import Fraction as F
from collections import deque
def require(c,x):
    if not c: raise ArithmeticError(x)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def power(A,k):
    B=((1,0),(0,1))
    for _ in range(k):B=mul(A,B)
    return B
def modgroup(B):
    a,b=B[0];c,d=B[1]; D=a*d-b*c
    q=abs(D)
    v=(d//1,-c);w=(-b,a)
    S={(0,0)}; Q=deque(S)
    while Q:
        x=Q.popleft()
        for i,j in (v,w):
            y=((x[0]+i)%q,(x[1]+j)%q)
            if y not in S:S.add(y);Q.append(y)
    require(len(S)==q,("smith",len(S),q))
    return q,S
L=((3,-4),(-2,3)); S=((3,4),(2,3))
for m in range(2,7):
    h=m//2;T=power(L,m)
    A=tuple(tuple(T[i][j]-(i==j) for j in range(2)) for i in range(2))
    X=power(L,m-h);Y=power(S,h)
    B=tuple(tuple(X[i][j]-Y[i][j] for j in range(2)) for i in range(2))
    require(mul(power(L,h),B)==A,"balance")
    D,G=modgroup(A);D0,G0=modgroup(B)
    require(D0==D and G0==G,"balanced deck")
    for root in (5,7,11):
        a=F(2,root)
        margins=[]
        for x in range(D):
            d=F(min(x,D-x),D)
            margins.append(max(F(0),1-d/a))
        coeff=sum(margins[i]*margins[j] for i,j in G)/D
        support=sum(bool(margins[i] and margins[j]) for i,j in G)
        require(coeff>=a*a,(m,root,coeff))
        print(m,D,root,support, float(coeff))
