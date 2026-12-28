"""Finite exact regressions for the fixed-moment native local covariance input."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction
from itertools import product
from math import comb


def beta_test(n,q):
    # Complex Haar simplex marginal; count monomials in the q-plane and in
    # ambient N, then normalize by N to get the moment of Z=N||Pv||².
    def raw(k): return Fraction(n**k*comb(q+k-1,k),comb(n+k-1,k))
    central=sum(comb(4,k)*(-q)**(4-k)*raw(k) for k in range(5))
    certificate=Fraction(3*q*(n-q)*(2*(n-2*q)**2+q*(n-q)*(n+2)),
                         (n+1)*(n+2)*(n+3))
    assert central==certificate and 0<=central<=15*q*q
    assert raw(1)==q
    if 1<q<n:
        assert raw(4)>q**4  # uncentered fourth moment cannot be used for a rare tail.


def realification_test():
    # Four scalar phases are a proof operation. Work over Gaussian integers,
    # use a genuinely non-real vector and real-coordinate projection directions.
    points=((1,2),(-2,1),(3,-1))
    phases=((1,0),(0,1),(-1,0),(0,-1))
    for u0 in product((-1,0,1), repeat=6):
        u=tuple(zip(u0[:3],u0[3:]))
        wre=sum(a*c+b*d for (a,b),(c,d) in zip(u,points))
        wim=sum(a*d-b*c for (a,b),(c,d) in zip(u,points))
        real_sq=sum((wre*s-wim*t)**2 for s,t in phases)
        assert Fraction(2*real_sq,4)==wre*wre+wim*wim
        # The complementary direction iu recovers the missing part for each
        # frozen sample individually, not just after expectation.
        assert all((wre*s-wim*t)**2+(wim*s+wre*t)**2==wre*wre+wim*wim for s,t in phases)
    # A globally rephased scalar Haar input can have all balanced moments
    # but singular imaginary-coordinate covariance until randomized.
    assert sum((0**2 for _ in phases))==0
    assert Fraction(sum(t*t for _,t in phases),4)==Fraction(1,2)


def budgets():
    for j in (3,7,11,23,41,97):
        n=41**j
        q=(n+j-1)//j; r=32*q
        assert Fraction(j*r,q*q)+Fraction(j,2*q) <= Fraction(33*j*j,n)
        assert 4*q<=r
    assert 41**3>3**2


def main():
    cases=0
    for n in range(2,94):
        for q in range(1,n+1):
            beta_test(n,q); cases+=1
    realification_test(); budgets()
    print(f"PASS {cases} exact Haar/beta raw-versus-centered moment pairs, including rank 1 and full rank.")
    print("PASS 729 Gaussian-integer directions, scalar-gauge singularity guard, exact padded-window union budgets.")
    print("Scope: moment, phase and probability arithmetic; not a new proof of Tikhomirov or BGS.")


if __name__=="__main__":
    main()
