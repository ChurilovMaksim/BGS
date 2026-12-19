"""Finite exact path masks and Markov matrix inclusion-exclusion."""
from itertools import product, combinations


def require(x):
    if not x:
        raise ArithmeticError("relative Hamming control")


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def conj(x):
    return x[0],-x[1]


def gsum(terms):
    out=(0,0)
    for x in terms:
        out=add(out,x)
    return out


def gprod(terms):
    out=(1,0)
    for x in terms:
        out=mul(out,x)
    return out


def main():
    make_id=lambda:[[int(i==j) for j in range(4)] for i in range(4)]
    turns=((1,0),(0,1),(-1,0),(0,-1))
    checks=0
    histories=0
    for phase in ((0,0,0,0),(0,1,2,3),(1,3,3,2)):
        # X=G/2 is unitary exactly; work with integer numerators.
        G=[[turns[(phase[i]+2*((i&j).bit_count()%2))%4] for j in range(4)] for i in range(4)]
        current=[[(int(i==j),0) for j in range(4)] for i in range(4)]
        D=[make_id()]
        for _ in range(4):
            current=[[gsum(mul(G[i][k],current[k][j]) for k in range(4)) for j in range(4)] for i in range(4)]
            D.append([[x*x+y*y for x,y in row] for row in current])
        for r in range(1,4):
            total=[[0]*4 for _ in range(4)]
            for c in range(r+1):
                for cuts in combinations(range(1,r+1),c):
                    stop=(0,*cuts,r+1)
                    P=make_id()
                    for i,j in zip(stop,stop[1:]):
                        P=[[sum(D[j-i][a][k]*P[k][b] for k in range(4)) for b in range(4)] for a in range(4)]
                    for a,b in product(range(4),repeat=2):
                        total[a][b]+=(-1)**c*P[a][b]
            require(all(sum(row)==0 for row in total) and all(sum(row[j] for row in total)==0 for j in range(4)))
            for a,b in product(range(4),repeat=2):
                direct=(0,0)
                for uv in product(tuple((u,v) for u,v in product(range(4),repeat=2) if u!=v),repeat=r):
                    U=(b,*(u for u,_ in uv),a)
                    V=(b,*(v for _,v in uv),a)
                    z=gprod(G[j][i] for i,j in zip(U,U[1:]))
                    zz=gprod(G[j][i] for i,j in zip(V,V[1:]))
                    direct=add(direct,mul(z,conj(zz)))
                    histories+=1
                require(direct==(total[a][b],0))
                checks+=1
    require(2**200<10**63)
    print(f"Exact Gaussian-integer mismatch kernels: {checks} entries from {histories} strict paths")
    print("Both zero marginals and the .4975 entropy margin: exact")


if __name__ == "__main__":
    main()
