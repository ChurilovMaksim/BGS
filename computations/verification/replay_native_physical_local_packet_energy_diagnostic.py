"""Finite exact arithmetic diagnostic for the co-local packet bound.

The small-torus tests concern the linear displacement map only.
They do not certify the physical Gibbs/coarea comparison or a signed sum.
"""
from collections import Counter
from fractions import Fraction


def require(cond, detail):
    if not cond:
        raise ArithmeticError(detail)


def periodic_images():
    points=0
    maps=0
    nonsingular=0
    for p in (7,11,13,17,19,23,29,31):
        a,b,c,d=1,0,0,1
        for r in range(1,13):
            a,b,c,d=((3*a-4*c)%p,(3*b-4*d)%p,(-2*a+3*c)%p,(-2*b+3*d)%p)
            require((a*d-b*c)%p==1,"symplectic lift")
            counts=Counter((((a-1)*x+b*y)%p,(c*x+(d-1)*y)%p)
                           for x in range(p) for y in range(p))
            require(len(set(counts.values()))==1,"fibers of a linear displacement")
            if ((a-1)*(d-1)-b*c)%p:
                require(len(counts)==p*p and counts[(0,0)]==1, "nonsingular displacement")
                nonsingular+=1
            maps+=1
            points+=p*p
    return points,maps,nonsingular


def sharp_geometric_sum():
    checked=0
    for h in range(2,5002):
        j=0
        while 5**j<h:
            j+=1
        exact_tail=Fraction(1,4*5**j)
        total=sum(min(Fraction(1,h),Fraction(1,5**r)) for r in range(1,j+1))+exact_tail
        require(total<=Fraction(4*j+1,4*h),"geometric lag clipping")
        checked+=1
    return checked


if __name__=="__main__":
    points,maps,nonsingular=periodic_images()
    print(f"PASS linear_torus_points={points} maps={maps} nonsingular={nonsingular} exact_lag_sums={sharp_geometric_sum()}")
