#!/usr/bin/env python3
"""Finite area, counting and moment checks for the fixed AP primitive family.

Exact arithmetic uses standard-library integers/Fraction. mpmath is used
only for the labelled numerical illustration; no numerical value enters
the fixed-R proof of the strict bound. No symmetry, phase asymptotic or
orbit counting on the actual map is inferred from this replay.
"""
from fractions import Fraction as F
from itertools import product


def need(ok, scope):
    if not ok:
        raise ArithmeticError(scope)


def wedge(a,b):
    return a[0]*b[1]-a[1]*b[0]


def double_area(a,b,c):
    return wedge(a,b)+wedge(b,c)+wedge(c,a)


def area_checks():
    n=0
    for u,s,v,t in product(range(-4,5),repeat=4):
        z=[(0,0),(u,s),(v,t)]
        cuts=[(0,1),(1,2),(2,0)]
        total=double_area(*z)
        target=[]
        for i,j in cuts:
            a,b=z[i],z[j]
            moved=(b[0],a[1])
            total+=double_area(a,moved,b)
            target.append(moved)
        need(total==2*((u-v)*s+v*t),("triangle plus ribbons",u,s,v,t))
        need(target==[(u,0),(v,s),(0,t)],("inverse ports",u,s,v,t))
        n+=1
    return n


def time_checks():
    n=overlaps=0
    for m in range(10,191):
        for d in range((7*m+24)//25,3*m//10+1):
            need(d+d+(m-2*d)==m and m-2*d>d,("large gap",m,d))
            for c in range(m):
                b=(2*c+1)%m
                a=b+c
                forward=((a-b)%m,(a+2*d-(b+d))%m,(a+d-(b+m-d))%m)
                need(forward==tuple((c+j*d)%m for j in range(3)),
                     ("three forward translations",m,d,c))
                inverse=((b+m-d-(a+d))%m,(b+d-(a+2*d))%m,(b-(a+m))%m)
                need(inverse==tuple((-c+(j-2)*d)%m for j in range(3)),
                     ("inverse translations",m,d,c))
                E=c if 2*c<=m else c-m
                actual=sum(0<=(i+E)%m<d for i in range(d))
                need(actual==max(0,d-abs(E)),("cyclic overlap",m,d,c))
                n+=1
                overlaps+=1
    return n,overlaps


def moment(k):
    if k%2:
        return F(0)
    # 32 int_0^(1/4) x^k (1-4x)^2 dx.
    return 32*(F(1,4)**(k+1)/F(k+1)-8*F(1,4)**(k+2)/F(k+2)
               +16*F(1,4)**(k+3)/F(k+3))


def main():
    areas=area_checks()
    schedules,overlaps=time_checks()
    m0,m2=moment(0),moment(2)
    m3=F(3,2)**3*m0+3*F(3,2)*m2
    need((m0,m2,m3)==(F(8,3),F(1,60),F(363,40)),"canonical tent moments")
    need(F(2,50)*m3==F(363,1000),"symmetrized clock factor")
    lower=F(363,1000)*F(397,32)
    need(lower==F(144111,32000)>4,"rigorous strict margin")
    print("exact triangle/ribbon and inverse ports",areas)
    print("exact AP and inverse schedule labels",schedules)
    print("exact cyclic overlap lengths",overlaps)
    print("exact tent zeroth, centered second and third moments",m0,m2,m3)
    print("rigorous strict lower bound on fixed negative magnitude",lower)
    print("PASS: fixed aperture finite algebra only.")
    import mpmath as mp
    mp.mp.dps=65
    for power in (1,24,64,100):
        lo=mp.log(2)
        hi=2*power*mp.log(10)-mp.log(4)
        g=lambda y: mp.log1p(-mp.exp(-y)/2)-mp.log1p(-mp.exp(-y))
        grid=sorted(set([lo,hi]+[v for v in (1,2,4,8,16,32,64,128,256) if lo<v<hi]))
        J=mp.log(2)*(hi-lo)+mp.quad(g,grid)
        value=-mp.mpf(363)*J/(1000*mp.pi**2)
        print("diagnostic",f"R=10^{power}",mp.nstr(value,28))


if __name__=="__main__":
    main()
