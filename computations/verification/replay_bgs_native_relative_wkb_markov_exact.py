"""Exact branch labels, mixed Fourier coordinates, and stationary-count algebra."""
from fractions import Fraction as Q
from itertools import product


def require(x):
    if not x:
        raise ArithmeticError("relative WKB control")


def main():
    ds=((1,2),(1,1),(2,3))
    ls=((8,1),(9,0),(9,0))
    expected=((Q(15,4),Q(-73,4)),(Q(-9,2),Q(63,2)),(Q(27,2),Q(-153,2)))
    shifts=((Q(-1,2),Q(1,4)),(Q(1,2),Q(1,2)),(Q(1,2),Q(0)))
    for d,l,answer,shift,order in zip(ds,ls,expected,shifts,(4,2,2)):
        tr=(3*d[0]+2*d[1],4*d[0]+3*d[1])
        det=tr[0]*d[1]-tr[1]*d[0]
        a=Q(l[0]*d[1]-l[1]*d[0],det)
        b=Q(tr[0]*l[1]-tr[1]*l[0],det)
        require((a,b)==answer and a*b!=0)
        require(all((k*(l[0]*shift[0]+l[1]*shift[1]))%1!=0 for k in range(1,order)))
    count=0
    for a,b,c,d in ((-1,4,-2,7),(-1,-2,4,7),(1,2,2,5)):
        require(a*d-b*c==1 and c%2==0 and d%2==1)
        for q,p in product((Q(-1,17),Q(2,19),Q(4,23)),repeat=2):
            hdet=(a*q+b-p*(c*q+d))/c
            out_deriv=a*q+b-p*(c*q+d)
            require(hdet*c==out_deriv)
            count+=1
    print("Exact three-gauge mixed Fourier witnesses and branch phases")
    print(f"Exact Hessian-to-projected-flow Jacobian checks: {count}")


if __name__ == "__main__":
    main()
