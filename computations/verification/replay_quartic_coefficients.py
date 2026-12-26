"""TRACE-103. Exact rational comparison of two expansions through order 12.

Compare all limiting five-index terms with a single inverse-function residue.
Polynomial integration is exact. Assumes the supplied channel polynomials.
No finite field enumeration or proof of the five-index identity is attempted.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import factorial as fac
from fractions import Fraction as F
import sympy as sp

x = sp.Symbol("x")
v = (7 + 20*x)/12
a = (4 + 3*x + x**2)/4
b = (12 + 25*x + 19*x**2 + 4*x**3)/12


def grouped(h):
    total = 0
    count = 0
    for k in range(h//3+1):
        for j in range((h-3*k)//2+1):
            for s in range((h-3*k-2*j)//2+1):
                rest = h - 3*k - 2*j - 2*s
                for n in range(rest+1):
                    r = rest-n
                    ports = r+2*s+3*j+4*k
                    weight = F(fac(ports+2*n-1),fac(r)*fac(s)*fac(j)*fac(k)*fac(n)*fac(h-1))
                    total += weight * (-1)**n * v**s * (-a)**j * (-b)**k
                    count += 1
    return sp.Poly(total,x,domain=sp.QQ), count


def residue(h):
    # G = exp(w+vw²) P^(-h), P=1+w+a w²+b w³.
    # P G' = ((1+2vw)P-hP')G.
    p = [1,1,a,b]
    coeff = [sp.Integer(1)]
    for i in range(1,h+1):
        num = sum(p[j]*coeff[i-1-j] for j in range(min(4,i)))
        num += sum(2*v*p[j]*coeff[i-2-j] for j in range(min(4,i-1)))
        num -= sum((i-j+h*j)*p[j]*coeff[i-j] for j in range(1,min(3,i)+1))
        coeff.append(sp.expand(num/i))
    return sp.Poly(coeff[h],x,domain=sp.QQ)


if __name__ == "__main__":
    for h in range(1,13):
        poly, count = grouped(h)
        assert poly == residue(h)
        integral = sum(c/(i+1) for (i,),c in poly.terms())
        if h <= 5:
            assert integral == (0,0,-3,F(20893,864),-F(164887,2160))[h-1]
        print(h, count, integral)
