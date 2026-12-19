"""Finite exact centered-lift and low-defect Weyl word controls."""
from itertools import product
from math import comb
from random import Random


def need(x):
    if not x:
        raise ArithmeticError("low-defect Weyl echo replay")


def bare(x):
    q,p=x
    return 3*q-4*p,-2*q+3*p


def cn(x,N):
    return tuple((v+(N-1)//2)%N-(N-1)//2 for v in x)


def main():
    rng=Random(951)
    checked=0
    for N in (41,41**2,41**3):
        classes=list(product(range(N),repeat=2)) if N==41 else [(rng.randrange(N),rng.randrange(N)) for _ in range(1200)]
        a,b,h=1,0,0
        while not (a>=4*N or 2*b*b>=(4*N-a)**2):
            a,b,h=3*a+4*b,2*a+3*b,h+1
        for v in classes:
            if v==(0,0):
                continue
            x=cn(v,N)
            large=False
            for _ in range(2*h+1):
                y=bare(x)
                large|=16*max(abs(v1) for v1 in x)>N
                x=cn(y,N)
                need(x!=(0,0))
            need(large)
            checked+=1
    # Exact enumeration of a small cyclic nonzero-label word model.
    q=5
    L=list(range(1,q))
    next0=lambda x:(2*x)%q
    for m in range(1,7):
        counts=[0]*(m+1)
        for word in product(L,repeat=m):
            r=sum(word[(j+1)%m]!=next0(x) for j,x in enumerate(word))
            counts[r]+=1
        need(all(c<=len(L)*comb(m,r)*len(L)**r for r,c in enumerate(counts)))
    print(f"Literal centered lattice runs with mandatory macro-step: {checked} finite checks")
    print("Nonzero-label path count by defect positions: exact small cyclic controls")
if __name__=="__main__":
    main()
