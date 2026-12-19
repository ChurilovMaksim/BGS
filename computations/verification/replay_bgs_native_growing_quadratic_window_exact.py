"""Finite exact simplex weights and two-slot Cartan endpoint conics."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial
from random import Random


def require(x):
    if not x:
        raise ArithmeticError("growing quadratic window replay")


def valuation(x,p,k):
    t=0
    while t<k and x%p==0:
        t+=1
        x//=p
    return t


def main():
    shapes=0
    for m in range(1,7):
        for j in range(1,9):
            total=F(0)
            for s in combinations_with_replacement(range(m),j):
                w=F(1)
                for k in range(m):
                    w/=factorial(s.count(k))
                total+=w
                shapes+=1
            require(total==F(m**j,factorial(j)))
    states=0
    rng=Random(941)
    for p,maxe in ((3,5),(5,4),(41,2)):
        for e in range(1,maxe+1):
            d=p**e
            units=tuple(a for a in range(d) if a%p)
            for j in range(90):
                ex=j%(e+1)
                x=p**ex*rng.randrange(p**(e-ex))
                y=p**min(ex,e)*rng.randrange(p**(e-min(ex,e)))
                c1,c2=rng.choice(units),rng.choice(units)
                if j%13==0:
                    c2=c1
                direct=0
                via=0
                for u in units:
                    v=(x-u)%d
                    if v%p==0:
                        continue
                    direct+=((c1*pow(u,-1,d)+c2*pow(v,-1,d)-y)%d==0)
                    via+=((y*u*u-(x*y+c1-c2)*u+c1*x)%d==0)
                all_roots=sum((y*u*u-(x*y+c1-c2)*u+c1*x)%d==0 for u in range(d))
                h=min(valuation(x,p,e),valuation(y,p,e))
                require(direct==via<=all_roots)
                require(all_roots**2<=4*p**(e+h))
                states+=1
    print(f"Ordered continuous expansion weights: {shapes} rational tie cases")
    print(f"Two-slot endpoint conic reduction and root bound: {states} exact finite cases")


if __name__=="__main__":
    main()
