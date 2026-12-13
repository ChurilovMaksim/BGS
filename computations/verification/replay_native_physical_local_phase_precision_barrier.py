"""Finite exact arithmetic for the phase-precision construction.

This verifies Taylor-sign, tangent and cyclic-shift identities on
finite arithmetic inputs, not the physical tilted Wiener estimates.
"""
from fractions import Fraction


def require(cond, detail):
    if not cond:
        raise ArithmeticError(detail)


def add(z, t):
    return z[0] + t[0], z[1] + t[1]


def neg(z):
    return -z[0], -z[1]


def mul(z, t):
    return z[0]*t[0]-z[1]*t[1], z[0]*t[1]+z[1]*t[0]


def scale(s, z):
    return s*z[0], s*z[1]


def conj(z):
    return z[0], -z[1]


ROOTS = ((1,0),(0,1),(-1,0),(0,-1))


def confirm_taylor():
    tests = 0
    for m in (16, 36, 64, 100, 144, 196):
        q = int(m**0.5)
        require(q*q == m, "perfect square")
        rho = Fraction(1,m)
        for xr in range(-10,11):
            for xi in range(-10,11):
                a = (xr,xi)
                tangents = 0
                total = (0,0)
                for j,zeta in enumerate(ROOTS):
                    beta = scale(Fraction(1,q),zeta)
                    angle = 2*mul(a,conj(beta))[1]  # 2 rho / |beta|^2 = 2.
                    tangents += (m//4)*angle**2
                    total = add(total,scale(m//4,mul(beta,(0,angle))))
                    for k in range(-12,13):
                        got=scale(k*angle,mul(ROOTS[k*j%4],(0,Fraction(1,q))))
                        expect=scale(k*rho,add(mul(a,ROOTS[(k-1)*j%4]),
                                               neg(mul(conj(a),ROOTS[(k+1)*j%4]))))
                        require(got==expect, "positive and negative harmonic signs")
                        tests += 1
                require(total==a, "zero-mode shift tangent")
                require(tangents==2*(xr*xr+xi*xi), "sharp tangent floor")
    return tests


def confirm_orthogonality():
    # Compare exact residues rather than evaluate complex roots. If the
    # indices are equal modulo N there is only one residue; if they
    # differ, cyclic additive Fourier averages vanish by a full period.
    checks = 0
    for n in range(3,188,2):
        clocks=list(range((5*n+3)//4,7*n//4+1))
        require(len(set(m%n for m in clocks))==len(clocks), "no clock residues repeat")
        if not clocks:
            continue
        base=clocks[0]
        for m in clocks:
            counts=[0]*n
            for b in range(n):
                counts[((m-base)*b)%n]+=1
            g=__import__('math').gcd(m-base,n)
            require(counts==[g if i%g==0 else 0 for i in range(n)],
                    "full period in the additive subgroup")
            checks += 1
    return checks


if __name__=="__main__":
    print(f"PASS exact_tangent_harmonics={confirm_taylor()} exact_cyclic_shift_checks={confirm_orthogonality()}")
