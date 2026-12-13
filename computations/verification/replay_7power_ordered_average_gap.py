"""Exact rational enclosure for the phase-optimized ordered/averaged gap."""
from fractions import Fraction as Q

def req(condition):
    if not condition:
        raise ArithmeticError("ordered/averaged gap enclosure")

a, b = Q(39,392), Q(9,392)
q = b/a
req(q == Q(3,13))
coefficient = Q(1)
partial = Q(1)
for k in range(1,14):
    coefficient *= (Q(1,2)-k+1)/k
    term = coefficient**2*q**(2*k)
    partial += term
hi = a*(partial+term*q**2/(1-q**2))
lo = a*partial
req(Q('.20799108989983')**2 < 2*(a+b-hi))
req(2*(a+b-lo) < Q('.20799108989985')**2)
from math import factorial
def sine(x,n):
    return sum(Q((-1)**j, factorial(2*j+1))*x**(2*j+1) for j in range(n))
def cosine(x,n):
    return sum(Q((-1)**j, factorial(2*j))*x**(2*j) for j in range(n))
def atan_inv(b,n):
    return sum(Q((-1)**j, (2*j+1)*b**(2*j+1)) for j in range(n))
pi_lo=16*atan_inv(5,28)-4*atan_inv(239,13)
pi_hi=16*atan_inv(5,29)-4*atan_inv(239,12)
alpha_lo,alpha_hi=Q('.96544000077687'),Q('.96544000077689')
req(pi_lo*cosine(alpha_lo,12)-alpha_lo-sine(alpha_lo,13)>0)
req(pi_hi*cosine(alpha_hi,13)-alpha_hi-sine(alpha_hi,12)<0)
req(Q('.92838018177618')<2*sine(alpha_lo/2,12))
req(2*sine(alpha_hi/2,13)<Q('.92838018177621'))
print("PASS: normalized HS .20799108989983--.20799108989985; operator norm .92838018177618--.92838018177621")
