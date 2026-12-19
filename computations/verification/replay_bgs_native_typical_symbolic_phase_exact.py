"""Finite exact conditional rectangle and frozen-ratio checks."""
from fractions import Fraction as Q
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("conditional phase replay")


def action(u1,u2,s,t):
    # Area of the physical product-chart rectangle for ρ=1+u v/10.
    return (u2-u1)*(t-s)+(u2*u2-u1*u1)*(t*t-s*s)/40


def main():
    rectangles=0
    for k,j in product(range(1,11),repeat=2):
        u=Q(k,53)
        v=Q(j-2,41)
        st=Q(-1,11)
        ar=Q(5,17)
        step=Q(1,701)
        exact=action(u,v+step,st,ar)-action(u,v,st,ar)
        derivative=ar-st+v*(ar*ar-st*st)/20
        require(exact==step*derivative+(step*step)*(ar*ar-st*st)/40 and derivative>0)
        rectangles+=1
    freeze=0
    for b0,b1,b2,x0,x2 in product((0,1),repeat=5):
        d=(b0,b1,b2)
        z=(x0,b1,x2)
        fs=(lambda q:Q(q[0]*q[1]-q[2],71),
            lambda q:Q(q[1]*q[2]+q[0],95),
            lambda q:Q((-1)**sum(q),121))
        direct=Q(1)
        factored=Q(1)
        for f in fs:
            direct*=1+f(z)
            factored*=1+(f(z)-f(d))/(1+f(d))
        base=Q(1)
        for f in fs:
            base*=1+f(d)
        require(direct==base*factored)
        freeze+=1
    print(f"Exact derivative and quadratic area remainders: {rectangles}")
    print(f"Frozen-bit interaction normalization: {freeze}")


if __name__ == "__main__":
    main()
