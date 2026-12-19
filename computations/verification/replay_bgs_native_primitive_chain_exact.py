"""Finite exact mixed wedge and modular counterexample replay."""
from math import gcd


def require(x):
    if not x:
        raise ArithmeticError("primitive integer chain replay")


def main():
    directions=((1,2),(1,1),(2,3))
    def wedge(v,w):return v[0]*(4*w[0]+3*w[1])-v[1]*(3*w[0]+2*w[1])
    table=tuple(tuple(wedge(v,w) for w in directions) for v in directions)
    require(table==((-4,-3,-7),(3,2,5),(-1,-1,-2)))
    n=0
    witnesses=0
    for N in range(7,1002,2):
        v=((N-1)//2,N)
        require(gcd(*v)==1 and wedge(v,v)%N==1 and abs(wedge(v,v))>1)
        n+=1
    V=[(q,p) for q in range(-10,11) for p in range(-10,11) if gcd(q,p)==1]
    for v in V:
        for w in V:
            if abs(wedge(w,v))==1:
                require(abs(2*v[0]**2-v[1]**2)*abs(2*w[0]**2-w[1]**2)>=1)
                witnesses+=1
    require(wedge((1,1),(0,1))==1 and wedge((0,1),(1,1))==-5)
    print(f"Mixed transition wedge table and modular counterchains: {n} odd dimensions")
    print(f"Exact nonzero Pell norm bounds on finite primitive arrows: {witnesses}")


if __name__ == "__main__":
    main()
