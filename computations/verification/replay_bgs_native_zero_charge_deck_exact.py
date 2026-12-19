"""Finite exact Weyl labels and nonselfadjoint deck Dirichlet identities."""
from fractions import Fraction
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("zero-charge deck replay")


def main():
    support = [(k, 0) for k in range(-9, 10)] + [(k,l) for k in range(-8,9) for l in (-1,1)]
    for sign in (-1,1):
        output=(35,37*sign)
        pair=[(v,u,(3*u[0]+2*sign*u[1],4*sign*u[0]+3*u[1]))
              for v in support for u in support
              if (v[0]+3*u[0]+2*sign*u[1],v[1]+4*sign*u[0]+3*u[1])==output]
        require(pair==[((8,sign),(9,0),(27,36*sign))])
        v,_,t=pair[0]
        require(v[0]*t[1]-v[1]*t[0]==261*sign)
    for r, d in (((1,0),(1,2)),((0,1),(1,1)),((1,1),(2,3))):
        require((r[0]+r[1],2*r[0]+r[1])==d)
    M=((1,2,0),(0,1,2),(2,0,1))
    def dot(z,w): return z[0]*w[0]+z[1]*w[1]
    count=0
    for a,b,c in product(range(-3,4),repeat=3):
        z=((a,b),(b,c),(c,a))
        lhs=sum(Fraction(M[i][j],3)*dot(z[i],z[j]) for i in range(3) for j in range(3))-sum(dot(v,v) for v in z)
        rhs=-sum(Fraction(M[i][j],6)*(dot(z[i],z[i])+dot(z[j],z[j])-2*dot(z[i],z[j])) for i in range(3) for j in range(3))
        require(lhs==rhs and rhs<=0)
        count+=1
    print("Both signed extremal Fourier coefficients and all three deck windings: exact")
    print(f"Doubly-stochastic nonselfadjoint Hermitian-form checks: {count}")


if __name__ == "__main__":
    main()
