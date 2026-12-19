"""Finite exact winding-colour Walsh algebra."""
from itertools import product
def need(test):
    if not test: raise ArithmeticError("Walsh Gram")
def chi(k,a):return (-1)**((k&a).bit_count())
n=0
for t in range(256):
    z=[(i*i+t*i+1,(i+2)*(3+t%7)-i) for i in range(4)]
    T=[(sum(chi(k,i)*z[i][0] for i in range(4)),sum(chi(k,i)*z[i][1] for i in range(4))) for k in range(4)]
    a=[p*p+q*q for p,q in T]
    for k in range(4):
        b=sum(z[i][0]*z[i^k][0]+z[i][1]*z[i^k][1] for i in range(4))
        need(4*b==sum(chi(k,i)*a[i] for i in range(4)))
        n+=1
    need(sum(a)%4==0)
    need(sum(sum(z[i][0]*z[i^k][0]+z[i][1]*z[i^k][1] for i in range(4)) for k in (1,2,3))==a[0]-sum(a)//4)
print(f'exact four-fibre Walsh/difference-colour checks: {n}')
