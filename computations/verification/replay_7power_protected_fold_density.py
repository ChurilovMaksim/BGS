"""Exact replay: deeper 7-adic discriminant zeros and sharp folded threshold."""
from fractions import Fraction as Q
from math import factorial

def req(b):
    if not b:
        raise ArithmeticError("protected Haar threshold")

def arctan_inv(b, n):
    return sum(Q((-1)**j, (2*j+1)*b**(2*j+1)) for j in range(n))

p_lo = 16*arctan_inv(5, 28)-4*arctan_inv(239, 13)
p_hi = 16*arctan_inv(5, 29)-4*arctan_inv(239, 12)
req(Q('3.14159265358979323846264338327950') < p_lo < p_hi < Q('3.14159265358979323846264338327951'))
P=[Q(1),Q(4,7)]
for r in range(2, 6):
    P.append(Q(3,7)+P[r-2]/49)
for l in range(2, 8):
    M=7**l
    d=next(x for x in range(3,M,7) if x*x%M==2)
    S={x*x%M for x in range(M)}
    req(Q(len({x%(M//49) for x in S}),M//49)==P[l-2])
    hits=[0]*3
    for c in range(4,M,7):
        found=tuple(i for i,q in enumerate((1,8,6)) if (2*q*q+8*d*c)%M in S)
        req(len(found)<=1)
        if found: hits[found[0]]+=1
    req(all(Q(h,7**(l-1))==P[l-2]/7 for h in hits))
req(Q(7,16)==Q(3,7)+Q(7,16)/49)
req(Q(39,392)==Q(6,49)*(1-Q(3,7)*Q(7,16)))

def D_rational(a, pi, order):
    x=a*pi
    return 2*a*sum(Q((-1)**(j+1), factorial(2*j+1))*x**(2*j) for j in range(1,order+1))

for a, d0, d1, rms0, rms1 in [(Q(24,343),'.00112429563059','.00112429563060','.12675984532679','.12675984532680'),(Q(39,392),'.00322398134604','.00322398134605','.18001429342449','.18001429342450')]:
    lo,hi=D_rational(a,p_lo,8),D_rational(a,p_hi,9)
    req(Q(d0)<lo<hi<Q(d1))
    req(Q(rms0)**2<lo/a<hi/a<Q(rms1)**2)
print("PASS: disjoint discriminant classes mod 7^2 through 7^7; folded displacement at both rank fractions")
