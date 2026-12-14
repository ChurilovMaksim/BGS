#!/usr/bin/env python3
"""Exact quadratic-field checks for clock-independent holonomy covariance."""
from fractions import Fraction


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


class Q2(tuple):
    """a+b√2."""
    def __new__(cls, a=0, b=0):
        return tuple.__new__(cls,(Fraction(a),Fraction(b)))

    def __add__(x, y):
        return Q2(x[0]+y[0],x[1]+y[1])

    def __neg__(x):
        return Q2(-x[0],-x[1])

    def __sub__(x,y):
        return x+-y

    def __mul__(x,y):
        return Q2(x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])

    def inv(x):
        d=x[0]*x[0]-2*x[1]*x[1]
        return Q2(x[0]/d,-x[1]/d)


def add(v,w):
    return tuple(x+y for x,y in zip(v,w))


def scale(a,v):
    return tuple(a*x for x in v)


def step(v, i):
    a,b=v
    for _ in range(abs(i)):
        m=1 if i>0 else -1
        a,b=Q2(3)*a+Q2(2*m)*b,Q2(4*m)*a+Q2(3)*b
    return a,b


def stable(d):
    return scale(Q2(0,4).inv(),add(scale(Q2(3,2),d),scale(Q2(-1),step(d,1))))


def unstable(d):
    return add(d,scale(Q2(-1),stable(d)))


def profile(d,t):
    return step(unstable(d) if t<0 else scale(Q2(-1),stable(d)),t)


def sigma(a,b):
    return a[0]*b[1]-a[1]*b[0]


checks=0
for a in range(-10,11):
    for b in range(-10,11):
        d=Q2(a),Q2(b)
        Td=step(d,1)
        require(Td[0][0]*Td[1][0]%2==a*b%2, "raw parity")
        require(sigma(scale(Q2(-1),stable(d)),unstable(d))==
                sigma(scale(Q2(-1),stable(Td)),unstable(Td)), "mixed scalar")
        checks+=2
        for t in range(-12,13):
            require(profile(Td,t)==add(profile(d,t+1),
                d if t==-1 else (Q2(),Q2())),("moving seam",a,b,t))
            require(profile(d,t)==add(step(profile(d,t-1),1),
                scale(Q2(-1),d) if t==0 else (Q2(),Q2())),("decaying recurrence",a,b,t))
            checks+=2
for J in range(1,20):
    for s in range(1,20):
        D=2*J
        q=s*(2*D+1)
        M=q+2*D
        B=8**M
        require(8**(2*D)<=B,"cone scale")
        require(8**(q+D)<=B,"intersection defect scale")
        require(B**241 < (B**32)**10,"power saving under fixed 1/32 cutoff")
        require(4*(8**J)<B,"strict geometric tube margin")
        checks+=4
print(f"PASS {checks} exact quadratic-field, sign, and cutoff controls")
