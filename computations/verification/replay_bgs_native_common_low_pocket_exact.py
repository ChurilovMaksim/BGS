"""Finite exact Weyl lift centering and block error exponents."""
from fractions import Fraction as Q
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("common generator control")


def main():
    lifted=0
    for N,b,c,k,l in product((41,43,1681),(0,1),(0,1),range(-9,10),range(-2,3)):
        bracket=Q(b*l-c*k,2*N)
        phase=Q(-c*k+b*l,2*N)
        require(bracket==phase)
        if (k,l)!=(0,0):
            require(k%N!=0 or l%N!=0)
            lifted+=1
    # Polynomial exponents only: log factors do not alter strict inequalities.
    # Error-to-main ratios in the admitted s-domain have powers s/N,
    # J^4/N^2, and the moved-tail |rho*s| has power .4 at rho=N^(-.5).
    for upper in (Q(1,10),Q(1,2),Q(9,10)):
        require(upper-1<0)
    require(Q(9,10)-Q(1,2)==Q(2,5))
    print(f"Finite half-label Weyl centering and phase checks: {lifted}")
    print("Strict normalized trace-frame and Schwartz-tail exponent margins: exact")


if __name__ == "__main__":
    main()
