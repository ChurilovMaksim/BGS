"""Exact finite controls: two labelled arrivals and row-energy identities."""
from fractions import Fraction as Q
from itertools import product

def require(test, name):
    if not test:
        raise ArithmeticError(name)

def matrices(v):
    D=sum(a*a for a in v)
    n=len(v)
    A=[[D*(x==y)-2*v[x]*v[y] for y in range(n)] for x in range(n)]
    K=[[[A[x][y] if (x+y)%n==k else 0
         for y in range(n)] for x in range(n)] for k in range(n)]
    return n,D,A,K

def direct(n,A,K,m,j,pi):
    accum=[Q(0)]*(m+1)
    for x in product(range(n),repeat=m):
        times=[r for r,a in enumerate(x) if a==j]
        a=len(times)
        if a<2:
            continue
        for r,s in zip(times,times[1:]+times[:1]):
            base=1
            for z in range(m):
                if z!=r and z!=s:
                    base*=A[x[z]][x[z-1]]
            accum[a]+=Q(base*sum(K[pi[k]][j][x[r-1]]*K[k][j][x[s-1]]
                                for k in range(n)),a)
    return accum

def arrival_weights(n,A,K,m,j):
    # v at length d tracks visits through the penultimate time;
    # then insert one marked transition to j.
    arr=[None]
    v=[[int(x==j) for x in range(n)]]+[[0]*n for _ in range(m)]
    for length in range(1,m+1):
        arr.append([[sum(K[k][j][y]*v[a-1][y] for y in range(n))
                     for k in range(n)] for a in range(1,m+1)])
        nv=[[0]*n for _ in range(m+1)]
        for a in range(m+1):
            for x in range(n):
                b=a+int(x==j)
                if b<=m:
                    nv[b][x]+=sum(A[x][y]*v[a][y] for y in range(n))
        v=nv
    return arr

def ordered(n,A,K,m,j,pi):
    arr=arrival_weights(n,A,K,m,j)
    acc=[Q(0)]*(m+1)
    for a in range(2,m+1):
        acc[a]=Q(m,a)*sum(
            arr[r][0][k]*arr[m-r][a-2][pi[k]]
            for r in range(1,m) for k in range(n)
        )
    return acc

def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(a))) for j in range(len(a))]
            for i in range(len(a))]
def tr(a):
    return list(map(list,zip(*a)))
def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]

def gram(n,D,A,j):
    I=[[Q(x==y) for y in range(n)] for x in range(n)]
    F=[[Q(0) if x==j else Q(A[x][y],D) for y in range(n)] for x in range(n)]
    PJ=[[Q(x==y==j) for y in range(n)] for x in range(n)]
    require(sub(I,mm(F,tr(F)))==PJ,"co-isometry defect")
    ctl=[[Q(0)]*n for _ in range(n)]
    for p in (1,2,3,4,5,6,7,8):
        if p==1:
            power=I
        v=[power[x][j] for x in range(n)]
        ctl=[[ctl[x][y]+v[x]*v[y] for y in range(n)] for x in range(n)]
        power=mm(power,F)
        require(ctl==sub(I,mm(power,tr(power))),"arrival Gram telescope")
    return 8

def main():
    cnt=cnt2=0
    for v in ([1,2,-1],[1,-1,2,3]):
        n,D,A,K=matrices(v)
        require(mm(A,tr(A))==[[D*D*(x==y) for y in range(n)] for x in range(n)],
                "exact unitary input")
        for j in range(n):
            cnt2+=gram(n,D,A,j)
            for m in range(2,7):
                for pi in [list(range(n)),[(1-k)%n for k in range(n)],
                           [(k+1)%n for k in range(n)]]:
                    require(direct(n,A,K,m,j,pi)==ordered(n,A,K,m,j,pi),
                            (n,j,m,pi))
                    cnt+=1
    print("ordered two-arrival cyclic identities:",cnt)
    print("return controllability identities:",cnt2)

if __name__=="__main__":
    main()
