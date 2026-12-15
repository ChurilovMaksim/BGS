#!/usr/bin/env python3
"""Exact finite controls for TRACE-766/767; no input or third-party packages.

Integer cyclotomic exponents verify ordered Weyl products, fourfold alias
parity and the midpoint multiplier. Integer Pell arithmetic checks the bare
Hessian and reflected cancellation. No analytic or asymptotic estimate is
tested. Fixed loops: six odd moduli <=21, labels/offsets in [-2,2]^2, and
bare clocks <=100.
"""
from fractions import Fraction
from itertools import product


def need(ok, scope):
    if not ok:
        raise ArithmeticError(scope)


def sigma(d,e):
    return d[0]*e[1]-d[1]*e[0]


def wexp(d,j):
    k,l=d
    return k*(2*j+l)


def signed(d):
    k,l=d
    return [(-k,-l),(k,l),(-k,l),(k,-l)]


def main():
    labels=list(product(range(-2,3), repeat=2))
    products=midpoints=aliases=characters=0
    for n in (3,5,7,9,15,21):
        for d,e in product(labels,repeat=2):
            c=(d[0]+e[0],d[1]+e[1])
            k,l=d
            a,b=e
            for j in range(n):
                need((wexp(d,j)+wexp(e,j+l)-wexp(c,j)+sigma(d,e))%(2*n)==0,
                     ("ordered product", n, d, e, j))
                products+=1
                need((sigma(e,d)+wexp(e,j)+wexp(d,j+b)-wexp(c,j))%(2*n)==0,
                     ("midpoint multiplier", n, d, e, j))
                midpoints+=1
                alias=(k+n*a,l+n*b)
                exponents=[]
                for sd,sa in zip(signed(d),signed(alias),strict=True):
                    r,s=(sa[0]-sd[0])//n,(sa[1]-sd[1])//n
                    need((wexp(sa,j)-wexp(sd,j)-n*(sd[0]*s+sd[1]*r+n*r*s))%(2*n)==0,
                         ("ordinary alias", n, sd, r, s, j))
                    exponents.append((wexp(sa,j)-wexp(sd,j))//n)
                    aliases+=1
                need((exponents[0]+exponents[1]-exponents[2]-exponents[3])%2==0,
                     ("reflected quartet", n, d, e, j))
            q,p=e
            jd=(l,-k)
            need((k*q+l*p-sigma(e,jd))%2==0,("mark deck descent",d,e))
            # Pull J(s_i e) back by s_i^T, including the two conjugations.
            pulls=[]
            for sx,sy,conj in [(-1,-1,1),(1,1,1),(-1,1,-1),(1,-1,-1)]:
                u,v=sx*q,sy*p
                pulls.append((conj*sx*v, -conj*sy*u))
            need(tuple(sum(v[i] for v in pulls) for i in (0,1))==(4*p,-4*q),
                 ("intrinsic fourfold chord",d,e))
            characters+=1
    A,B=1,0
    for m in range(1,101):
        A,B=3*A+4*B,2*A+3*B
        delta=2*(1-A)
        need(A*A-2*B*B==1, ("Pell",m))
        inverse=[(Fraction(1-A,delta),Fraction(-2*B,delta)),
                 (Fraction(-B,delta),Fraction(1-A,delta))]
        hess=((inverse[0][1],Fraction(1,2)-inverse[0][0]),
              (inverse[1][1]-Fraction(1,2),-inverse[1][0]))
        need(hess==((Fraction(B,A-1),0),(0,Fraction(-B,2*(A-1)))),
             ("midpoint Hessian",m))
        need(B<=A-1 and 2*B*B>=(A-1)**2,("Hessian bounds",m))
    print("ordered Weyl exponents",products)
    print("exact midpoint shifts",midpoints)
    print("raw reflected aliases",aliases)
    print("deck characters and intrinsic chords",characters)
    print("100 Pell powers with exact diagonal midpoint Hessian")
    print("PASS: finite Weyl and bare Hessian algebra only; no Ward or trace limit test.")


if __name__=="__main__":
    main()
