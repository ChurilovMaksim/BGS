"""Exact Gaussian-integer check of cyclic first-return counting and shift."""
from itertools import product


def require(ok):
    if not ok:
        raise ArithmeticError("contact Schur replay")


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]


def conj(a):
    return a[0],-a[1]


def total(xs):
    a=(0,0)
    for x in xs:
        a=add(a,x)
    return a


def mat(a,b):
    return [[total(mul(x,y) for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def syms(A):
    return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]


def sub(A,I,J):
    return [[A[i][j] for j in J] for i in I]


def tr(A):
    return total(A[i][i] for i in range(len(A)))


def ordered_compositions(m,j):
    if j==1:
        if m>=1:
            yield (m,)
    else:
        for i in range(1,m-j+2):
            for rest in ordered_compositions(m-i,j-1):
                yield (i,*rest)


def zero2():
    return [[(0,0),(0,0)],[(0,0),(0,0)]]


def eye2():
    return [[(1,0),(0,0)],[(0,0),(1,0)]]


def diff(A,B):
    return [[add(x,(-y[0],-y[1])) for x,y in zip(r,s)] for r,s in zip(A,B)]


def main():
    pairs=list(product(range(2),repeat=2))
    P=(0,3)
    Q=(1,2)
    U=(((3,0),(4,0)),((-4,0),(3,0)))
    # Gaussian integer unitaries divided by 5; Y=Ad_U has denominator 25.
    CU=(U[0],tuple(mul((0,1),x) for x in U[1]))
    data=[]
    for X in (U,CU):
        require(mat(X,syms(X))==[[(25,0),(0,0)],[(0,0),(25,0)]])
        Y=[[mul(X[a][c],conj(X[b][d])) for c,d in pairs] for a,b in pairs]
        A,B,C,T=(sub(Y,I,J) for I,J in ((P,P),(P,Q),(Q,P),(Q,Q)))
        returns=[None,A]
        t=eye2()
        for m in range(2,9):
            returns.append(mat(B,mat(t,C)))
            t=mat(T,t)
        n=0
        for m in range(1,9):
            raw=[(0,0)]*(m+1)
            for path in product(range(4),repeat=m):
                j=sum(i in P for i in path)
                z=(1,0)
                for k,x in enumerate(path):
                    z=mul(z,Y[path[(k+1)%m]][x])
                raw[j]=add(raw[j],z)
            tp=eye2()
            for h in range(m):
                tp=mat(T,tp)
            require(raw[0]==tr(tp))
            for j in range(1,m+1):
                s=(0,0)
                for comp in ordered_compositions(m,j):
                    z=eye2()
                    for k in comp:
                        z=mat(z,returns[k])
                    s=add(s,tr(z))
                require(mul((j,0),raw[j])==mul((m,0),s))
                n+=1
        data.append((A,B,C,T,returns))
    A,B,C,T,ret=data[0]
    A1,B1,C1,T1,ret1=data[1]
    require(A==A1 and B==B1)
    D=[[(0,-1),(0,0)],[(0,0),(0,1)]]
    require(mat(D,C)==C1 and mat(D,T)==T1)
    powers=[[eye2()],[eye2()]]
    for ts,tt in zip(powers,(T,T1)):
        for _ in range(7):
            ts.append(mat(tt,ts[-1]))
    for m in range(2,9):
        S=zero2()
        for k in range(m-1):
            v=mat(B,mat(powers[1][k],mat(diff(D,eye2()),mat(powers[0][m-2-k],C))))
            S=diff(S,diff(zero2(),v))
        require(S==diff(ret1[m],ret[m]))
    print(f"Rooted cyclic contact counts: {2*n} exact classes and 16 no-contact traces")
    print("Exact relative-deck resolvent coefficients: 7 matrix checks")


if __name__=="__main__":
    main()
