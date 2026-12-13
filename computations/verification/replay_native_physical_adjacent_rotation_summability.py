"""Finite exact arithmetic checks for the adjacent rotation cap.

The lifted sheets checked here are the bare linear sheets; this does not
replace the fixed-kick analytic amplitude, Egorov and area argument.
"""
from fractions import Fraction as Q
from itertools import product


def require(cond, label):
    if not cond:
        raise ArithmeticError(label)


def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def sub(a,b):
    return a[0]-b[0],a[1]-b[1]


def mul(s,x):
    return s*x[0],s*x[1]


def L(x):
    return 3*x[0]-4*x[1],-2*x[0]+3*x[1]


def T(x):
    return 3*x[0]+2*x[1],4*x[0]+3*x[1]


def J(x):
    return x[1],-x[0]


def bare_sheets():
    checks=0
    for n in (3,5,7,9,13):
        values=range(-(n-1)//2,(n-1)//2+1)
        for k,l in product(values,repeat=2):
            s1,s2=Q(k,n),Q(l,n)
            for b,d in product(range(4),range(-3,4)):
                out=-s1-d-(s2+b)/2
                q=out+s2+b
                pin=(3*q-out)/4
                pout=(-3*out+q)/4
                require(pout==pin+s1+d and L((q,pin))==(out,pout),"stationary chord")
                x=(out+s2/2,pin+s1/2)
                p=(-s1,-s2)
                yp=add(x,mul(Q(1,2),J(p)))
                ym=sub(x,mul(Q(1,2),J(p)))
                c=sub((0,d),L((b,0)))
                require(L(ym)==add(yp,c),"lifted chord and integer shift")
                for _ in range(5):
                    require(sub(yp,ym)==sub(sub(L(ym),ym),c),"double endpoint evolution")
                    yp,ym,c=L(yp),L(ym),L(c)
                    checks+=1
    return checks


def phase_space_signs():
    checks=0
    for a0,a1,b0,b1 in product(range(-4,5),repeat=4):
        a,b=(a0,a1),(b0,b1)
        pd=sub(a,b)
        xd=mul(Q(-1,2),J(add(a,b)))
        require(add(xd,mul(Q(1,2),J(pd)))==mul(-1,J(b)),"plus endpoint kick sign")
        require(sub(xd,mul(Q(1,2),J(pd)))==mul(-1,J(a)),"minus endpoint kick sign")
        require(J(T(a))==L(J(a)),"endpoint transport")
        checks+=1
    return checks


if __name__=="__main__":
    print(f"PASS lifted_bare_endpoint_steps={bare_sheets()} exact_endpoint_signs={phase_space_signs()}")
