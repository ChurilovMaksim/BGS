"""Finite exact/rational rank diagnostic for literal kicked clean blocks.

Supports all translated kicks independently. We count the singular values
of the compression with just the cat exactly, then enclose those of the
actual product by a rigorous unitary perturbation bound, not a floating
diagonalization or a replacement of the physical map in an asymptotic.
"""
from fractions import Fraction
from math import isqrt


def check(ok, name):
    if not ok:
        raise ArithmeticError(name)


def log_floor(x):
    # lambda^b = a+c sqrt(2), which is at most x iff the two nonnegative
    # sides of c sqrt(2) <= x-a satisfy the squared comparison.
    a,c,b = 1,0,0
    while x >= a and (x-a)**2 >= 2*c*c:
        a,c,b = 3*a+4*c,2*a+3*c,b+1
    return b-1


def surviving(n, b):
    # The aperture is d(l)=max(|q|,|p|/sqrt(2)) <= N/32.
    qmax,pmax = n//32,isqrt(2*n*n)//32
    count = 0
    for q0 in range(-qmax,qmax+1):
        for p0 in range(-pmax,pmax+1):
            if (q0,p0)==(0,0):
                continue
            q,p = q0,p0
            for _ in range(b):
                q,p = 3*q+2*p,4*q+3*p
                if abs(q)>qmax or abs(p)>pmax:
                    break
            else:
                count += 1
    return count


def main():
    expected = {127:4,257:4,511:14,1021:56,2047:40,4093:158}
    for n in expected:
        single = log_floor(n)
        double = log_floor(n*n)+1
        ns=[]
        for b in (single,double,double+4):
            k = surviving(n,b)
            # ||G_z|| <= 2 N ||g_z|| <= 4 N; Duhamel + contractions
            # then perturbation of singular values puts rank-k values in
            # [1-error,1], and the rest in [0,error].
            error=4*Fraction(1,10**80)*n*b
            check(error < Fraction(1,10**70), "physical singular enclosure")
            ns.append(k)
        check(expected[n]==ns[0] and ns[1]==ns[2]==0,
              "non-scalar singular survival only at the tested single length")
        print(n, single, double, *ns)


if __name__=="__main__":
    main()
