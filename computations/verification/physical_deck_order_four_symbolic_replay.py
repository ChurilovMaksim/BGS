#!/usr/bin/env python3
"""Exact symbolic lower bounds for the literal four-derivative certificate."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from math import prod
from sympy import Poly, chebyshevt, diff, div, expand, gcdex, symbols, symmetrize
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix


def norm(poly, variables, weights):
    return sum(abs(c) * prod(w**i for w,i in zip(weights,powers))
               for powers,c in Poly(poly,*variables).terms())


def divided_difference(p,x,y):
    d,r=div(p-p.subs(x,y),x-y,x)
    assert r==0
    f,remainder,substitutions=symmetrize(expand(d),[x,y],formal=True)
    assert remainder==0
    return f,tuple(a for a,b in substitutions)


def sylvester_bezout(f,g,u,v):
    F,G=Poly(f,v),Poly(g,v)
    m,n=F.degree(),G.degree()
    size=m+n
    domain=ZZ.poly_ring(u)
    def elem(i,j):
        k=i-(j if j<n else j-n)
        return domain.from_sympy((F if j<n else G).nth(k)) if k>=0 else domain.zero
    matrix=DomainMatrix.from_list([[elem(i,j) for j in range(size)] for i in range(size)],domain)
    det=domain.to_sympy(matrix.det())
    rows=list(range(1,size))
    cof=[domain.to_sympy((-1)**j*matrix.extract(rows,[i for i in range(size) if i!=j]).det())
         for j in range(size)]
    a=sum(cof[j]*v**j for j in range(n))
    b=sum(cof[n+j]*v**j for j in range(m))
    assert Poly(a*f+b*g-det,u,v).is_zero
    return det,a,b


def main():
    x,y=symbols("x y")
    T=chebyshevt(7,x)
    P=expand((1+T)*(1-x))
    Q=expand((1-T)*(1+x))
    D2=expand((1-x*x)*diff(P,x,2)-x*diff(P,x))
    R=expand((1-x*x)*diff(P,x)**2)
    f,(u,v)=divided_difference(P,x,y)
    g,_=divided_difference(D2,x,y)
    h,_=divided_difference(R,x,y)
    d,a,b=sylvester_bezout(f,g,u,v)
    e,c,j=sylvester_bezout(f,h,u,v)
    k,l,gcd=gcdex(d,e,u)
    assert gcd==1
    aa=Poly(k*a+l*c,u,v).as_expr()
    bb=Poly(k*b,u,v).as_expr()
    cc=Poly(l*j,u,v).as_expr()
    assert Poly(aa*f+bb*g+cc*h-1,u,v).is_zero
    assert all(norm(p,(u,v),(2,1))<10**z
               for p,z in zip((aa,bb,cc),(41,37,34)))
    odd=expand((1-x*x)*diff(Q,x,2)-3*x*diff(Q,x)-Q)
    even0=100*T+10*Q-10
    even=expand((1-x*x)*diff(even0,x,2)-x*diff(even0,x))
    a,b,gcd=gcdex(diff(P,x),odd,x)
    assert gcd==1
    assert Poly(a*diff(P,x)+b*odd-1,x).is_zero
    assert norm(a,(x,),(1,))+norm(b,(x,),(1,))<80
    assert [norm(p,(x,),(1,)) for p in (diff(P,x),diff(P,x,2),diff(odd,x),diff(even,x))] == [2606,12894,188462,6185900]
    print("PASS: two exact Sylvester identities, summed divided-difference Bezout, "
          "univariate odd-mode Bezout, and all rational polynomial norm caps.")


if __name__=="__main__":
    main()
