"""Exact finite winding, Taylor and cyclic lift-index controls."""
from fractions import Fraction as Q
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("relative deck clock control")


def main():
    pi_upper=Q(22,7)
    tau=Q(1,10**80)
    require(324*pi_upper<1100)
    q=1100*tau
    require(36*pi_upper*q/(1-q)**2<130000*tau)
    cases=0
    for N in range(7,129,2):
        for d,u in (((1,2),(0,-1)),((1,1),(1,0)),((2,3),(1,1))):
            require(u[0]*d[1]-u[1]*d[0]==1)
            for x,y in product(range(-3,4),repeat=2):
                new=(d[0]+2*x+2*y,d[1]+4*x+2*y)
                require(tuple(k%2 for k in d)==tuple(k%2 for k in new))
            # Deliberately non-clock ordered periodic lifts: verify the trace
            # counts the cyclic index offset even with arbitrary gaps.
            raw=tuple(Q(j*j,2*N*N) for j in range(N))
            def theta(j):
                winding,r=divmod(j,N)
                return winding+raw[r]
            for k in range(-4,5):
                require(sum(theta(j+k)-theta(j) for j in range(N))==k)
                cases+=1
    print(f"Exact winding signs, gauge parity and closing-gap lift advances: {cases}")
    print("Uniform Weyl Taylor and relative commutator constants: exact rational checks")


if __name__ == "__main__":
    main()
