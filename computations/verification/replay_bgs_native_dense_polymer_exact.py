"""Finite exact touched-bit expansion and full-support error control."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def require(condition):
    if not condition:
        raise ArithmeticError("dense-polymer replay")


def main():
    checks = 0
    eps = Q(1, 23)
    for r in range(2, 8):
        ks = tuple(-1+eps+Q(j,1000) for j in range(r))
        local = (
            ((0,1), lambda bits: Q((2*bits[0]-1)*bits[1], 300)),
            ((r-2,r-1), lambda bits: Q((bits[0]-bits[1]), 400)),
            (tuple(range(r)), lambda bits: Q((-1)**sum(bits), 90000)),
        )
        configurations = tuple(product((0,1),repeat=r))
        kprod = {b:prod(ks[j] for j in range(r) if b[j]) for b in configurations}
        weighted = [max(abs(fun(tuple(x))) for x in product((0,1),repeat=len(s))) for s,fun in local]
        lhs = sum(kprod[b]*prod(1+f(tuple(b[j] for j in s)) for s,f in local) for b in configurations)
        rhs = 0
        for on in product((0,1),repeat=len(local)):
            active=[(s,f) for flag,(s,f) in zip(on,local) if flag]
            touched=sorted(set().union(*(s for s,_ in active))) if active else []
            coeff=sum(prod(ks[j] for j in touched if bits[j])*
                      prod(f(tuple(bits[j] for j in s)) for s,f in active)
                      for vals in product((0,1),repeat=len(touched))
                      for bits in [dict(zip(touched,vals))])
            rhs += coeff*prod(1+ks[j] for j in range(r) if j not in touched)
            checks += 1
        require(lhs == rhs)
        cap=max(abs(1+k) for k in ks)
        require(abs(lhs)<=cap**r*prod(1+w*(Q(3)/cap)**len(s) for w,(s,_) in zip(weighted,local)))
        delta=Q(1,1000)
        exact=sum((-1+eps)**sum(b)*(1+delta*(-1)**sum(b)) for b in configurations)
        require(exact==eps**r+delta*(2-eps)**r)
    print(f"Exact local-support cube expansions and bounds: {checks}")
    print("All-bits error stress: epsilon^r + delta (2-epsilon)^r")


if __name__ == "__main__":
    main()
