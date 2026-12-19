"""Finite exact q-deck recurrence, resonant Fourier index and Pell-menu controls."""
from itertools import product
from fractions import Fraction as F
from math import gcd

def need(ok):
    if not ok:
        raise ArithmeticError("q-deck/menu replay")

states=0
for a,b,c in product(range(4),repeat=3):
    if (a-6*b+c)%4:
        continue
    d=(a-3*b)%4
    nxt=(b-3*c)%4
    need(nxt==(3*d)%4)
    if d==0:
        need((3*a-b)%4==0)
    states+=1
need(states==16)
# Exact Fourier pullback and main-mode lower coefficient estimate.
n=(7,1)
L_invT=((3,2),(4,3))
p=tuple(sum(row[j]*n[j] for j in (0,1)) for row in L_invT)
need(p==(23,31))
need(F(314,100)*F(1414,1000)/32>F(138,1000))
# Odd convergent denominator in the hole-menu scale and exact approximation error.
a,b=1,1
while not (10**9<=b<=9*10**9 and b%2==1):
    a,b=a+2*b,a+b
    need(b<=9*10**9)
need(abs(a*a-2*b*b)==1)
need(gcd(a,b)==gcd(2*a,b)==1)
# Norm bounds for net and product weighting on this exact denominator.
need(F(3,b)<F(1,10**7)/10)
need(F(1,10**32)<F(1,2*b*b))
print(f'exact modulo-4 deck states: {states}; odd Pell menu approximation {a}/{b}')
