"""Conservative exact replay of the finite void filter's constants.
The chronological unitary inequality and placement are analytical inputs.
"""
from fractions import Fraction as Q
def require(test):
    if not test:
        raise ArithmeticError("comb-void guard failed")

a,z=Q(56,1000),Q(128,1000)
# 3^(3/2) < 5.197; the divisor factor at exponent 110 < 1.0046.
require(Q(5197,1000)**2>27)
require(Q(10046,10000)**2>Q(223,221))
require(Q(10753,10**6)*Q(5197,1000)<a)
require(Q(4684,10**6)*27*Q(10046,10000)<z)
s7,rt,zr=Q(2646,1000),Q(708,1000),Q(379,1000)
require(s7**2>7 and rt**2>1/Q(2) and zr**2>Q(1,7)+Q(1,8192))
lower=1-(a*s7+z*rt)**2/2-10*a*z*zr-Q(10,7)*z*z*(Q(1,7)+Q(1,8192))
require(lower>Q(9409,10000))
sinc=1-(Q(22,7)/24)**2/6
q=Q(528,1000)
x=Q(314,100)*(q-Q(1,2))
sin_upper=1-x*x/2+x**4/24
rhs=1-Q(80,32)*(1-lower*sinc)
require(q+sin_upper/Q(314,100)<rhs)
e=sum(Q(5,2)**n/__import__('math').factorial(n) for n in range(13))
require(e>Q(1000,83))
print('PASS: ternary chronology >',float(lower),'then V>0.528; Haar/Sine <0.083')
