"""Exact parity checks and floating diagnostics for periodized Gaussian Weyls.

No asymptotic transversality, Gaussian tails or operator bound is proved here.
The analytical periodization formula separately controls the infinite tails.
"""
from cmath import exp as cexp
from itertools import product
from math import cos, exp, pi, sin, sqrt

parity = 0
for a, b, c, d in product((0, 1), repeat=4):
    if (a*d-b*c) % 2 != 1:
        continue
    for x, y in product((0, 1), repeat=2):
        x1, y1 = a*x+b*y, c*x+d*y
        if (x1*y1-x*y-a*c*x-b*d*y) % 2:
            raise ArithmeticError("quadratic parity recentering")
        parity += 1

count, maxerr, imerr, sign_effect, norm_shift = 0, 0., 0., 0., 0.
for n in (3, 5, 9, 17, 31, 53):
    for angle in (0., .19, .37, .71, 1.03, 1.41):
        c, s = cos(angle), sin(angle)
        for sigma in (1., sqrt(n), .95*n):
            xx = (c*c/sigma+s*s*sigma)/(4*pi*n)
            xy = c*s*(1/sigma-sigma)/(4*pi*n)
            yy = (s*s/sigma+c*c*sigma)/(4*pi*n)
            alpha, beta = 1/(4*pi*xx), -n*xy/xx
            norm = (2*alpha)**.25
            rows = [
                sum(norm*cexp(-pi*complex(alpha, beta)*(j/n+l)**2)
                    for l in range(-9, 10))
                for j in range(n)
            ]
            norm_shift = max(norm_shift, abs(sum(abs(x)**2 for x in rows)/n-1))
            for a, b in product(range(-(n//4), n//4+1), repeat=2):
                direct = sum(
                    x.conjugate()*cexp(2j*pi*a*(j+b/2)/n)*rows[(j+b) % n]
                    for j, x in enumerate(rows)
                )/n
                rhs, unsigned = 0., 0.
                for u, k in product(range(-7, 8), repeat=2):
                    x, y = a-k*n, b+u*n
                    value = exp(-2*pi*pi*(xx*x*x+2*xy*x*y+yy*y*y))
                    unsigned += value
                    rhs += -value if (a*u+k*b+k*u*n) % 2 else value
                err = abs(direct-rhs)
                if err > 3e-12:
                    raise ArithmeticError((n, angle, sigma, a, b, err))
                maxerr = max(maxerr, err)
                imerr = max(imerr, abs(direct.imag))
                sign_effect = max(sign_effect, abs(rhs-unsigned))
                count += 1
if sign_effect < .1 or norm_shift < .1:
    raise ArithmeticError("signed aliases or normalization not actively exercised")
print(f"{parity} exact mod-two controls; {count} Gaussian diagnostics; "
      f"max error {maxerr:.3g}, imaginary residual {imerr:.3g}, "
      f"sign effect {sign_effect:.3g}, raw norm shift {norm_shift:.3g}")
