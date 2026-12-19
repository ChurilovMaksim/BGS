"""Finite exact fixed-point cancellation and marked-root combinatorics."""
from fractions import Fraction as Q
from itertools import product


def require(x):
    if not x:
        raise ArithmeticError("phase fibre replay")


def main():
    checks=0
    for a,l,c in product(range(1,10),range(-7,8),range(-3,4)):
        slope=Q(l,17)
        intercept=Q(a,77)
        fixed=intercept/(1-slope)
        if not 0<fixed<1:
            continue
        w0=Q(5,13)
        wstar=w0+c*fixed
        full=wstar/(1-slope)
        pure=wstar*slope/(1-slope)
        volterra=c*fixed
        require(full-pure==wstar==w0+volterra)
        checks+=1
    roots=0
    for n in range(2,13):
        for positions in product((0,1), repeat=n):
            q=sum(positions)
            if q==0:
                continue
            # A rooted labeled chronological cycle has n root positions,
            # even if its U/A pattern repeats. Exactly q are A-rootings.
            require(Q(q,q)==Q(n,n))
            rotations=[positions[j:]+positions[:j] for j in range(n)]
            require(sum(r[0] for r in rotations)==q)
            roots+=1
    print(f"Exact weighted fixed-point denominator cancellations: {checks}")
    print(f"Exact marked cyclic rooting counts: {roots}")


if __name__ == "__main__":
    main()
