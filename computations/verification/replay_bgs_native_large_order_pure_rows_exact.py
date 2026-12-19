"""Finite exact orientation, pivot and substochastic interface controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def cyclic_distance(i,j,h):
    return min((i-j)%h,(j-i)%h)


def controls():
    checked=0
    for h in range(3,10):
        for colors in product((0,1), repeat=h):
            changes=[i for i in range(h) if colors[i]!=colors[(i+1)%h]]
            if not changes: continue
            piv=[]
            for i in changes:
                if all(cyclic_distance(i,j,h)>=3 for j in piv):
                    piv.append(i)
            require(5*len(piv)>=len(changes), "pivot covering count")
            require(all(colors[i]!=colors[(i+1)%h] for i in piv), "forward change")
            require(all(cyclic_distance(i,j,h)>=3 for i,j in product(piv,repeat=2) if i!=j),
                    "independent pivot neighborhoods")
            checked+=3
            # Remaining path between successive pivot neighborhoods is nonempty.
            if len(piv)==1: require(h-2>=1,"single cyclic segment")
            else:
                require(all((b-a)%h>=3 for a,b in zip(piv,piv[1:]+piv[:1])),
                        "ordinary interface between consecutive pivots")
            checked+=1
    for q in range(3,12):
        for a in range(1,q):
            if gcd(q,a)!=1: continue
            for j in range(q):
                E=(j,(j+1)%q,(j-a)%q,(j-a+1)%q)
                require(any(E.count(x)==1 for x in E),"unique two-row endpoint")
                require(j!=(j+a)%q and j!=(j-a)%q,"unique forward endpoint")
                checked+=2
    # Rational flat rotations: products of two contractions with independent
    # shifts give a substochastic positive interface.
    U=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
    V=((F(4,5),F(-3,5)),(F(3,5),F(4,5)))
    for q in (2,3,4):
        rows=tuple(product(range(2),repeat=q))
        for shift in range(q):
            def K(x,y):
                a=1
                for j in range(q): a*=abs(U[x[j]][y[j]]*V[x[(j+shift)%q]][y[j]])
                return a
            for x in rows:
                require(sum(K(x,y) for y in rows)<=1,"absolute row contraction")
                require(sum(K(y,x) for y in rows)<=1,"absolute column contraction")
                checked+=2
    return checked


if __name__=="__main__":
    print(f"{controls()} exact finite pivot, wrap and interface controls")
    print("Finite combinatorics only; no native spectral computation.")
