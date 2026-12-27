if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt
from itertools import product
T=[(1,0),(0,1),(2,0),(0,2),(4,0)]
T+= [(-a,-b) for a,b in T]
def mul(a,b):return(a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def neg(a):return(-a[0],-a[1])
def sign(a):
    x,y=a
    if x==0:return (y>0)-(y<0)
    if y==0:return (x>0)-(x<0)
    if (x>0)==(y>0):return 1 if x>0 else -1
    if x*x>2*y*y:return 1 if x>0 else -1
    return 1 if y>0 else -1
def ab(a):return a if sign(a)>=0 else neg(a)
def power(a,n):
    r=(1,0)
    for _ in range(n):r=mul(r,a)
    return r
eps=(1,1); inv=(-1,1); cm=(3,-2)
v=[];N=0
for t,b,s in product(T,T,range(3)):
    if not s and t==b:continue
    d=ab(sub(t,mul(b,power(inv,s))))
    assert sign(sub(d,cm))>=0
    if d==cm:v.append((t,b,s))
    N+=1
assert v
# for s>=3, |β-β'eps^-s|>=1−4eps^-3 > cmin.
assert sign(sub(sub((1,0),mul((4,0),power(inv,3))),cm))>0
# 8/(eps^5−1)<cmin.
assert sign(sub(mul(cm,sub(power(eps,5),(1,0))),(8,0)))>0
# 64/(1−eps^-1)^2 · eps^-7 < 2/5; q/eps^p > 2/5 at all odd p>=3.
assert sign(sub(mul((2,0),mul(power(sub((1,0),inv),2),power(eps,7))),(320,0)))>0
assert sign(sub((1,0),mul((5,0),power(inv,6))))>0
print('exact comparisons',N,'minimizers',v,'g0=5 G0=7 pass')
