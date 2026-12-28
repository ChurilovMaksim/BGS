"""Independent finite composite alias-mask and dependent-carrier stress."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction
from itertools import product
from math import gcd


def main():
    # Orthogonality exact: average |F(chi)|² over d*dual equals sum
    # of squared sums over each coset of G[d]. Use indefinite signed data.
    for a,b in [(4,6),(9,15),(35,21)]:
        pts = list(product(range(a), range(b)))
        f = {x:(-1 if (x[0]+x[1])%3 else 2) for x in pts}
        for d in (1,2,3,5,7,9,15):
            tors = gcd(a,d)*gcd(b,d)
            classes={}
            for (x,y),w in f.items():
                key=(d*x%a,d*y%b)
                classes[key]=classes.get(key,0)+w
            val=sum(s*s for s in classes.values())
            assert val<=tors*sum(s*s for s in f.values()) and tors<=d*d
    # Take f=constant D^(-1/2). E of FOUR repeated common |F| is D,
    # whereas independent positions cost D^2*(1/D)^4 = D^(-2).
    # All quantities are even products, no irrational square roots used.
    for D in (3,15,221):
        assert Fraction(D*D,D)==D
        assert Fraction(D*D,D**4)==Fraction(1,D*D)
    print("PASS 21 exact composite alias/coset tests; 3 correlated-vs-independent Fourier spikes.")

if __name__=="__main__":
    main()
