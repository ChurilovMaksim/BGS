"""Finite witness, parity, and rooted-mask arithmetic for fixed powers."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def require(ok):
    if not ok:
        raise ArithmeticError("fixed-power Markov control")


def mul(a,b):
    return tuple(tuple(sum(a[i][l]*b[l][j] for l in range(2))
                       for j in range(2)) for i in range(2))


def matvec(a,v):
    return tuple(sum(a[i][j]*v[j] for j in range(2)) for i in range(2))


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def main():
    Sinv=((3,-2),(-4,3))
    S=((3,2),(4,3))
    require(mul(S,Sinv)==((1,0),(0,1)))
    for d,ls,ds in (((1,2),((7,1),(8,1)),(-13,-15)),
                    ((1,1),((7,0),(8,0)),(-7,-8)),
                    ((2,3),((7,1),(8,1)),(-19,-22))):
        require(tuple(det(d,l) for l in ls)==ds and gcd(*ds)==1)
        dk=d
        for k in range(1,9):
            dk=matvec(S,dk)
            B=abs(det(d,dk))
            require(2<=B<=11**k)
            if k==5:
                require(B==1189*abs(det(d,matvec(S,d))) and B%41==0)
            for l in ls:
                beta=Q(det(l,dk),det(d,dk))
                require(abs(beta)>=Q(6,7))
        for l in ls:
            q,p=matvec(Sinv,l)
            require(q>0 and p < -1)
    for k in range(1,9):
        require(8*132**(2*k)*10**4<10**39)
        require(k*12**(k-1)*10**15 <= 10**24)
    require(2**100<10**51)
    tested=0
    for m in range(2,15):
        for bits in product((False,True),repeat=m):
            d=sum(bits)
            if not 0<d<m:
                continue
            lengths=[]
            for j in range(m):
                if bits[j] and not bits[j-1]:
                    l=1
                    while bits[(j+l)%m]:
                        l+=1
                    lengths.append(l)
            require(sum(lengths)==d)
            long=sum(l>=8 for l in lengths)
            require(8*long<=d)
            if 25*d<=22*m:
                require(100*(m-d-long)>=m)
                tested+=1
    print("Coprime branch characters, exact k=5 arithmetic, and complex-radius margins: PASS")
    print(f"Rooted circular masks: {tested} cases and exact 88 percent entropy margin")


if __name__=="__main__":
    main()
