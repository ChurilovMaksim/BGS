"""Exact power margins and forced-path successor exposure ledger."""
from fractions import Fraction as Q
from itertools import product


def require(x):
    if not x:
        raise ArithmeticError("fine Euler selector replay")


def main():
    deg=Q(14,100)
    aperture=Q(39,100)
    contraction=Q(85,100)
    alpha=Q(1,2)
    require(deg+1-2*aperture-contraction<0)
    require(deg-alpha*(aperture+contraction/2)<0)
    for k in range(2,2049):
        require(k*deg+1-2*aperture-(k-1)*contraction<0)
        require(k*deg-alpha*(aperture+(k-1)*contraction)<0)
    require(Q(174,1000)/Q(9998,10000)<Q(1,3))
    states=0
    for base,new1,new2 in product(range(1,32),range(32),range(32)):
        if new1+new2>base:
            continue
        degree=Q(25)
        # The number of newly forced rows, not their number of uses,
        # determines the ratio between full and residual block weights.
        full=degree**base
        remaining=degree**(base-new1-new2)
        require(remaining/full==degree**(-(new1+new2)))
        states+=1
    print("Fine-degree physical/seam and total W6 remainder exponent margins: exact")
    print(f"Sequential forced-choice support charges: {states}")


if __name__ == "__main__":
    main()
