"""Finite exact chiral labels, cyclic route counts, and Weyl constants."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def require(x):
    if not x:
        raise ArithmeticError("relative flat transition replay")


def main():
    d=((1,2),(1,1),(2,3))
    def wedge(x,y):
        return x[0]*y[1]-x[1]*y[0]
    def u(x):
        return (3*x[0]+2*x[1],4*x[0]+3*x[1])
    def inv(x):
        return (3*x[0]-2*x[1],-4*x[0]+3*x[1])
    require(tuple(-wedge(x,u(x)) for x in d)==(4,-2,2))
    require(tuple(-wedge(x,inv(x)) for x in d)==(-4,2,-2))
    require(all(abs(wedge(x,y))==1 for i,x in enumerate(d) for y in d[i+1:]))
    require(wedge(d[2],u(d[0]))==wedge(d[2],u(d[1]))==-1)
    count=0
    for N in range(7,200,2):
        for r in (-4,-2,-1,1,2,4):
            a=(r+N//2)%N-N//2
            require(abs(a)<=4 and gcd(a,N)==1)
            for cut in range(N):
                hits=sum((cut-j)%N<abs(a) if a>0 else (j-1-cut)%N<abs(a) for j in range(N))
                require(hits==abs(a))
                count+=1
    require(2*Q(22,7)*(315+2772+3969)<45000)
    require(6*10**34*Q(1,10**80)<Q(1,100))
    print(f"Exact mixed and common relative shifts; directed wrap-cut counts: {count}")
    print("Fixed-degree twisted Weyl coefficient margins: exact rational checks")


if __name__ == "__main__":
    main()
