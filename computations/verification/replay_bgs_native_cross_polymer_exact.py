"""Finite exact unimodular pilot windings and Hall capacity inequalities."""
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("cross-colour pilot control")


def main():
    a,b,c,d=1,0,0,1
    w_checks=0
    for _ in range(101):
        require(a*d-b*c==1)
        for w in ((1,0),(0,1),(1,1),(2,-1),(3,-2),(1,-1)):
            k=(-w[0],-w[1])
            r,s=d*k[0]-b*k[1],-c*k[0]+a*k[1]
            require((a*r+b*s,c*r+d*s)==k)
            # Terminal small-chord sum is -K; reversing the rotation
            # negates it, which has the same parity in the double cover.
            require(tuple((-x)%2 for x in k)==tuple(x%2 for x in w))
            w_checks+=1
        a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
    hall=0
    for cap,e,side in product(range(2,65),range(1,33),range(1,17)):
        if cap>2*e:
            require(side*(cap-e)>e)
            hall+=1
    print(f"Unimodular short-rotation winding checks: {w_checks}")
    print(f"Hall boundary surplus after perturbed labels: {hall}")


if __name__ == "__main__":
    main()
