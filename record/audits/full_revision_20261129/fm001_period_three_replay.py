"""Exact rational checks of the FM-001 fixed-point derivatives and period-three enclosures."""

if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from math import factorial
from functools import lru_cache

def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def sub(x,y):return add(x,neg(y))
def mul(x,y):
    z=[u*v for u in x for v in y]
    return min(z),max(z)
def scale(x,k):return mul(x,(k,k))
def atan(q,m=90):
    s=sum((-1)**j*F(1,(2*j+1)*q**(2*j+1)) for j in range(m))
    t=s+(-1)**m*F(1,(2*m+1)*q**(2*m+1))
    return min(s,t),max(s,t)
m_pi=sub(scale(atan(5),16),scale(atan(239),4))
p=(F('3.14159265358979323846'),F('3.14159265358979323847'))
assert p[0]<=m_pi[0] and m_pi[1]<=p[1]
@lru_cache(None)
def trig(n,sine):
    n=(n+3)%7-3
    x=scale(p,F(2*n,7))
    s=(F(0),F(0))
    last=41 if sine else 40
    for k in range(sine,last+1,2):
        powers=tuple(u**k for u in x)
        a=min(powers),max(powers)
        s=add(s,scale(a,F((-1)**((k-sine)//2),factorial(k))))
    e=F(4**(last+1),factorial(last+1))
    return add(s,(-e,e))

R={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
M={}
for k in range(-9,10):
 for l in (-1,0,1):
    r=R.get(k,0)
    if l==0:
        v=(2000*(abs(k)==7)+100*r-400*(k==0),-5*(R.get(k-1,0)-R.get(k+1,0)))
    else:
        e=(-1)**(k%2)
        v=(-3*r*e,-4*l*r*e)
    if v!=(0,0):M[k,l]=v

P=[(0,0),(0,1),(1,0),(1,1)]
for (x,y), b in zip(P,map(F,['-19606/125','-19594/125','24306/125','24894/125'])):
    assert sum(l*r*(-1)**((k*x+l*y)%2) for (k,l),(r,i) in M.items())==0
    assert sum(l*i*(-1)**((k*x+l*y)%2) for (k,l),(r,i) in M.items())==0
    assert sum(k*i*(-1)**((k*x+l*y)%2) for (k,l),(r,i) in M.items())==0
    assert F(-sum(k*k*r*(-1)**((k*x+l*y)%2) for (k,l),(r,i) in M.items()),1000)==b
    assert sum(l*l*r*(-1)**((k*x+l*y)%2) for (k,l),(r,i) in M.items())==0
    assert sum(k*l*r*(-1)**((k*x+l*y)%2) for (k,l),(r,i) in M.items())==0
O=[(1,2),(4,1),(2,4)]
assert [((3*x+4*y)%7,(2*x+3*y)%7) for x,y in O]==O[1:]+O[:1]
def coeff(sx,sy):
    acc=(F(0),F(0))
    for x,y in O:
        for (k,l),(r,i) in M.items():
            n=sx*k*x+sy*l*y
            val=sub(scale(trig(n,0),r),scale(trig(n,1),i))
            acc=add(acc,scale(val,F(140*k*k-70*l*l,1000)))
    return acc
h=coeff(1,1)
for (sx,sy),(l,u) in zip([(-1,-1),(1,-1),(-1,1)],[('-520.048877703','-520.048877702'),('568.942361931','568.942361932'),('-1088.991239635','-1088.991239634')]):
    z=sub(h,coeff(sx,sy))
    assert F(l)<=z[0]<=z[1]<=F(u),(sx,sy,float(z[0]),float(z[1]))
    print(sx,sy,float(z[0]),float(z[1]))
print('FM-001 fixed-point Hessians and displayed period-three enclosures passed')
