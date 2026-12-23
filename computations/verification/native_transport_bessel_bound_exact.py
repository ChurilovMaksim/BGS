"""Exact scalar lower bound and Haar-power weight checks, not a native spectrum simulation."""
from fractions import Fraction as Q
def ck(x,label):
    if not x: raise ArithmeticError(label)
rho=Q(99,100)
j=rho/2-rho**3/16
ck(j==Q(6949701,16000000),'alternating Bessel lower bound')
L=16*j*j
ck(L>Q(30186,10000)>Q(8,3),'strict canonical separation')
a=Q(1,4)
integral_w=32*(a-4*a*a+Q(16,3)*a**3)
ck(integral_w==Q(8,3) and integral_w/2==Q(4,3),'full and even Haar-power weights')
for n in range(10):
    ck((rho/2)**2 < (n+1)*(n+2),'alternating Bessel monotone terms')
print('PASS: exact lower',L,'=',float(L),'and Haar-power weights')
