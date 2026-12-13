"""Finite exact matrix-chart support and p-adic saddle exclusions."""
from fractions import Fraction as Q
from native_7power_twirl_curvature import G
def req(b):
    if not b:
        raise ArithmeticError
def chart(a,b,d,m):
    return (a+d*b)%m,((-a+d*b)*pow(2*d,-1,m))%m
supported={(0,q) for q in (1,8,-6,-1,-8,6)}
hit=set()
checks=0
for w in G:
    if w==(0,7) or w==(0,-7):
        a,b=chart(0,w[1]//7,3,7)
        req(not any((b*x*x-4*a)%7==0 for x in range(1,7)))
        checks+=1
        continue
    a,b=chart(*w,3,7)
    req(a and b)
    if any((x+a)%7 and (b*x*(x+a)-4*a)%7==0 for x in range(1,7)):
        hit.add(w)
    a,b=chart(*w,10,49)
    for c in (25,32,39,46):
        req(not any(x%7 and (x+a)%7 and (b*x*(x+a)-c*a)%49==0 for x in range(1,49)))
        checks+=1
req(hit==supported)
req({q:tuple(c for c in range(4,49,7) if (2*q*q+80*c)%49==0)
     for q in (1,8,-6)}=={1:(11,),8:(18,),-6:(4,)})
req((29*Q(24,343)-1)/28==Q(353,9604)>Q(1,28))
print('exact full-symbol stationarity exclusions',checks)
