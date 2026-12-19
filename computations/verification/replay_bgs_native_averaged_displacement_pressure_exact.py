"""Exact ordered-colour autocorrelation, Fourier cap, and mark convolution."""
from fractions import Fraction as F
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("pulse convolution control")


G=list(product(range(4),repeat=2))
roots=((1,0),(0,1),(-1,0),(0,-1))


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def cj(a):
    return a[0],-a[1]


def norm(a):
    return a[0]**2+a[1]**2


def gadd(x,y):
    return ((x[0]+y[0])%4,(x[1]+y[1])%4)


def neg(x):
    return ((-x[0])%4,(-x[1])%4)


def sm(xs):
    a=(0,0)
    for x in xs:
        a=add(a,x)
    return a


def conv(a,b):
    return {v:sm(mul(a[x],b[gadd(v,neg(x))]) for x in G) for v in G}


def ft(a):
    return {k:sm(mul(a[x],roots[(-k[0]*x[0]-k[1]*x[1])%4]) for x in G) for k in G}


def n2(a):
    return sum(norm(a[x]) for x in G)


def main():
    mu={x:(F(1,2),0) if x in ((0,0),(2,0)) else (0,0) for x in G}
    need(sm(mu.values())==(1,0))
    cases=0
    for a,b in product(product(range(2),repeat=2),repeat=2):
        X={x:(x[0]-2,2-x[1]) if (x[0]%2,x[1]%2)==a else (0,0) for x in G}
        Y={x:(3-x[1],x[0]-1) if (x[0]%2,x[1]%2)==b else (0,0) for x in G}
        M=conv(mu,X)
        C={v:sm(mul(X[x],cj(Y[gadd(x,neg(v))])) for x in G) for v in G}
        J=conv(mu,C)
        A,B,F1,F2=ft(X),ft(Y),ft(C),ft(J)
        Z=ft(mu)
        need(sm(C.values())==sm(J.values()))
        need(G and all(F1[k]==mul(A[k],cj(B[k])) for k in G))
        need(all(F2[k]==mul(Z[k],F1[k]) for k in G))
        need(n2(J)*len(G)==sum(norm(F2[k]) for k in G))
        need(n2(J)<=max(norm(B[k]) for k in G)*n2(M))
        # Integer mark correction, Young using a simple (larger) component ℓ1.
        mark={x:(x[0]-1,x[1]-2) if (x[0]+x[1])%3==0 else (0,0) for x in G}
        l1=sum(abs(r)+abs(i) for r,i in mark.values())
        need(n2(conv(mu,mark))<=n2(mu)*l1*l1)
        cases+=1
    print(f"Fourier and Parseval normalization for {cases} ordered colour blocks: exact")
    print("Mass-one averaging and counting Young correction checked on the same pair space")


if __name__=="__main__":
    main()
