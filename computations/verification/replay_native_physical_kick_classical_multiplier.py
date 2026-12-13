#!/usr/bin/env python3
"""Certify finite crossover multiplier values by Gaussian-integer moments."""
from fractions import Fraction as F
from math import factorial


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def gauss_add(a,b):
    return a[0]+b[0], a[1]+b[1]


def gauss_mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def combine(left,right):
    out={}
    for (q,p),(a,b) in left.items():
        for (u,v),(c,d) in right.items():
            key=(q+u,p+v)
            x,y=out.get(key,(0,0))
            out[key]=(x+a*c-b*d,y+a*d+b*c)
    return {k:v for k,v in out.items() if v != (0,0)}


def literal():
    # r=(2-e(7q)-e(-7q))(2+e(q)+e(-q))/4.
    four_r=combine({(0,0):(2,0),(7,0):(-1,0),(-7,0):(-1,0)},
                   {(0,0):(2,0),(1,0):(1,0),(-1,0):(1,0)})
    g={(7,0):(2000,0),(-7,0):(2000,0),(0,0):(-400,0)}
    for k,v in four_r.items():
        g[k]=gauss_add(g.get(k,(0,0)),gauss_mul(v,(100,0)))
    # 4000*(r(q)/100)*sin(2pi q) = four_r*(−5i e(q)+5i e(−q)).
    z=combine(four_r,{(1,0):(0,-5),(-1,0):(0,5)})
    for k,v in z.items():
        g[k]=gauss_add(g.get(k,(0,0)),v)
    shift={(a,b):gauss_mul(v,((-1)**(a%2),0)) for (a,b),v in four_r.items()}
    # cos(2pi p-alpha0)= [(-3-4i)e(p)+(-3+4i)e(-p)]/10.
    z=combine(shift,{(0,1):(-3,-4),(0,-1):(-3,4)})
    for k,v in z.items():
        g[k]=gauss_add(g.get(k,(0,0)),v)
    g={k:v for k,v in g.items() if v != (0,0)}
    require(sum(abs(a)+abs(b) for a,b in g.values())<=8000,"norm bound")
    require(g.get((0,0),(0,0))==(0,0),"literal mean")
    for (x,y),(a,b) in g.items():
        require(g[(-x,-y)]==(a,-b),"symbol reality")
    return g


def main():
    g=literal()
    degree=26
    moments=[]
    power={(0,0):(1,0)}
    for k in range(degree+1):
        a,b=power.get((0,0),(0,0))
        require(b==0,k)
        moments.append(F(a,4000**k))
        if k<degree:
            power=combine(power,g)
    plateau=F(187432,114095)
    for t in (F(1,2),F(1),F(2)):
        re=sum((-1)**(k//2)*t**k*moments[k]/factorial(k) for k in range(0,degree+1,2))
        im=-sum((-1)**(k//2)*t**k*moments[k]/factorial(k) for k in range(1,degree+1,2))
        error=(2*t)**(degree+1)/factorial(degree+1)
        # Real-line Taylor remainder |exp(-ix)-sum| <= |x|^(n+1)/(n+1)!.
        a=re*re+im*im
        r=(2+error)*error
        lower,upper=plateau*(a-r),plateau*(a+r)
        require(0<lower<upper<plateau and upper-lower<F(1,10**9),t)
        d=10**9
        los=lower*d
        his=upper*d
        flo=los.numerator//los.denominator
        cei=-(-his.numerator//his.denominator)
        print(f"T={t}: canonical signed degree-zero limit in [{flo}/{d},{cei}/{d}]")
    print(f"PASS exact {degree+1} classical multiplier moments")


if __name__=="__main__":
    main()
