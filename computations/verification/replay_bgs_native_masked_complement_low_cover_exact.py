"""Finite exact factorial induction and cover mask lift normalization checks."""
from fractions import Fraction as F
from math import factorial as fac

def need(ok):
    if not ok: raise ArithmeticError("Gevrey carry or cover-lift check")
n=0
for j in range(50):
    for k in range(40):
        top=j+k+1
        z=F(0)
        for b in range(j+2):
            numerator=fac(j+1)//fac(j+1-b)
            den=fac(top)//fac(top-b)
            term=F(numerator,den**2)
            need(term<=F(1,fac(b)))
            z+=term
        need(z<3)
        n+=1
# Exact scalar transfer normalization under sums of all four deck lifts.
matrix=[[F(2,3),F(1,3)],[F(1,7),F(6,7)]]
def extended(j,k):
    return matrix[j%2][k%2]*F(1+((k//2-j//2)%4),10)
for j in range(8):
    for y in range(2):
        need(sum(extended(j,y+2*s) for s in range(4))==matrix[j%2][y])
for trace in ((0,0,1),(0,1,1),(1,0,1)):
    x,y,z=trace
    key=F(0)
    for i in range(4):
        for j in range(4):
            for k in range(4):
                for r in range(4):
                    X=x+2*i;Y=y+2*j;Z=z+2*k
                    level=((i+r)%4)
                    key+=extended(Y,X)*extended(Z,Y)*extended(x+2*level,Z)/4
    need(key==matrix[y][x]*matrix[z][y]*matrix[x][z])
print(f'exact factorial ratios {n}; finite arbitrary-word four-lift normalization passed')
