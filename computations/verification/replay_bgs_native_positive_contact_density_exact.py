"""Finite exact cone and coupled-Hessian checks for the fixed-time composition."""
from fractions import Fraction as Q
from math import gcd, prod


def require(ok):
    if not ok:
        raise ArithmeticError("positive contact density control")


def verify_cone(A,lo,hi):
    a,b,c,d=A
    vals=[]
    for s in (lo,hi):
        u=a+b*s
        require(u>=4)
        vals.append((c+d*s)/u)
    require(lo<min(vals) and max(vals)<hi)


def main():
    forward=(((-1,4,-2,7),Q(14,10),Q(21,10)),
             ((-1,2,-4,7),Q(3),Q(4)),
             ((1,2,2,5),Q(2),Q(3)))
    backward=(((7,-4,2,-1),Q(15,100),Q(45,100)),
              ((7,-2,4,-1),Q(35,100),Q(75,100)),
              ((5,2,2,1),Q(3,10),Q(7,10)))
    for A,lo,hi in (*forward,*backward):
        verify_cone(A,lo,hi)
    require(all(gcd(a,b)==1 for a,b in ((-13,-15),(-7,-8),(-19,-22))))
    tests=0
    saw_zero=False
    for n in range(2,32):
        for j in range(8):
            a=[(i*i+3*j)%7-3 for i in range(n)]
            a[0]=0
            b=[(i+j)%5+1 for i in range(n-1)]
            d0,d1=1,a[0]
            for i in range(1,n):
                d0,d1=d1,a[i]*d1-b[i-1]**2*d0
            v=[Q(1),-Q(a[0],b[0])]
            for i in range(1,n-1):
                v.append(-(b[i-1]*v[i-1]+a[i]*v[i])/b[i])
            h=b[-1]*v[-2]+a[-1]*v[-1]
            require(d1==(-1)**(n-1)*prod(b)*h)
            saw_zero|=any(x==0 for x in v[1:-1])
            tests+=1
    require(saw_zero)
    print(f"Six rational cones, three primitive branch witnesses, {tests} exact coupled Hessians")
    print("Continuant identity checked even when an intermediate derivative vanishes")


if __name__=="__main__":
    main()
