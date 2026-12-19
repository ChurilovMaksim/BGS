"""Exact numerical margins and the signed marked/unmarked decomposition."""
from fractions import Fraction as F
from itertools import product


def require(ok):
    if not ok:
        raise ArithmeticError("canonical transverse control")


def bilinear(M, x, y):
    return sum(M[i][j]*x[i]*y[j] for i,j in product(range(len(x)), repeat=2))


def main():
    require(F(1415,1000)**2>2)
    require(F(174,1000)*(1+F(1415,1000))<F(421,1000))
    require(F(209,174)<2)
    require(F(174,1000)/F(9998,10000)<F(175,1000))
    g=(F(3,5),F(-4,7),F(2,9))
    eps=(F(1,111),F(2,113),F(-1,115))
    a=tuple(x+y for x,y in zip(g,eps))
    J=[[F(1) for _ in g] for _ in g]
    mask=[[F(1,1+abs(i-j)) for j in range(len(g))] for i in range(len(g))]
    comp=[[1-x for x in row] for row in mask]
    for M in (mask,comp,J):
        require(bilinear(M,a,a)-bilinear(M,g,g)==(
            bilinear(M,g,eps)+bilinear(M,eps,g)+bilinear(M,eps,eps)))
    require(bilinear(J,a,a)==sum(a)**2)
    require(bilinear(comp,a,a)-bilinear(comp,g,g)==(
        (bilinear(J,a,a)-bilinear(J,g,g))-(bilinear(mask,a,a)-bilinear(mask,g,g))))
    print("Signed unrestricted and marked amplitude subtraction: exact rational replay")
    print("Gaussian bases below .421 and .175: exact rational margins")


if __name__=="__main__":
    main()
