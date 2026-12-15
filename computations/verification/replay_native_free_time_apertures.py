#!/usr/bin/env python3
"""Finite geometry and scaling guards for the free-time AP companion lemmas.

Uses SymPy for the exact leaf-stair and conditional coordinate algebra.
No numerical orbit trajectories, Gibbs estimate, or trace limit are tested.
"""
from fractions import Fraction as F
import sympy as sp


def need(ok, scope):
    if not ok:
        raise ArithmeticError(scope)


def schedules():
    n=0
    for m in range(10,95):
        dates=range((7*m+24)//25,3*m//10+1)
        for k in dates:
            for l in dates:
                d3=m-k-l
                need(d3>max(k,l) and min(k,l)>0,("unique gap",m,k,l))
                for c in range(m):
                    b=(2*c+1)%m
                    a=b+c
                    forward=((a-b)%m,(a+k+l-(b+k))%m,(a+k-(b+m-l))%m)
                    need(forward==tuple((c+d)%m for d in (0,l,k+l)),("free clocks",m,k,l,c))
                    inverse=((b+m-l-(a+k))%m,(b+k-(a+k+l))%m,(b-(a+m))%m)
                    need(inverse==tuple((-c+d)%m for d in (-k-l,-l,0)),("inverse clocks",m,k,l,c))
                    sorted_translations=sorted(forward)
                    pairs=list(zip(sorted_translations,sorted_translations[1:]+[sorted_translations[0]+m],strict=True))
                    longest=[s%m for r,s in pairs if s-r==d3]
                    need(longest==[c],("recovered start",m,k,l,c))
                    n+=1
    return n


def leaf_algebra():
    u,v,s,t=sp.symbols("u v s t",real=True)
    x,y=sp.symbols("x y",real=True)
    cases=0
    for i in range(5):
        for j in range(5):
            def J(a,b):
                return a**(i+1)*b**(j+1)/((i+1)*(j+1))
            primitive=lambda at: at**(i+1)*y**j/(i+1)
            actual=sp.integrate(primitive(u),(y,0,s))+sp.integrate(primitive(v),(y,s,t))
            need(sp.expand(actual-J(u,s)+J(v,s)-J(v,t))==0,
                 ("leaf area on monomial density",i,j))
            cases+=1
    Ab,Bb,Ac,Bc,dVs=sp.symbols("A_b B_b A_c B_c rho_vs", positive=True)
    factor=sp.sqrt(Ab*Bb*Ac*Bc)**-1*sp.sqrt(dVs)*(Ab*Bb*Ac*Bc)
    need(sp.simplify(factor-sp.sqrt((Ab*Bb)*(Ac*Bc)*dVs))==0,"half-density")
    D,J=sp.symbols("D J", positive=True)
    p=sp.Function("Dprime")(D,J)
    determinant=sp.Matrix([p,J/p]).jacobian([D,J]).det()
    need(sp.simplify(determinant-sp.diff(p,D)/p)==0,"positive coordinate Jacobian")
    return cases


def tent_moment(k):
    if k%2:
        return F(0)
    return 32*(F(1,4)**(k+1)/F(k+1)-8*F(1,4)**(k+2)/F(k+2)
               +16*F(1,4)**(k+3)/F(k+3))


def main():
    clocks=schedules()
    areas=leaf_algebra()
    m0,m2,m4=map(tent_moment,(0,2,4))
    m4shift=F(3,2)**4*m0+6*F(3,2)**2*m2+m4
    C=F(2,50**2)*m4shift
    need((m4,m4shift,C)==(F(1,3360),F(46117,3360),F(46117,4200000)),"fourth tent moment")
    need(C*F(2,100)==F(46117,210000000),"logarithmic coefficient")
    R=F(1,100)
    delta=R-F(1,2)
    need(1+R*(4-2*64)==F(-24,100),"integration by parts rate")
    need(R*4+delta/2==F(-41,200),"smooth scalar rate")
    need(1+R*4==F(26,25),"positive mass rate")
    need((1+R*(4+F(5,2))-F(1,4),1+R*(2+F(5,2))-F(1,4),
          1+R*F(5,2)-F(1,4))==(F(163,200),F(159,200),F(31,40)),
         "hard physical transfer rates")
    print("free clock, inverse, and cyclic start cases",clocks)
    print("leaf-area monomial cases",areas)
    print("exact three-seam half-density and coordinate Jacobian")
    print("fourth tent moment and free mass multiplier",m4shift,C)
    print("exact smooth and hard transfer rate exponents")
    need(4*F(1,100)==F(1,25),"stable core phase bound")
    need(F(2,16)==F(1,8),"stable large collar horizontal bound")
    print("exact stable nested aperture phase and cone factors")
    print("PASS: finite geometry and algebra only; no signed orbit asymptotic test.")
    import mpmath as mp
    mp.mp.dps=50
    two=2*mp.mpf(C.numerator)/C.denominator*mp.log(2)/mp.pi
    c=mp.mpf(46117)/210000000*mp.log(2)/mp.pi**2
    print("diagnostic positive two-gate coefficient",mp.nstr(two,20))
    print("diagnostic logarithmic coefficient",mp.nstr(c,20))
    M=mp.mpf(1)/100
    stable=mp.quad(lambda x: mp.sin(2*mp.pi*M*x)/x,[1,2])
    mass=mp.mpf(C.numerator)/C.denominator*(stable/mp.pi)**2
    print("diagnostic double-resonant stable-core coefficient",mp.nstr(mass,20))


if __name__=="__main__":
    main()
